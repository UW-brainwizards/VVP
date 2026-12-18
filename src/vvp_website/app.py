"""Virtual Virtual Palpation (VVP): Streamlit prototype.

Run with:  streamlit run app.py and Hugging Face for the live model

Used LLM to help integrate live model demo for website via HuggingFace.
"""
import contextlib
import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from interactive import metrics_playground, wave_demo

from vvp.data import load_sample_volumes

IMAGE_DIR = Path(__file__).parent / "images"
MANIFEST_PATH = Path(__file__).parent / "nifti_files" / "manifest.csv"
LIVE_MODEL_INPUTS = Path(__file__).parent / "live_inputs"
WEIGHTS = (Path(__file__).parent / "weights" / "vvp_resencl_fp16.pt",
                      Path(__file__).parents[2] / "weights" / "vvp_resencl_fp16.pt")
HUGGINGFACE_REPO = "soluoch/vvp-model-resencl"
# turn off live prediction for the model to free up memory
LIVE_PREDICT_ENABLED = os.environ.get("VVP_LIVE_PREDICT") == "1" 

st.set_page_config(page_title="Virtual Virtual Palpation", page_icon="🧠",
                   layout="centered")

"""Set the active page and optionally the background section.

Parameters
----------
page : str
    Page key to display.
section : str or None, optional
    Background section to select. Defaults to None.

Returns
-------
None

Notes
-----
Side Effects
    Updates Streamlit session state.
"""
def go(page, section=None):
    """Switch pages (used as a button callback)."""
    st.session_state.page = page
    if section:
        st.session_state.section = section

"""Display an image or a notice if the file is missing.

Parameters
----------
filename : str
    Image filename relative to IMAGE_DIR.
caption : str
    Caption displayed below the image.

Returns
-------
None

Notes
-----
Side Effects
    Displays an image or an informational message in Streamlit.
"""
def show_image(filename, caption):
    """Show an image from images/, or a notice if it is missing."""
    path = IMAGE_DIR / filename
    if path.exists():
        st.image(str(path), caption=caption, width="stretch")
    else:
        st.info(f"Image not found: images/{filename}")

"""Add a button that navigates to the home page.

Parameters
----------
key : str
    Unique Streamlit widget key.

Returns
-------
None

Notes
-----
Side Effects
    Adds a button to the page. Clicking it updates the active page.
"""
def back_button(key):
    st.button("Back to home", icon=":material/arrow_back:", key=key,
              on_click=go, args=("home",))

"""Display educational content about MRI.

Returns
-------
None

Notes
-----
Side Effects
    Adds text, tables, headings, and images to the Streamlit page.
"""
def mri_section():
    st.header("What is MRI?")
    st.markdown("""
**Magnetic resonance imaging (MRI)** is a non-invasive way to make detailed
pictures of soft tissue using a strong magnet and radio waves.

1. The scanner's main magnetic field (B₀) lines up protons, mostly in water and fat.
2. A radiofrequency (RF) pulse tips them out of alignment.
3. As they recover, they give off a signal that is turned into an image.

| Term | Meaning |
|---|---|
| **T1** | How fast protons realign with the main field |
| **T2** | How fast protons fall out of sync with each other |
| **TR** (repetition time) | Time between RF pulses |
| **TE** (echo time) | Time from the RF pulse to signal collection |
""")
    show_image("mri-scanner.jpg", "Inside an MRI scanner")
    show_image("mri-example1.jpg", "Brain MRI viewed from several directions")

    st.subheader("Types of MRI images")
    st.markdown("""
- **T1-weighted:** shows normal anatomy clearly. Fluid (CSF) looks dark.
- **T2-weighted:** highlights fluid, so CSF looks bright. Useful for spotting
  swelling and inflammation.
""")
    show_image("t1-vs-t2-mri.jpg", "T1-weighted vs. T2-weighted contrast")
    st.markdown("""
- **Diffusion imaging:** measures how easily water moves in tissue.
  Diffusion-weighted images (DWI) are used to compute apparent diffusion
  coefficient (ADC) maps. Diffusion tensor imaging (DTI) also measures the
  *direction* of movement.
""")
    show_image("dwi-and-adc.jpg", "Diffusion-weighted images and ADC maps")

