from streamlit.testing.v1 import AppTest

# Emmma
# - smoke test
def test_visualize_page():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: smoke test

    Check that the Visualize page opens without errors.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py", default_timeout=10)
    app.session_state["page"] = "visualize"
    app.run()

    assert not app.exception
    assert not app.error

# - one-shot test
def test_sample_info():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: one-shot test

    This one-shot test checks if the information for sample udel-0059
    is correctly displayed in the card when the sample is selected from the dropdown menu.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py", default_timeout=10)
    app.session_state["page"] = "visualize"
    app.run()

    app.selectbox[0].set_value("udel-0059").run()

    # print(app.markdown)

    card_text = [item.value for item in app.markdown]
    assert "**Age:** 25 years" in card_text
    assert "**Sex:** Female" in card_text

# - edge test
def test_last_axial_slice():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: edge test

    This edge test checks if the last axial slice (slice 80 of 80)
    is correctly displayed.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py", default_timeout=10)
    app.session_state["page"] = "visualize"
    app.run()

    app.slider[0].set_value(80).run()

    assert not app.exception
    assert any(caption.value == "Slice 80 of 80" for caption in app.caption)

# - pattern test
def test_axial_range():
    """
    author: Tianrui-Zhou
    reviewer: syp374
    category: pattern test

    This pattern test checks for every 4th slice in the axial range (slice 1 of 80 to slice 80 of 80)
    is correctly displayed.
    """
    app = AppTest.from_file("../../src/vvp_website/app.py", default_timeout=10)
    app.session_state["page"] = "visualize"
    app.run()

    for i in range(1, 81, 4):
        app.slider[0].set_value(i).run()
        assert not app.exception
        assert any(caption.value == f"Slice {i} of 80" for caption in app.caption)

# Seyoung


# Melinda


# Sandi


