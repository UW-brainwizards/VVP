"""Load sample NIfTI images from the VVP manifest."""

import csv
from pathlib import Path

import nibabel as nib
import numpy as np
from nibabel.spatialimages import SpatialImage

"""Load a participant's MRI and stiffness volumes and check alignment.

Parameters
----------
manifest_path : pathlib.Path
    Path to the CSV manifest containing image filenames.
participant_id : str
    Participant ID to find, ignoring case and surrounding whitespace.

Returns
-------
tuple of nibabel.spatialimages.SpatialImage
    T1 MRI, measured MRE, and predicted stiffness images, in that order.

Raises
------
FileNotFoundError
    If the manifest or an image file is missing.
ValueError
    If required columns or the participant are missing, T1 is not 3D,
    or the image shapes or spatial transforms do not match.
nibabel.filebasedimages.ImageFileError
    If a NIfTI image cannot be read.

Notes
-----
Side Effects
    Reads the CSV manifest and image files. Does not modify them.
"""


def load_sample_volumes(
    manifest_path: Path, participant_id: str
) -> tuple[SpatialImage, SpatialImage | None, SpatialImage]:
    """Load a participant's images and check that they share a voxel grid.

    Args:
        manifest_path (Path): Path to the CSV containing the image filenames.
        participant_id (str): Participant ID, matched without regard to case
            or surrounding whitespace.

    Returns:
        tuple[SpatialImage, SpatialImage | None, SpatialImage]: T1 MRI,
            measured MRE, and predicted stiffness, in that order. The measured
            MRE is None when the manifest leaves ground_truth blank (WUSTL).

    Raises:
        FileNotFoundError: If the manifest or an image file is missing.
        ValueError: If required columns or the participant are missing, an
            image is not 3D, or the voxel grids do not match.
        nibabel.filebasedimages.ImageFileError: If an image format cannot be read.

    Notes:
        Reads the CSV and image headers from disk. Voxel data is loaded when
        the caller accesses it.
    """
    sample_id = participant_id.strip().casefold()
    required_columns = {"participant_id", "t1", "ground_truth", "prediction"}

    with manifest_path.open(newline="", encoding="utf-8") as manifest:
        reader = csv.DictReader(manifest)
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Manifest is missing required columns.")

        for row in reader:
            if row["participant_id"].strip().casefold() == sample_id:
                break
        else:
            raise ValueError(f"Participant {participant_id!r} not found.")

    sample_dir = manifest_path.parent
    t1 = nib.load(sample_dir / row["t1"])
    ground_truth = (row["ground_truth"] or "").strip()
    measured = nib.load(sample_dir / ground_truth) if ground_truth else None
    predicted = nib.load(sample_dir / row["prediction"])

    if len(t1.shape) != 3:
        raise ValueError(f"T1 MRI must be 3D. Found shape {t1.shape}.")
    if not np.isfinite(t1.affine).all():
        raise ValueError("T1 MRI affine contains invalid values.")

    for label, image in (("Measured MRE", measured), ("Prediction", predicted)):
        if image is None:
            continue
        if image.shape != t1.shape:
            raise ValueError(f"{label} shape {image.shape} differs from T1 {t1.shape}.")
        if not np.isfinite(image.affine).all():
            raise ValueError(f"{label} affine contains invalid values.")
        if not np.allclose(image.affine, t1.affine, rtol=0, atol=1e-4):
            raise ValueError(f"{label} affine does not match the T1 affine.")

    return t1, measured, predicted