"""Display educational content about magnetic resonance elastography.

Returns
-------
None

Notes
-----
Side Effects
    Adds text, images, and a warning to the Streamlit page.
"""
def mre_section():
    st.header("What is MRE?")
    st.markdown("""
**Magnetic resonance elastography (MRE)** measures how stiff tissue is. It is
like feeling (palpating) the brain without touching it. Changes in stiffness
can tell us about brain health and aging.

1. **Vibrate:** gentle vibrations (about 50 Hz) send shear waves into the head.
2. **Image:** phase-contrast MRI records how the waves travel through the brain.
3. **Invert:** an algorithm works backward from the wave motion to stiffness.

The result is an **elastogram**, a color map of stiffness, usually in
kilopascals (kPa).
""")
    show_image("how-mre-works.jpg",
               "The MRE process. μ is shear stiffness; ξ is damping ratio.")
    wave_demo()
    show_image("mre-example1.jpg",
               "Anatomical MRI (left) and stiffness maps (right) with tumors")
    show_image("mre-example2.jpg",
               "A stiffer tumor (top) and a softer tumor (bottom)")
    st.warning("**Limitations:** MRE is expensive, time-consuming and not "
               "widely available, so datasets are small.")

"""Display educational content about deep learning and stiffness prediction.

Returns
-------
None

Notes
-----
Side Effects
    Adds text, images, and captions to the Streamlit page.
"""
def deep_learning_section():
    st.header("How is deep learning applied?")
    st.markdown("""
Our question: **can a deep learning model predict brain stiffness maps from
MRI?** The model learns from people who had both MRI and MRE. The goal is to
estimate stiffness when MRE isn't available. It **cannot fully replace MRE**.

A common design is the **U-Net**, which takes in a 3D image and produces a
value for every voxel (3D pixel).
""")
    with st.expander("Key ideas in our models"):
        st.markdown("""
- **SPADE** (spatially adaptive normalization) uses a map of gray matter,
  white matter and CSF so the network keeps track of anatomy.
- **FiLM** (feature-wise linear modulation) lets one model handle several
  vibration frequencies (30, 50 and 70 Hz).
- **PSNR** compares the maximum signal with the prediction error.
- **SSIM** compares local structure between predicted and measured maps.
""")
    st.subheader("Example results at 50 Hz")
    show_image("vvp-results-50hz.png",
               "Measured MRE vs. Legacy U-Net and ResEncL predictions")
    st.markdown("""
**Reading the figure:** the first column is the measured stiffness, the next
two are model predictions and the last two show error (brighter is worse).
For the six example subjects, voxelwise correlation *r* is 0.68–0.76 for the
Legacy U-Net and 0.76–0.84 for ResEncL.

Predictions tend to be smoother than measurements, and very high or very low
stiffness values are harder to predict.
""")
    metrics_playground(MANIFEST_PATH)
    st.caption("Research prototype. Not for diagnosis or clinical decisions.")

"""Display educational content about brain anatomy.

Returns
-------
None

Notes
-----
Side Effects
    Adds text, a table, and images to the Streamlit page.
"""
def anatomy_section():
    st.header("Basic brain anatomy")
    st.markdown("""
| Part | Main roles |
|---|---|
| **Frontal lobe** | Planning, decision-making, voluntary movement |
| **Parietal lobe** | Touch and spatial awareness |
| **Temporal lobe** | Hearing, language, memory |
| **Occipital lobe** | Vision |
| **Cerebellum** | Balance and coordination |
""")
    show_image("brain_lobes_anatomy.jpg", "Lobes of the brain")
    st.markdown("""
- **Gray matter:** mostly nerve cell bodies, where information is processed.
- **White matter:** nerve fibers that connect brain regions.
- **Cerebrospinal fluid (CSF):** fluid that cushions the brain.
- **Deep structures:** the thalamus, caudate, putamen, pallidum, hippocampus
  and amygdala.
""")
    show_image("MRI-brain-axial-anatomy-12.jpg",
               "Labeled axial (horizontal) MRI slice")


