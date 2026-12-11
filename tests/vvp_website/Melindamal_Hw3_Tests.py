from streamlit.testing.v1 import AppTest

def run_app():
    return AppTest.from_file("../../src/vvp_website/app.py", default_timeout=30).run()

# smoke test
def test_smoke():
    """
    author: melindamal
    reviewer: sandraoluoch
    category: smoke test
    Test that the home page shows both the "Background" and "Visualize how the VVP works!" buttons.
    """
    labels = [b.label for b in run_app().button]
    assert "Background" in labels
    assert "Visualize how the VVP works!" in labels

# one-shot test
def test_one_shot():
    """
    author: melindamal
    reviewer: sandraoluoch
    category: one-shot test
    Test that clicking "Visualize how the VVP works!" opens the visualization page.
    """
    app = run_app()
    app.button[-1].click().run()
    assert app.title[0].value == "Visualize how the VVP works!"

# edge test
def test_edge():
    """
    author: melindamal
    reviewer: sandraoluoch
    category: edge test
    Test that the app raises an error when it is told to open a Background section that does not exist ("not_a_section"). 
    """
    app = run_app()
    app.session_state["page"] = "background"
    app.session_state["section"] = "not_a_section"
    app.run()
    assert app.exception

# pattern test
def test_pattern():
    """
    author: melindamal
    reviewer: sandraoluoch
    category: pattern test
    Test that for every participant, the axial slice slider starts on the middle slice.
    """
    app = run_app()
    app.button[-1].click().run()
    for i in range(len(app.selectbox[0].options)):
        app.selectbox[0].select_index(i).run()
        slider = app.slider[0]
        assert slider.value == slider.max // 2 + 1
