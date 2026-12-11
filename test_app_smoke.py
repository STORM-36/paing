"""Small runtime check for the Streamlit showcase."""

from streamlit.testing.v1 import AppTest


def main():
    app = AppTest.from_file("app.py").run(timeout=30)
    assert not app.exception, app.exception
    assert len(app.title) == 1
    assert [tab.label for tab in app.tabs] == [
        "Overview",
        "Monthly trends",
        "Annual comparison",
        "Data explorer",
        "Methods",
    ]
    assert len(app.metric) == 4
    assert len(app.dataframe) == 2

    app.multiselect[0].set_value(["Export"]).run(timeout=30)
    assert not app.exception, app.exception
    assert app.metric[2].value == "96"
    print("Streamlit smoke test passed: 5 tabs, 4 metrics, Export filter = 96 rows")


if __name__ == "__main__":
    main()
