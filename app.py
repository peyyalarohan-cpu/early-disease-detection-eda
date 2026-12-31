"""Streamlit entry point for the integrated analytics project."""

import json
import re

import pandas as pd
import streamlit as st

from workflow import (
    ARTIFACTS, CLEANING, EXPERIMENTS, INSPECTION_FILE, METRICS_FILE, MODEL_DATA, PLOTS, REPORT_DIR, ROOT,
)


REPORT_IMAGE = re.compile(r"^!\[(.*?)\]\((.*?)\)\s*$")


@st.cache_data
def dataset_summary(path, modified_at):
    frame = pd.read_csv(path)
    return len(frame), len(frame.columns), frame["Disease"].value_counts()


def show_summary(path):
    if not path.is_file():
        st.info(f"Add the local input {path.relative_to(ROOT)} to view this summary.")
        return
    rows, columns, counts = dataset_summary(path, path.stat().st_mtime_ns)
    left, right = st.columns(2)
    left.metric("Rows", f"{rows:,}")
    right.metric("Columns", columns)
    st.bar_chart(counts.rename("Rows"))


def overview():
    st.title("Early Disease Detection")
    st.caption("Educational data analytics and model demonstration.")
    st.markdown("""
1. **Data & cleaning** shows the modeling dataset and the outputs from the three lab cleaning methods.
2. **Exploratory analysis** shows the existing report, charts and downloadable Word document.
3. **Model evaluation** compares the two original fitted pipelines on their held-out split.
4. **Prediction demo** passes the completed form to one of those fitted pipelines.
""")
    st.code("python workflow.py all", language="bash")
    st.info("The lab cleanup, EDA workbook and modeling CSV are separate inputs in the supplied project.")


def cleaning():
    st.title("Data & cleaning")
    st.subheader("Model training dataset")
    show_summary(MODEL_DATA)
    if INSPECTION_FILE.is_file():
        with st.expander("Feature inspection"):
            st.text(INSPECTION_FILE.read_text(encoding="utf-8"))
    st.subheader("Lab dataset cleaning")
    method = st.selectbox("Cleaning method", list(CLEANING), format_func=str.title)
    path = ARTIFACTS / "cleaning" / method / CLEANING[method][1]
    if not path.is_file():
        st.info("Generate the cleaning outputs with: python workflow.py clean")
        return
    show_summary(path)


def exploration():
    st.title("Exploratory analysis")
    view = st.selectbox("Analysis", ["EDA report", *PLOTS])
    if view != "EDA report":
        folder = ARTIFACTS / "plots" / view
        figures = sorted(folder.glob("figure_*.png"))
        if not figures:
            st.info(f"Generate this analysis with: python workflow.py {view}")
            return
        figure = st.selectbox("Figure", figures, format_func=lambda path: path.stem)
        st.image(str(figure))
        return
    folder = REPORT_DIR if (REPORT_DIR / "EDA_Report.md").exists() else ROOT / "DS"
    st.caption("Source: supplied Main_Dataset_Filtered worksheet.")
    report = folder / "EDA_Report.md"
    pending = []

    def render_markdown():
        if pending:
            st.markdown("\n".join(pending))
            pending.clear()

    for line in report.read_text(encoding="utf-8").splitlines():
        match = REPORT_IMAGE.fullmatch(line)
        if not match:
            pending.append(line)
            continue
        render_markdown()
        caption, reference = match.groups()
        image = folder / "eda_images" / reference.replace("\\", "/").rsplit("/", 1)[-1]
        if image.is_file():
            st.image(str(image), caption=caption)
    render_markdown()
    executed_notebook = ARTIFACTS / "EDA_NOTEBOOK_executed.ipynb"
    if executed_notebook.is_file():
        st.download_button("Download executed EDA notebook", executed_notebook.read_bytes(),
                           file_name=executed_notebook.name)
    for name in ("EDA_Report.docx", "analysis_output.txt"):
        path = folder / name
        if path.is_file():
            st.download_button(f"Download {name}", path.read_bytes(), file_name=name)


def evaluation():
    st.title("Model evaluation")
    if not METRICS_FILE.is_file():
        st.info("Train the existing pipelines with: python workflow.py train")
        return

    metrics = json.loads(METRICS_FILE.read_text(encoding="utf-8"))
    st.caption("These scores come from the supplied dataset’s holdout split.")
    for name, column in zip(metrics, st.columns(len(metrics))):
        column.metric(f"{name} accuracy", f"{metrics[name]['accuracy']:.1%}")
    selected = st.selectbox("Classification report", list(metrics))
    report = metrics[selected]["classification_report"]
    rows = {label: scores for label, scores in report.items() if isinstance(scores, dict)}
    st.dataframe(pd.DataFrame.from_dict(rows, orient="index"))
    with st.expander("Additional model experiments"):
        experiment = st.selectbox("Experiment", list(EXPERIMENTS))
        path = ARTIFACTS / "experiments" / f"{experiment}.txt"
        if path.is_file():
            st.text(path.read_text(encoding="utf-8"))
        else:
            st.code(f"python workflow.py {experiment}", language="bash")
        figure = ARTIFACTS / "plots" / experiment / "figure_001.png"
        if figure.is_file():
            st.image(str(figure), caption="Confusion matrix")


def main():
    st.set_page_config(page_title="Early Disease Detection", layout="wide")
    st.navigation([
        st.Page(overview, title="Overview"),
        st.Page(cleaning, title="Data & cleaning"),
        st.Page(exploration, title="Exploratory analysis"),
        st.Page(evaluation, title="Model evaluation"),
        st.Page("prediction.py", title="Prediction demo"),
    ]).run()


if __name__ == "__main__":
    main()
