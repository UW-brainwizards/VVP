# Virtual Virtual Palpation (VVP)

VVP helps students, educators, and researchers explore brain stiffness through MRI, magnetic resonance elastography (MRE), and deep learning predictions.

## Install the package

From the repository root:

```bash
python -m pip install -e .
```

## Library quick start

Run this from the repository root using the bundled sample data:

```python
from pathlib import Path

from vvp.data import load_sample_volumes

manifest = Path("src/vvp_website/nifti_files/manifest.csv")
t1, measured, predicted = load_sample_volumes(manifest, "udel-0024")

middle = t1.shape[2] // 2
print("Measured MRE slice shape:", measured.dataobj[:, :, middle].shape)
```

## Run the app

```bash
python -m pip install -r src/vvp_website/requirements.txt
python -m streamlit run src/vvp_website/app.py
```

- **Visualize how the VVP works!** Browse MRI, measured MRE, and precomputed predictions with a shared slice slider.
- **Try the model yourself!** Run a prediction for UDEL-0024 at 50 Hz. The first run may download model weights and take a few minutes.
- **Background** Try the MRE wavelength demo and the PSNR/SSIM playground.

## Testing

```bash
python -m pip install pytest
PYTHONPATH="$PWD/src:$PWD" MPLBACKEND=Agg python -m pytest tests
```

## Team members and contributions

## Generative AI use
