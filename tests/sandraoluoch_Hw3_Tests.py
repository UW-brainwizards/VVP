"""
This script contains four tests by Sandi Oluoch for HW3.
"""
from src.vvp_website.app import visualize_page
from streamlit.testing.v1 import AppTest

# set up streamlit testing 
vvp_app = AppTest.from_file("../app.py")
vvp_app.run()

def smoke_test():
    """
    does loading all the subjects to the website run smoothly without crashing 

    author: sandraoluoch
    reviewer: Melindamal
    category: smoke test

    function of interest: visualize_page()  
    """

    pass 

def one_shot_test():
    """
    Tests whether the correct ground truth and prediction images pop up 
    for the correct corresponding MRI image when the user clicks to see an example.

    author: sandraoluoch
    reviewer: Melindamal
    category: one shot test

    function of interest: visualize_page()
    """
    pass

def edge_test():
    """
    Edge test function. if we implement the filter option where the user can choose from a set of examples, raise an 
    error if user inputs parameters that don't exist

    author: sandraoluoch
    reviewer: Melindamal
    category: edge test

    function of interest: visualize_page()
    """
    pass 

def pattern_test():
    """
    has a for loop. For every 5 slices, make sure that the subject has the correct corresponding
    images for raw image, ground truth, and prediction. 
    For all brain images, make sure that an image pops up in each slice, otherwise raise
    an error 

    author: sandraoluoch
    reviewer: Melindamal
    category: pattern test

    function of interest: visualize_page()
    """
    pass 
