"""Virtual Virtual Palpation (VVP): Streamlit prototype.

Run with:  streamlit run app.py
"""
import csv
from pathlib import Path
from interactive import metrics_playground, wave_demo

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from vvp.data import load_sample_volumes

IMAGE_DIR = Path(__file__).parent / "images"
MANIFEST_PATH = Path(__file__).parent / "nifti_files" / "manifest.csv"

st.set_page_config(page_title="Virtual Virtual Palpation", page_icon="🧠",
                   layout="centered")


def go(page, section=None):
    """Switch pages (used as a button callback)."""
    st.session_state.page = page
    if section:
        st.session_state.section = section


def show_image(filename, caption):
    """Show an image from images/, or a notice if it is missing."""
    path = IMAGE_DIR / filename
    if path.exists():
        st.image(str(path), caption=caption, width="stretch")
    else:
        st.info(f"Image not found: images/{filename}")


def back_button(key):
    st.button("Back to home", icon=":material/arrow_back:", key=key,
              on_click=go, args=("home",))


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
        st.button("Visualize how the VVP works!", type="primary",
                  width="stretch", on_click=go, args=("visualize",))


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
    with st.container(border=True):
        st.markdown("**Sample information**")
        st.markdown(f"**Age:** {sample['age']} years")
        st.markdown(f"**Sex:** {sex}")
        st.markdown("**MRE vibration frequency:** 50 Hz")
        st.caption(
            "The MRE scan used 50 vibrations per second. "
            "The precomputed stiffness prediction is for the same frequency."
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
    measured_slice = measured.dataobj[:, :, slice_index].T
    predicted_slice = predicted.dataobj[:, :, slice_index].T

    # Use the same color range for both stiffness maps
    values = np.concatenate([
        measured_slice.ravel(),
        predicted_slice.ravel()
    ])
    values = values[np.isfinite(values)]

    if values.size == 0:
        st.error("No valid stiffness values found in this slice.")
        return

    vmin = float(values.min())
    vmax = float(values.max())

    fig, axes = plt.subplots(1, 3, figsize=(10, 4))

    try:
        axes[0].imshow(t1_slice, cmap="gray", origin="lower")
        axes[0].set_title("T1 MRI")

        axes[1].imshow(
            measured_slice,
            cmap="viridis",
            origin="lower",
            vmin=vmin,
            vmax=vmax
        )
        axes[1].set_title("Ground Truth\n(Measured MRE)")

        result = axes[2].imshow(
            predicted_slice,
            cmap="viridis",
            origin="lower",
            vmin=vmin,
            vmax=vmax
        )
        axes[2].set_title("Prediction:\nPredicted stiffness\n(Precomputed)")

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


st.session_state.setdefault("page", "home")
st.session_state.setdefault("section", "MRI")

{"home": home_page,
 "background": background_page,
 "visualize": visualize_page}[st.session_state.page]()
