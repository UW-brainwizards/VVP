"""Code for running the model on the VVP website. Since the model checkpoint path is too big for
GitHub (>100GB), I used an LLM to help come up with an alternative way of getting the model on
the website using Hugging Face.
"""

from __future__ import annotations

import gzip
import io

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

FREQ_TO_IDX = {30: 0, 50: 1, 70: 2}
LOG_RANGE = (500.0, 10000.0)
TARGET_SHAPE = (160, 160, 160)
PATCH = 96
OVERLAP = 0.5
ADC_SCALE = 3000.0

RESENC_L = dict(
    n_stages=6,
    features_per_stage=[32, 64, 128, 256, 320, 320],
    conv_op=nn.Conv3d,
    kernel_sizes=3,
    strides=[1, 2, 2, 2, 2, 2],
    n_blocks_per_stage=[1, 3, 4, 6, 6, 6],
    n_conv_per_stage_decoder=[1, 1, 1, 1, 1],
    conv_bias=True,
    norm_op=nn.InstanceNorm3d,
    norm_op_kwargs={"eps": 1e-5, "affine": True},
    nonlin=nn.LeakyReLU,
    nonlin_kwargs={"inplace": True},
)


class ResEncFiLM(nn.Module):
    """ResEnc-L U-Net with a constant frequency channel and per-decoder-stage FiLM."""

    def __init__(self, in_channels=3, num_freqs=3, emb_dim=32):
        super().__init__()
        from dynamic_network_architectures.architectures.unet import ResidualEncoderUNet

        self.num_freqs = num_freqs
        self.net = ResidualEncoderUNet(
            input_channels=in_channels + 1,
            num_classes=1,
            deep_supervision=False,
            **RESENC_L,
        )
        self.freq_emb = nn.Embedding(num_freqs, emb_dim)
        chans = RESENC_L["features_per_stage"][::-1][1:]
        self.film_layers = nn.ModuleList(nn.Linear(emb_dim, 2 * c) for c in chans)

    def forward(self, x, freq_idx):
        f = freq_idx.to(x.dtype) / max(self.num_freqs - 1, 1) * 2.0 - 1.0
        f = f.view(-1, 1, 1, 1, 1).expand(x.shape[0], 1, *x.shape[2:])
        x = torch.cat([x, f], dim=1)
        e = self.freq_emb(freq_idx.long().view(-1))
        skips = self.net.encoder(x)
        dec = self.net.decoder
        h = skips[-1]
        for s in range(len(dec.stages)):
            h = dec.transpconvs[s](h)
            h = dec.stages[s](torch.cat((h, skips[-(s + 2)]), 1))
            gamma, beta = self.film_layers[s](e).chunk(2, dim=1)
            h = h * (1 + gamma[:, :, None, None, None]) + beta[:, :, None, None, None]
        return dec.seg_layers[-1](h)


def load_weights(path: str) -> ResEncFiLM:
    """Load the exported weights file (plain ``model_state`` dict, optionally fp16 / .gz)."""
    if path.endswith(".gz"):
        with gzip.open(path, "rb") as fh:
            obj = torch.load(
                io.BytesIO(fh.read()), map_location="cpu", weights_only=True
            )
    else:
        obj = torch.load(path, map_location="cpu", weights_only=True)
    state = obj["model_state"] if "model_state" in obj else obj
    model = ResEncFiLM()
    model.load_state_dict(
        state, strict=True
    )  # all 967 keys must match the lab checkpoint
    # Free the fp16 copy now that the weights are inside the model.
    del obj, state
    return model.eval()


# ---------- pre / post-processing (same maths as the lab dataloader) ----------


def normalize_t1(t1: np.ndarray) -> np.ndarray:
    nz = t1[t1 > 0]
    p = float(np.quantile(nz, 0.99)) if nz.size else 1.0
    p = p if p > 0 else 1.0
    return np.clip(t1 / p, 0.0, 1.0)


def preprocess(t1: np.ndarray, fa: np.ndarray, adc: np.ndarray) -> torch.Tensor:
    """Raw MRE-space T1, FA, ADC (same shape, ADC in mm^2/s as in the dataset) -> [1,3,D,H,W]."""
    x = np.stack(
        [normalize_t1(t1), np.clip(fa, 0, 1), np.clip(adc / ADC_SCALE, 0, 1.5)], 0
    )
    return torch.from_numpy(x.astype(np.float32))[None]