SECTIONS = {
    "MRI": mri_section,
    "MRE": mre_section,
    "Deep learning": deep_learning_section,
    "Brain anatomy": anatomy_section,
}

"""Display the home page and navigation buttons.

Returns
-------
None

Notes
-----
Side Effects
    Adds page content and buttons to Streamlit. Button clicks change pages.
"""
def home_page():
    st.title("Virtual Virtual Palpation")
    st.subheader("Presented by the UW Brain Wizards")
    st.write(
        "How stiff is a living brain? Doctors can't reach in and feel it. "
        "Virtual Virtual Palpation explores whether deep learning can predict "
        "brain stiffness maps from MRI. Learn the basics, then see how it works."
    )
    show_image("mre-example2.jpg", "From brain anatomy to a stiffness map")

    background, visualize = st.columns(2)
    with background:
        st.button("Background", type="primary", width="stretch",
                  on_click=go, args=("background", "MRI"))
        st.caption("Table of contents")
        for name in SECTIONS:
            st.button(name, type="tertiary", key=f"toc_{name}",
                      on_click=go, args=("background", name))
    with visualize:
        st.button("Try the model yourself!", type="primary",
                  width="stretch", on_click=go, args=("live",))
        st.button("Visualize how the VVP works!", type="primary",
                  width="stretch", on_click=go, args=("visualize",))

"""Display the background page and selected educational section.

Returns
-------
None

Notes
-----
Side Effects
    Reads and updates Streamlit session state and displays page content.
    May rerun the app when the selected section changes.
"""
def background_page():
    back_button("back_top")
    st.title("Background")
    choice = st.radio("Choose a section", list(SECTIONS), horizontal=True,
                      index=list(SECTIONS).index(st.session_state.section))
    if choice != st.session_state.section:
        st.session_state.section = choice
        st.rerun()
    st.divider()
    SECTIONS[choice]()
    st.divider()
    back_button("back_bottom")

