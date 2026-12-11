# VVP
Virtual Virtual Palpation (VVP) is an interactive educational app for exploring brain mechanics. Browse MRI scans slice by slice and compare precomputed deep learning predictions with stiffness maps measured using MR elastography (MRE).

## Setup

From the repository root, install the app and its dependencies:

```shell
python -m pip install -r src/vvp_website/requirements.txt
```

## Run Locally
```shell
PYTHONPATH=src python -m streamlit run src/vvp_website/app.py
```

## Testing
From the repository root, run these commands in the same Python environment used for setup:

```shell
python -m pip install pytest
PYTHONPATH="$PWD/src:$PWD" MPLBACKEND=Agg python -m pytest tests
```

`MPLBACKEND=Agg` lets Matplotlib render plots during tests without opening a GUI.