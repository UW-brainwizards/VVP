"""Interactive learning components for the VVP Streamlit app."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from scipy.ndimage import gaussian_filter
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

from vvp.data import load_sample_volumes

TISSUE_DENSITY = 1000.0  # kg/m^3, approximate density of soft tissue


def shear_wavelength_mm(stiffness_kpa, frequency_hz, density=TISSUE_DENSITY):
    """Compute the shear wavelength for a given stiffness and frequency.

    Uses the simplified relation: wave speed = sqrt(stiffness / density),
    wavelength = speed / frequency.

    Args:
        stiffness_kpa: Shear stiffness in kilopascals (must be positive).
        frequency_hz: Vibration frequency in hertz (must be positive).
        density: Tissue density in kg/m^3.

    Returns:
        float: Wavelength in millimeters.

    Raises:
        ValueError: If stiffness or frequency is not positive.
    """
    if stiffness_kpa <= 0 or frequency_hz <= 0:
        raise ValueError("Stiffness and frequency must be positive.")
    speed = np.sqrt(stiffness_kpa * 1000.0 / density)  # m/s
    return float(speed / frequency_hz * 1000.0)


def wave_demo():
    """Show a slider-driven shear wave demo.

    Returns:
        None: Draws widgets and a plot in Streamlit.

    Side Effects:
        Updates the Streamlit page.
    """
    st.subheader("Try it: stiffness changes the wave")
    st.markdown(
        "MRE inversion works because **stiffer tissue carries longer shear "
        "waves**. Change the stiffness and vibration frequency and watch the "
        "wavelength change."
    )
    stiffness = st.slider(
        "Tissue stiffness (kPa)", 0.5, 5.0, 2.0, 0.1, key="wave_stiffness"
    )
    frequency = st.select_slider(
        "Vibration frequency (Hz)", [30, 50, 70], value=50, key="wave_frequency"
    )

    wavelength = shear_wavelength_mm(stiffness, frequency)
    x = np.linspace(0, 150, 600)  # millimeters
    fig, ax = plt.subplots(figsize=(7, 2.5))
    try:
        ax.plot(x, np.sin(2 * np.pi * x / wavelength))
        ax.set_xlabel("Distance into tissue (mm)")
        ax.set_yticks([])
        ax.set_title(f"Shear wave at {frequency} Hz")
        st.pyplot(fig)
    finally:
        plt.close(fig)

    left, right = st.columns(2)
    left.metric("Wavelength", f"{wavelength:.1f} mm")
    right.metric("Stiffness", f"{stiffness:.1f} kPa")
    st.caption(
        "Simplified model for intuition: it ignores damping and tissue "
        "structure. Real MRE inversion is more involved."
    )


@st.cache_data
def _reference_slice(manifest_path, participant_id):
    """Load the middle axial slice of the measured MRE map as an array."""
    _, measured, _ = load_sample_volumes(Path(manifest_path), participant_id)
    index = measured.shape[2] // 2
    return np.nan_to_num(np.asarray(measured.dataobj[:, :, index], dtype=float).T)


def metrics_playground(manifest_path):
    """Let users degrade a stiffness map and watch PSNR and SSIM respond.

    Args:
        manifest_path: Path to the sample manifest CSV.

    Returns:
        None: Draws widgets, images, and metrics in Streamlit.

    Side Effects:
        Updates the Streamlit page.
    """
    st.subheader("Try it: what do PSNR and SSIM measure?")
    st.markdown(
        "Here a real measured stiffness map is **artificially degraded** so "
        "you can see how the two scores react. Smoothing mimics how model "
        "predictions tend to be smoother than measurements."
    )
    try:
        with Path(manifest_path).open(newline="", encoding="utf-8") as f:
            participant_id = next(csv.DictReader(f))["participant_id"]
        reference = _reference_slice(manifest_path, participant_id)
    except (OSError, ValueError, KeyError, StopIteration) as exc:
        st.error(f"Could not load a sample slice: {exc}")
        return

    data_range = float(reference.max() - reference.min())
    if data_range == 0:
        st.error("The sample slice has no variation.")
        return

    blur = st.slider("Smoothing (blur)", 0.0, 5.0, 0.0, 0.5, key="mp_blur")
    noise = st.slider(
        "Noise (fraction of stiffness range)", 0.0, 0.3, 0.0, 0.01, key="mp_noise"
    )

    rng = np.random.default_rng(0)  # fixed seed: noise pattern stays stable
    degraded = gaussian_filter(reference, sigma=blur)
    degraded = degraded + rng.normal(0, noise * data_range, reference.shape)

    psnr = peak_signal_noise_ratio(reference, degraded, data_range=data_range)
    ssim = structural_similarity(reference, degraded, data_range=data_range)

    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    try:
        for ax, img, title in zip(
            axes,
            (reference, degraded),
            ("Measured MRE", "Degraded copy"),
            strict=True,
        ):
            ax.imshow(
                img,
                cmap="viridis",
                origin="lower",
                vmin=reference.min(),
                vmax=reference.max(),
            )
            ax.set_title(title)
            ax.axis("off")
        st.pyplot(fig)
    finally:
        plt.close(fig)

    left, right = st.columns(2)
    left.metric(
        "PSNR (higher is better)",
        "∞ (identical)" if np.isinf(psnr) else f"{psnr:.1f} dB",
    )
    right.metric("SSIM (1.0 is identical)", f"{ssim:.3f}")
    st.caption("Simulated degradation for teaching, not the model's actual output.")