def pad_to(x: torch.Tensor, shape=TARGET_SHAPE) -> torch.Tensor:
    D, H, W = x.shape[-3:]
    pd, ph, pw = (max(0, t - s) for t, s in zip(shape, (D, H, W)))
    return F.pad(
        x, (pw // 2, pw - pw // 2, ph // 2, ph - ph // 2, pd // 2, pd - pd // 2)
    )


def unpad(vol: np.ndarray, orig_shape) -> np.ndarray:
    sl = []
    for o, t in zip(orig_shape, vol.shape):
        p0 = (t - o) // 2
        sl.append(slice(p0, p0 + o))
    return vol[tuple(sl)]


def _starts(size, patch, step):
    if size <= patch:
        return [0]
    s = list(range(0, size - patch + 1, step))
    if s[-1] != size - patch:
        s.append(size - patch)
    return s


def _gauss(patch):
    axes = []
    for p in (patch,) * 3:
        c = torch.arange(p, dtype=torch.float32) - (p - 1) / 2
        axes.append(torch.exp(-0.5 * (c / (p / 8)) ** 2))
    w = axes[0][:, None, None] * axes[1][None, :, None] * axes[2][None, None, :]
    return (w / w.max()).clamp(min=1e-3)[None, None]


@torch.no_grad()
def predict_stiffness(
    model: ResEncFiLM,
    t1,
    fa,
    adc,
    freq_hz: int = 50,
    mask: np.ndarray | None = None,
    progress=None,
) -> np.ndarray:
    """Return stiffness in Pa on the input grid (zero outside ``mask``)."""
    orig = t1.shape
    x = pad_to(preprocess(t1, fa, adc))
    idx = torch.tensor([FREQ_TO_IDX[freq_hz]])
    D, H, W = x.shape[-3:]
    step = max(1, int(round(PATCH * (1 - OVERLAP))))
    w = _gauss(PATCH)
    out = torch.zeros(1, 1, D, H, W)
    norm = torch.zeros(1, 1, D, H, W)
    starts = [
        (d, h, c)
        for d in _starts(D, PATCH, step)
        for h in _starts(H, PATCH, step)
        for c in _starts(W, PATCH, step)
    ]
    for i, (d, h, c) in enumerate(starts):
        sl = (..., slice(d, d + PATCH), slice(h, h + PATCH), slice(c, c + PATCH))
        y = model(x[sl], idx)
        out[sl] += y * w
        norm[sl] += w
        if progress:
            progress((i + 1) / len(starts))
    y = (out / norm)[0, 0].numpy()
    pa = LOG_RANGE[0] * (LOG_RANGE[1] / LOG_RANGE[0]) ** y.astype(np.float64)
    pa = unpad(pa.astype(np.float32), orig)
    if mask is not None:
        pa = pa * (mask > 0.5)
    return pa


# ---------- website helpers ----------


def load_inputs(live_dir, participant_id: str, freq_hz: int):
    """Load one example subject's raw T1, FA, ADC and MRE mask for ``freq_hz``.

    Files are named like ``UDEL_0059_T1_raw.nii.gz`` and ``UDEL_0059_mask_50Hz.nii.gz``.
    ``participant_id`` may be given as ``udel-0059``. Returns float32 arrays (t1, fa, adc, mask).
    """
    from pathlib import Path

    import nibabel as nib

    stem = participant_id.strip().upper().replace("-", "_")
    d = Path(live_dir)

    def ld(name):
        path = d / f"{stem}_{name}.nii.gz"
        if not path.exists():
            raise FileNotFoundError(f"Missing input file: {path.name}")
        return nib.load(path).get_fdata(dtype=np.float32)

    return ld("T1_raw"), ld("FA"), ld("ADC"), ld(f"mask_{freq_hz}Hz")


def resolve_weights(
    local_candidates=(),
    hf_repo: str | None = None,
    filename: str = "vvp_resencl_fp16.pt",
    token: str | None = None,
) -> str:
    """Path to the weights: an existing local file, else download from a Hugging Face repo."""
    import os
    from pathlib import Path

    env = os.environ.get("VVP_WEIGHTS")
    for c in ([env] if env else []) + list(local_candidates):
        if c and Path(c).exists():
            return str(c)
    if not hf_repo:
        raise FileNotFoundError(
            "Model weights not found. Put vvp_resencl_fp16.pt in a 'weights' folder, set VVP_WEIGHTS, "
            "or set VVP_HF_REPO to a Hugging Face model repo that contains it."
        )
    from huggingface_hub import hf_hub_download

    return hf_hub_download(repo_id=hf_repo, filename=filename, token=token)
