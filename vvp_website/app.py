"""Virtual Virtual Palpation (VVP): Streamlit prototype.

Run with:  streamlit run app.py
"""
from pathlib import Path

import streamlit as st

IMAGE_DIR = Path(__file__).parent / "images"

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
    back_button("back_top")
    st.title("Visualize how the VVP works!")
    st.info("Brain images and model results are coming soon.")
    # Add images later, for example:
    # show_image("my-new-result.png", "Description of the result")


st.session_state.setdefault("page", "home")
st.session_state.setdefault("section", "MRI")

{"home": home_page,
 "background": background_page,
 "visualize": visualize_page}[st.session_state.page]()
