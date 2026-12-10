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
    Test that double-clicking the "MRE" section button still opens the Background page on the MRE section.
    """
    app = run_app()
    app.button(key="toc_MRE").click().click().run()  # double click
    assert app.radio[0].value == "MRE"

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
        n = int(app.slider[0].max)
        assert app.slider[0].value == n // 2 + 1