"""Display a participant's MRI and stiffness slices.

Returns
-------
None

Notes
-----
Side Effects
    Reads the manifest and NIfTI files, displays Streamlit widgets and
    plots, and creates and closes a Matplotlib figure.
"""
def visualize_page():
    """Display the selected participant's axial slice.

    Loads the T1 MRI, measured MRE, and predicted stiffness volumes,
    extracts the selected slice from each, and displays them side by side
    with a shared color scale for the two stiffness maps.

    Returns:
        None: Displays images, captions, and error messages in Streamlit.

    Side Effects:
        Updates the Streamlit page with image plots and captions.
    """
    back_button("back_top")
    st.title("Visualize how the VVP works!")
    try:
        with MANIFEST_PATH.open(newline="", encoding="utf-8") as manifest:
            samples = {
                row["participant_id"]: row for row in csv.DictReader(manifest)
            }
    except OSError as exc:
        st.error(f"Could not open the sample manifest: {exc}")
        return

    if not samples:
        st.info("No samples are listed in the manifest.")
        return

    participant_id = st.selectbox(
        "Participant",
        options=list(samples),
        format_func=str.upper,
    )
    sample = samples[participant_id]
    sex = {"F": "Female", "M": "Male"}.get(sample["sex"], "Unknown")
    # Datasets without measured stiffness (WUSTL) leave ground_truth blank in the manifest.
    has_ground_truth = bool((sample.get("ground_truth") or "").strip())
    with st.container(border=True):
        st.markdown("**Sample information**")
        st.markdown(f"**Age:** {sample['age']} years")
        st.markdown(f"**Sex:** {sex}")
        st.markdown("**MRE vibration frequency:** 50 Hz")
        if has_ground_truth:
            st.caption(
                "The MRE scan used 50 vibrations per second. "
                "The precomputed stiffness prediction is for the same frequency."
            )
        else:
            st.caption(
                "The precomputed stiffness prediction is for 50 vibrations per second."
            )
    if not has_ground_truth:
        st.info(
            "**No measured MRE for this participant.** This subject is from the "
            "WUSTL dataset, which has no measured stiffness maps, so there is "
            "no ground truth to compare against. Only the model's prediction is shown."
        )

    try:
        t1, measured, predicted = load_sample_volumes(
            MANIFEST_PATH, participant_id
        )
    except (OSError, ValueError) as exc:
        st.error(f"Could not load sample images: {exc}")
        return

    # Extract slices from each volume
    slice_count = t1.shape[2]
    slice_number = st.slider(
        "Axial slice",
        min_value=1,
        max_value=slice_count,
        value=slice_count // 2 + 1,
        key=f"axial_slice_{participant_id}",
    )
    slice_index = slice_number - 1

    t1_slice = t1.dataobj[:, :, slice_index].T
    predicted_slice = predicted.dataobj[:, :, slice_index].T
    measured_slice = (
        None if measured is None else measured.dataobj[:, :, slice_index].T
    )

    # Use the same color range for every stiffness map shown
    stiffness_slices = [
        s for s in (measured_slice, predicted_slice) if s is not None
    ]
    values = np.concatenate([s.ravel() for s in stiffness_slices])
    values = values[np.isfinite(values)]

    if values.size == 0:
        st.error("No valid stiffness values found in this slice.")
        return

    vmin = float(values.min())
    vmax = float(values.max())

    # Three panels with measured MRE, two without it (WUSTL)
    panel_count = 2 if measured_slice is None else 3
    fig, axes = plt.subplots(
        1, panel_count, figsize=(10 if panel_count == 3 else 7, 4)
    )

    try:
        axes[0].imshow(t1_slice, cmap="gray", origin="lower")
        axes[0].set_title("T1 MRI")

        if measured_slice is not None:
            axes[1].imshow(
                measured_slice,
                cmap="viridis",
                origin="lower",
                vmin=vmin,
                vmax=vmax
            )
            axes[1].set_title("Ground Truth\n(Measured MRE)")

        result = axes[-1].imshow(
            predicted_slice,
            cmap="viridis",
            origin="lower",
            vmin=vmin,
            vmax=vmax
        )
        axes[-1].set_title("Prediction:\nPredicted stiffness\n(Precomputed)")

        for ax in axes:
            ax.axis("off")

        fig.colorbar(
            result,
            ax=axes[1:],
            label="Stiffness (Pa)"
        )

        st.caption(f"Slice {slice_index + 1} of {t1.shape[2]}")
        st.pyplot(fig)

    finally:
        plt.close(fig)

def _hf_settings():
    """
    Show 2D image slices side by side in one row of a Matplotlib figure.

    Used by the live-model page to display the model's input images and the
    predicted stiffness slice. Each image is transposed and drawn with the
    origin at the lower left, so it appears in the same orientation as the
    images on the Visualize page.

    Args:
        images (list[numpy.ndarray]): 2D arrays to display, one per panel.
        titles (list[str]): Title for each panel, in the same order as images.
        cmaps (list[str]): Matplotlib colormap name for each panel.
    
    Returns:
        None: Draws the figure in the Streamlit page.
    """
    repo, token = os.environ.get("VVP_HF_REPO"), os.environ.get("HF_TOKEN")
    with contextlib.suppress(FileNotFoundError):  # no secrets file configured
        repo = repo or st.secrets.get("VVP_HF_REPO")
        token = token or st.secrets.get("HF_TOKEN")
    return repo or HUGGINGFACE_REPO, token

