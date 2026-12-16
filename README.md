# Virtual Virtual Palpation (VVP)

VVP is an educational app for students, educators, and researchers exploring brain stiffness. It brings together MRI, stiffness maps from magnetic resonance elastography (MRE), and deep learning predictions.

## Try the app online

Open the [VVP demo](https://vvp-brain.streamlit.app/) to get started.

- **Visualize how the VVP works!** Scroll through sample MRI scans and compare measured MRE with precomputed stiffness predictions on a shared color scale.
- **Background** Explore how stiffness and vibration frequency affect shear wavelength, or see how blur and noise change PSNR and SSIM.

Live prediction is off by default on the hosted demo because running the model can exceed the free hosting plan’s memory limit. The sample viewer and interactive lessons are available there.

## Run the app locally

Use Python 3.10 or newer. From the repository root, install the app dependencies and start Streamlit:

```bash
python -m pip install -r src/vvp_website/requirements.txt
python -m streamlit run src/vvp_website/app.py
```

### Enable live prediction

From the repository root, start the app with live prediction enabled. `PYTHONPATH=src` makes the app use the code from your current checkout.

```bash
OMP_NUM_THREADS=2 PYTHONPATH=src VVP_LIVE_PREDICT=1 python -m streamlit run src/vvp_website/app.py
```

Open **Try the model yourself!** and choose a participant and frequency. For your first run, try **UDEL-0024 at 50 Hz**. Click **Predict stiffness** to see the prediction alongside the measured MRE map. The first run may need internet access to download the weights from Hugging Face. CPU inference can take a few minutes.

## Use the Python package

From the repository root, install the package:

```bash
python -m pip install -e .
```

Run this example from the same directory. It uses the manifest and sample NIfTI files included in the repository.

```python
from pathlib import Path

from vvp.data import load_sample_volumes

manifest = Path("src/vvp_website/nifti_files/manifest.csv")
t1, measured, predicted = load_sample_volumes(manifest, "udel-0024")

middle = t1.shape[2] // 2
print("Measured MRE slice shape:", measured.dataobj[:, :, middle].shape)
```

Expected output is `Measured MRE slice shape: (160, 160)`. The example reads a precomputed prediction and runs without model weights.

## Testing

After installing the app dependencies, run from the repository root:

```bash
python -m pip install pytest
PYTHONPATH="$PWD/src:$PWD" MPLBACKEND=Agg python -m pytest tests
```

## Team members and contributions

## Generative AI use
