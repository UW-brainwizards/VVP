# Virtual Virtual Palpation (VVP)

VVP is an educational app for students, educators, and researchers exploring brain stiffness. It brings together MRI, stiffness maps from magnetic resonance elastography (MRE), and deep learning predictions.

## Datasets Used

For this project we used two datasets from the University of Delaware (UDEL) and Washington University Saint Louis (WUSTL). UDEL dataset had 75 participants ranging from ages 14-75 and the WUSTL dataset had 97 participants ranging from ages 20-79. Both datasets included T1-weighted MRIs and Fractional Anisotropy (FA) and Apparent Coefficient (ADC) maps derived from Diffusion Tensor Imaging (DTI) along with demographic info (age and sex). The UDEL dataset had MRE stiffness maps measured at 30 Hz and 50 Hz which were used as ground truth labels to train the model. 

Both datasets can be found and downloaded from the Brain Biomechanics Imaging Resources (BBIR) repository: 
<br>https://www.nitrc.org/projects/bbir

<br>Relevant paper: 
<br>MR Imaging of Human Brain Mechanics In Vivo: New Measurements to Facilitate the Development of Computational Models of Brain Injury https://link.springer.com/article/10.1007/s10439-021-02820-0 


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

Start the app with live prediction enabled:

```bash
VVP_LIVE_PREDICT=1 python -m streamlit run src/vvp_website/app.py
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
- Seyoung Park: Built and deployed the initial Streamlit app, added the MRE and PSNR/SSIM demos, and revised user stories, use cases, and educational content. Wrote app tests, contributed to Ruff linting and package setup for all code, including other team members' test codes, and added the final slides. Wrote the interaction.py file to add more user-interactive educational features on the website. Created and managed most of the GitHub issues. Demonstrated the live demo and introduced the use cases summary in the final presentation. 
- Emma Zhou: Built the sample viewer and NIfTI loader, wrote viewer tests and documentation, and fixed Streamlit Cloud packaging. Reviewed and merged feature PRs, set up CI for tests, coverage, and linting.
- Sandi Oluoch: Came up with overall project idea. Wrote the user stories. Wrote code to implement live demo of model on website and also the code that visualizes the model's predictions. Wrote model and visualization tests. Brainstormed and implemented use of HuggingFace to hold model weights since the model was was too big to fit on GitHub. Wrote all the code for this in inference.py. Wrote all the code in data.py, the script that loads the brain images (as NifTi files) onto the website. Provided and wrote all educational material on website, acquired and reformatted images for website (brain Nifti files and also the educational images), built the csv file that contains the manifest for the datasets. Finally, though I was not able to attend final presentation, I made the Background and Problem, Dataset and Limitation, and Lessons Learned and Future Work slides. 
- Melinda Ma: Developed user stories, use cases, worked on project design, coordinated testing efforts, brainstorming tests, Added NumPy-style docstrings, and updated and formatted component documentation, complete the pyproject.toml.

## Generative AI use disclosure

This project used generative AI tools as a coding and writing assistant. All design decisions, the project concept, and the content direction came from the team. AI was used to help turn those decisions into code and well-formatted documents, and to help us learn tools. Details are below.

**Tools used:** Claude, ChatGPT, Codex

### 1. Streamlit website (`app.py`)

- **What we did ourselves:** We sketched an outline of how the website should look, decided on the use cases, user stories, and the functions the site should provide, and chose which Streamlit widget or design element to use for each section (for example, the home page, Background pages, and the Visualize page).
- **How AI helped:** We gave the AI this structured plan, together with the Streamlit official documentation and widget gallery, and asked it to help write the Python code that connects our chosen Streamlit functions into `app.py`.
- **Sample viewer and data loading:** ChatGPT and Codex helped read participant metadata from the CSV manifest, load NIfTI volumes with NiBabel, and check their shapes and affines. They also helped connect the participant dropdown and axial slice slider and draft the Matplotlib plots with a shared stiffness color scale. We ran the viewer locally and checked that changing the participant or slice updated the panels.
- **How we used the result:** We ran, tested, and edited the generated code, and checked the app against our use cases.
- **What AI did not do:** Choose the site's structure, write the educational text, or train the model. 

### 2. Use cases and user stories (`use_cases.md`, `user_stories.md`, GitHub issues)

- **What we did ourselves:** The team identified our users, use cases, and user stories together and typed the ideas up in class.
- **How AI helped:** We gave the AI our brainstormed written ideas and asked it to organize and format them into well-structured Markdown documents following the course template (user story format, use case template, and component issues).
- **Later revision:** After the website changed from our original plan, we used AI to identify which use cases in our GitHub issues we still need to fix to match the current site.
- **Review:** Team members read and edited the revised documents before committing them.

### 3. Linting with ruff

- We used AI to help us better learn how ruff works and how to apply it to our code.
- **Specific help received:**
  - how to install ruff and which commands we ran: `ruff check .`, `ruff check --fix .`, `ruff format .`
  - how to read ruff's output and rule codes
  - what configuration we used: a `[tool.ruff]` section in `pyproject.toml`, rule sets selected, line length
  - which problems ruff found and fixed in our code
- **What we did ourselves:** We ran ruff on our own code and reviewed each change before keeping it.

### 4. Deployment, CI, and test coverage

- **Deployment and PR integration:** Codex helped diagnose why Streamlit Cloud could not import `vvp.data` and identify overlapping files during branch merges. We tested the merged features on Streamlit Cloud, including live prediction for UDEL-0024 at 50 Hz.
- **CI and coverage:** We asked Codex to explain the rubric, compare automation options, and walk us through GitHub Actions. It helped draft the workflow for pytest, pytest-cov, and Ruff. We pushed the workflow and checked the logs to verify that tests and coverage ran and to identify the lint failure.

### 5. Documentation and presentation

ChatGPT and Codex helped draft and revise the README setup instructions, Python quick start, and live prediction walkthrough.

### 6. Hosting the Model on the website via HuggingFace

A main goal for our website was to successfully host the VVP deep learning model on the website so users could run predictions themselves on provided T1w MRI data from the UDEL and WUSTL datasets. Claude was used to convert the model weights to half precision (about 205 MB) and to set up a public Hugging Face repository for them, since the file was too large for GitHub's 100 MB file limit. The Streamlitwebsite downloads the weights from that repository when a prediction is requested.


### 7. Troubleshooting Website Crash due to Memory Issues from Running Live VVP model

We quickly realized that the model would crash the website when the "Predict stiffness" button was clicked. Since we are on the free version of Streamlit, we are limited by a strict Memory usage cap. Claude was used to lower the memory used when loading the weights and switch the live prediction off on the public site by default. Live prediction still works when the app is run locally with the environment variable VVP_LIVE_PREDICT=1. If the website is accessed via url, the users see the input images and a message explaining this.

### Responsibility and review

- The team is responsible for everything in this repository, including the AI-assisted parts.
- All AI-generated code was run and tested by a team member, and all documentation was human reviewed, as required by our project constitution.
- AI output was not used as a source of scientific facts without checking it against our own project notes and the papers we cite.