# loads the model weights
@st.cache_resource(show_spinner="Loading the trained model...")
def _load_model():
    from vvp.inference import load_weights, resolve_weights
    repo, token = _hf_settings()
    path = resolve_weights(WEIGHTS, hf_repo=repo, token=token)
    return load_weights(path)

@st.cache_data(show_spinner=False, max_entries=12)
def _cached_inputs(participant_id, freq_hz):
    from vvp.inference import load_inputs
    return load_inputs(LIVE_MODEL_INPUTS, participant_id, freq_hz)

def _live_participants():
    """
    Lists the example subjects available on the live-model page.

    Scans the "live_inputs" folder for ".nii.gz" files then turns each
    filename into a participant ID in the same style as the manifest. 

    Returns:
        tuple[list[str], dict[str, dict]]: 
            A sorted list (ids)of participant IDs found in "live_inputs". 
            A dictionary that maps every participant ID in the manifest
            to its manifest row.
    """
    info = {}
    try:
        with MANIFEST_PATH.open(newline="", encoding="utf-8") as manifest:
            info = {r["participant_id"]: r for r in csv.DictReader(manifest)}
    except OSError:
        pass
    ids = sorted(p.name.removesuffix("_T1_raw.nii.gz").lower().replace("_", "-")
                 for p in LIVE_MODEL_INPUTS.glob("*_T1_raw.nii.gz"))
    return ids, info


def _show_slices(images, titles, cmaps, vlims=None, colorbar_label=None):
    """
    Shows 2D image slices side by side in one row of a Matplotlib figure.

    Used by the live-model page to display the model's input images and the
    predicted stiffness slice. 

    Args:
        images (list[numpy.ndarray]): 2D arrays to display, one per panel.
        titles (list[str]): Title for each panel, in the same order as images.
        cmaps (list[str]): Matplotlib colormap name for each panel.
        
    Returns:
        None: Draws the figure in the Streamlit page.
    """
    fig, axes = plt.subplots(1, len(images), figsize=(3.4 * len(images), 3.6))
    axes = np.atleast_1d(axes)
    try:
        shown = None
        for ax, img, title, cmap, vl in zip(axes, images, titles, cmaps,
                                            vlims or [None] * len(images)):
            kw = {} if vl is None else {"vmin": vl[0], "vmax": vl[1]}
            shown = ax.imshow(img.T, cmap=cmap, origin="lower", **kw)
            ax.set_title(title, fontsize=10)
            ax.axis("off")
        if colorbar_label:
            fig.colorbar(shown, ax=list(axes), label=colorbar_label, shrink=0.8)
        st.pyplot(fig)
    finally:
        plt.close(fig)

