# Tests for the VVP Streamlit app
# With Ian's advice from office hours, I tried to use Streamlit's native app
# testing python package in this homework assignment.

from streamlit.testing.v1 import AppTest


# Using the AppTest package from Streamlit:
def start_app():
    """Open the app, just like the user visiting the website."""
    app = AppTest.from_file("../../src/vvp_website/app.py", default_timeout=30)
    app.run()
    return app


# Smoke Test
def test_smoke():
    """
    author: syp374
    reviewer: Tianrui-Zhou
    category: smoke test
    what's being tested: Does the app open without crashing?
    """
    app = start_app()
    assert not app.exception


# One-Shot Test
def test_one_shot():
    """
    author: syp374
    reviewer: Tianrui-Zhou
    category: one-shot test
    what's being tested: Does the home page properly show our website title
    "Virtual Virtual Palpation"?
    """
    app = start_app()
    assert app.title[0].value == "Virtual Virtual Palpation"


# Edge Test
def test_edge():
    """
    author: syp374
    reviewer: Tianrui-Zhou
    category: edge test
    what's being tested: If the app is asked for a page that doesn't exist,
    does it raise an error?

    """
    app = start_app()
    app.session_state["page"] = "not_a_page"
    app.run()
    assert app.exception  # expecting an error here
    assert "not_a_page" in app.exception[0].message


# Patterns Test
def test_pattern():
    """
    author: syp374
    reviewer: Tianrui-Zhou
    category: pattern test
    what's being tested: Does each of the four section buttons open the
    Background page with that section selected?
    """
    for section in ["MRI", "MRE", "Deep learning", "Brain anatomy"]:
        app = start_app()
        app.button(key="toc_" + section).click()
        app.run()
        assert app.radio[0].value == section
