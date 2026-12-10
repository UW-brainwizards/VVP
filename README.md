# VVP
Using Deep Learning Models to Predict Brain Tissue Stiffness Maps from MRI and MR Elastography

## Run Locally
```shell
PYTHONPATH=src python -m streamlit run src/vvp_website/app.py
```

## Testing
```shell
PYTHONPATH="$PWD/src:$PWD" MPLBACKEND=Agg pytest tests
```