def live_page():
    """
    Runs the trained VVP model live on an example subject's T1, FA and ADC images.

    Lets the user pick an example participant from "live_inputs" and
    an MRE vibration frequency. It shows the three input images
    the model receives, runs the model when the user clicks "Predict stiffness",
    and then shows the predicted stiffness map for the chosen axial slice. At
    50 Hz it also shows the measured MRE from the manifest for comparison.

    Due to memory/storage limits on Streamlit's free plan, Live prediction is switched 
    off unless the environment variable VVP_LIVE_PREDICT=1 is set. When it is off, the 
    page shows the input images and an explanatory message, and the model is not loaded.

    Returns:
        None: Displays widgets, images, captions, and error messages in Streamlit.
    """
    back_button("live_back_top")
    st.title("Try the model yourself!")
    st.write(
        "Pick a participant and an MRE vibration frequency. The trained network "
        "takes three ordinary MRI images (T1, FA and ADC), plus the frequency, "
        "and predicts the stiffness of every voxel of the brain. "
        "Nothing about the stiffness measurement is given to it."
    )
    ids, info = _live_participants()
    if not ids:
        st.error("No live example inputs were found (live_inputs folder).")
        return
    pid = st.selectbox("Participant", ids, format_func=str.upper, key="live_pid")
    freq = st.radio("MRE vibration frequency", [50, 30], horizontal=True,
                    format_func=lambda f: f"{f} Hz", key="live_freq")
    row = info.get(pid)
    if row:
        sex = {"F": "Female", "M": "Male"}.get(row.get("sex"), "Unknown")
        st.caption(f"Age {row.get('age')} years, {sex}")

    try:
        t1, fa, adc, mask = _cached_inputs(pid, freq)
    except (OSError, ValueError) as exc:
        st.error(f"Could not load the input images: {exc}")
        return

    result_key = f"live_result_{pid}_{freq}"
    z = st.slider("Axial slice", 1, t1.shape[2], t1.shape[2] // 2 + 1,
                  key=f"live_slice_{pid}")
    st.markdown("**What the model sees**")
    _show_slices([t1[:, :, z - 1], fa[:, :, z - 1], adc[:, :, z - 1]],
                 ["T1 (anatomy)", "FA (fibre direction)", "ADC (water diffusion)"],
                 ["gray", "gray", "gray"])
    
    # Turn off live prediction. The example images above still show, 
    # but the model is never loaded, so the app cannot run out of memory.
    if not LIVE_PREDICT_ENABLED:
        st.info(
            "Live prediction is switched off on the public website because it "
            "needs more memory than the free hosting provides. To try it, run "
            "the app on your own computer with the environment variable "
            "VVP_LIVE_PREDICT=1."
        )
        return

    if st.button("Predict stiffness", type="primary", icon=":material/play_arrow:"):
        try:
            model = _load_model()
        except (OSError, FileNotFoundError, RuntimeError) as exc:
            st.error(f"The model could not be loaded: {exc}")
            return
        from vvp.inference import predict_stiffness
        bar = st.progress(0.0, text="Running the model (this takes a few minutes)...")
        st.session_state[result_key] = predict_stiffness(
            model, t1, fa, adc, freq, mask,
            progress=lambda f: bar.progress(f, text=f"Running the model... {f:.0%}"))
        bar.empty()

    pred = st.session_state.get(result_key)
    if pred is None:
        st.info("Press **Predict stiffness** to run the model on this participant.")
        return

    st.markdown("**Predicted stiffness**")
    vals = pred[mask > 0.5]
    vmax = float(np.percentile(vals, 99)) if vals.size else 1.0
    pred_slice = np.where(mask[:, :, z - 1] > 0.5, pred[:, :, z - 1], np.nan)
    images, titles = [pred_slice], [f"Prediction at {freq} Hz\n(just computed)"]
    if freq == 50:
        try:
            from vvp.data import load_sample_volumes
            _, measured, _ = load_sample_volumes(MANIFEST_PATH, pid)
            gt = np.asarray(measured.dataobj)[:, :, z - 1]
            images.insert(0, np.where(gt > 0, gt, np.nan))
            titles.insert(0, "Measured MRE\n(ground truth)")
        except (OSError, ValueError):
            pass
    _show_slices(images, titles, ["viridis"] * len(images),
                 [(0, vmax)] * len(images), "Stiffness (Pa)")
    st.caption(
        f"Average predicted stiffness in the area shown: {float(vals.mean()):.0f} Pa. "
        "The model uses the same MRI images at both frequencies. "
        "The brain regions shown and included in the average may differ "
        "between 30 Hz and 50 Hz. Measured MRE is shown at 50 Hz only."
    )


st.session_state.setdefault("page", "home")
st.session_state.setdefault("section", "MRI")

{"home": home_page,
 "background": background_page,
 "visualize": visualize_page,
 "live": live_page}[st.session_state.page]()
