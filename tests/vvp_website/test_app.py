from src.vvp_website.app import visualize_page
from streamlit.testing.v1 import AppTest

# Emmma
# - smoke test (1 point)
def test_visualize_page():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: smoke test

    This smoke test check if the visualize_page function in
    vvp_website.app module can be called without errors.
    """
    visualize_page()

# - one-shot test (1 point)
def test_sample_info():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: one-shot test

    This one-shot test checks if the sample udel-0059
    is correctly displayed in the visualize page.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py")
    app.session_state["page"] = "visualize"
    app.run()

    app.selectbox[0].set_value("udel-0059").run()

    # print(app.markdown)

    card_text = [item.value for item in app.markdown]
    assert "**Age:** 25 years" in card_text
    assert "**Sex:** Female" in card_text

# - edge test (1 point)
def test_last_axial_slice():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: edge test

    This edge test checks if the last axial slice (slice 80 of 80)
    is correctly displayed.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py")
    app.session_state["page"] = "visualize"
    app.run()

    app.slider[0].set_value(80).run()

    assert not app.exception
    assert any(caption.value == "Slice 80 of 80" for caption in app.caption)

# - pattern test (1 point)


# Seyoung


# Melinda


# Sandi


