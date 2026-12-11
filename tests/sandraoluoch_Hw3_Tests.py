"""
This script contains four tests created by Sandi Oluoch for HW3.
"""
from src.vvp_website.app import visualize_page
from streamlit.testing.v1 import AppTest
from vvp.data import load_sample_volumes
from pathlib import Path
import pandas as pd
import pytest
import matplotlib
matplotlib.use("Agg")

# set up streamlit testing 
def vvp_app():
    app = AppTest.from_file("../src/vvp_website/app.py")
    app.run()
    return app

# TEST ONE: SMOKE TEST
def test_load_sample_volumes():
    """
    author: sandraoluoch
    reviewer: Melindamal
    category: smoke test

    Tests if loading all the subjects to the website run smoothly without crashing. 
    """
    manifest_csv = Path("../src/vvp_website/nifti_files/manifest.csv")
    participant_ids = pd.read_csv(manifest_csv)["participant_id"] 

    for id in participant_ids:
        load_sample_volumes(manifest_csv, id)
    
# TEST TWO: ONE SHOT TEST
def test_correct_images_load():
    """
    author: sandraoluoch
    reviewer: Melindamal
    category: one shot test

    Tests whether the correct ground truth and prediction images pop up 
    for the correct corresponding MRI image when the user clicks to see an example.
    """
    app_pyscript = "../src/vvp_website/app.py"
    manifest_csv = Path("../src/vvp_website/nifti_files/manifest.csv")

    at = AppTest.from_file(app_pyscript)
    at.session_state["page"] = "visualize"
    at.run()
    assert not at.exception

    t1, measured, predicted = load_sample_volumes(manifest_csv, "udel-0059") # example case

    # expected result for participant udel-0059
    assert Path(t1.get_filename()).name == "UDEL_0059_T1.nii.gz"
    assert Path(measured.get_filename()).name == "UDEL_0059_gt_50Hz_Pa.nii.gz"
    assert Path(predicted.get_filename()).name == "UDEL_0059_pred_50Hz_Pa.nii.gz"

# TEST THREE: EDGE TEST
def test_edge_test():
    """
    author: sandraoluoch
    reviewer: Melindamal
    category: edge test

    Testing what happens in an edge case: when a sample's image files cannot be loaded because 
    the user inputs an incorrect subject id. An error message should pop up instead of crashing,
    notifying the user that the participant does not exist.

    """
    manifest_csv = Path("../src/vvp_website/nifti_files/manifest.csv")

    with pytest.raises(ValueError, match="Participant 'udel-9999' not found") as error:
        load_sample_volumes(manifest_csv, "udel-9999")

    assert str(error.value) == "Participant 'udel-9999' does not exist."

def pattern_test():
    """
    author: sandraoluoch
    reviewer: Melindamal
    category: pattern test

    For every 5 slices, make sure that the subject has the correct corresponding
    images for raw image, ground truth, and prediction. Testing on one subject 

    """
    at = AppTest.from_file("../src/vvp_website/app.py")
    at.session_state["page"] = "visualize"
    at.run()

    manifest_csv = Path("../src/vvp_website/nifti_files/manifest.csv")
    participant_ids = pd.read_csv(manifest_csv)["participant_id"] 
    every_5th_slice = 5

    t1, measured, predicted = load_sample_volumes(manifest_csv, "udel-0059") # example case



    t1, measured, predicted = load_sample_volumes(manifest_csv, "udel-0059") # example case

    # expected result for participant udel-0059
    assert Path(t1.get_filename()).name == "UDEL_0059_T1.nii.gz"
    assert Path(measured.get_filename()).name == "UDEL_0059_gt_50Hz_Pa.nii.gz"
    assert Path(predicted.get_filename()).name == "UDEL_0059_pred_50Hz_Pa.nii.gz"
    
        
