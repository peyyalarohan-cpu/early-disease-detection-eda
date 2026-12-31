"""Run the original analytics scripts with explicit inputs and output locations."""

import argparse
from contextlib import contextmanager, redirect_stdout
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

import joblib
from sklearn.metrics import accuracy_score, classification_report


ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"
MODEL_DIR = ROOT / "Model building"
MODEL_DATA = ROOT / "Data" / "realistic_early_disease.csv"
LAB_DATA = ROOT / "DS" / "Enhanced_Lab_test_dataset.csv"
REPORT_DATA = ROOT / "DS" / "Filtered_Diabetes_Heart_Hypertension.xlsx"
REPORT_DIR = ARTIFACTS / "reports"
MODEL_FILE = ARTIFACTS / "models.joblib"
METRICS_FILE = ARTIFACTS / "model_metrics.json"
INSPECTION_FILE = ARTIFACTS / "feature_inspection.txt"

CLEANING = {
    "refined": ("data_refining.py", "Filtered_data.csv"),
    "reference": ("cleaned_data.py", "Filtered_data.csv"),
    "iqr": ("IQR.py", "Filtered_data_IQR.csv"),
}
PLOTS = {
    "dataset-eda": (ROOT / "EDA" / "EDA.py", ROOT / "EDA" / "reprocessed_dataset.xlsx"),
    "lab-eda": (ROOT / "DS" / "EDA.py", REPORT_DATA),
    "lab-eda-report": (ROOT / "DS" / "EDA_REPORT.py", REPORT_DATA),
}
EXPERIMENTS = {
    "forest-grid": "SMOTE_XGBOOST.py",
    "text-features": "logistic_regression_py",
}


@contextmanager
def working_directory(path):
    previous = Path.cwd()
    try:
        os.chdir(path)
        yield
    finally:
        os.chdir(previous)


def run_source(script, workdir, stdout=None):
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONUTF8": "1"}
    subprocess.run(
        [sys.executable, str(script)], cwd=workdir, env=env, stdout=stdout, check=True
    )


def inspect_data():
    ARTIFACTS.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as staging:
        workdir = Path(staging)
        shutil.copy2(MODEL_DATA, workdir / MODEL_DATA.name)
        output = workdir / INSPECTION_FILE.name
        with output.open("wb") as stream:
            run_source(ROOT / "Data" / "data.py", workdir, stdout=stream)
            run_source(MODEL_DIR / "analyze_features.py", workdir, stdout=stream)
        shutil.copy2(output, INSPECTION_FILE)


def clean():
    for method, (script, output) in CLEANING.items():
        destination = ARTIFACTS / "cleaning" / method
        destination.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as staging:
            workdir = Path(staging)
            shutil.copy2(LAB_DATA, workdir / LAB_DATA.name)
            run_source(ROOT / "DS" / script, workdir)
            shutil.copy2(workdir / output, destination / output)


def report():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as staging:
        workdir = Path(staging)
        shutil.copy2(REPORT_DATA, workdir / REPORT_DATA.name)
        for name in ("generate_eda_report.py", "generate_word_report.py"):
            run_source(ROOT / "DS" / name, workdir)
        with (workdir / "analysis_output.txt").open("wb") as output:
            run_source(ROOT / "DS" / "analyze_metrics.py", workdir, stdout=output)
        # One original generator writes image references as absolute file URLs.
        # Keep the generated report portable when the staging folder is removed.
        markdown = workdir / "EDA_Report.md"
        content = markdown.read_text(encoding="utf-8")
        prefix = f"file:///{workdir.as_posix()}/"
        (REPORT_DIR / markdown.name).write_text(content.replace(prefix, ""), encoding="utf-8")
        shutil.copytree(workdir / "eda_images", REPORT_DIR / "eda_images", dirs_exist_ok=True)
        for name in ("EDA_Report.docx", "analysis_output.txt"):
            shutil.copy2(workdir / name, REPORT_DIR / name)


def train():
    ARTIFACTS.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as staging:
        workdir = Path(staging)
        shutil.copy2(MODEL_DATA, workdir / MODEL_DATA.name)
        with working_directory(workdir):
            results = runpy.run_path(str(MODEL_DIR / "linear_regresssion.py"))

    models = {
        "Logistic regression": results["best_log_model"],
        "Random forest": results["rf_pipeline"],
    }
    predictions = {
        "Logistic regression": results["y_pred_log"],
        "Random forest": results["y_pred_rf"],
    }
    expected = results["y_test"]
    metrics = {
        name: {
            "accuracy": accuracy_score(expected, labels),
            "classification_report": classification_report(
                expected, labels, output_dict=True, zero_division=0
            ),
        }
        for name, labels in predictions.items()
    }
    with tempfile.TemporaryDirectory(dir=ARTIFACTS) as staging:
        temp_models = Path(staging) / MODEL_FILE.name
        temp_metrics = Path(staging) / METRICS_FILE.name
        joblib.dump({"features": results["features"], "models": models}, temp_models, compress=3)
        temp_metrics.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
        temp_models.replace(MODEL_FILE)
        temp_metrics.replace(METRICS_FILE)


def capture_plots(script, destination):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    destination.mkdir(parents=True, exist_ok=True)
    show = plt.show
    figure_count = 0

    def save_figures(*args, **kwargs):
        nonlocal figure_count
        for number in plt.get_fignums():
            figure_count += 1
            plt.figure(number).savefig(
                destination / f"figure_{figure_count:03d}.png", bbox_inches="tight"
            )
        plt.close("all")

    plt.show = save_figures
    try:
        runpy.run_path(str(script), run_name="__main__")
        save_figures()
    finally:
        plt.show = show
        plt.close("all")


def plots(name):
    script, dataset = PLOTS[name]
    with tempfile.TemporaryDirectory() as staging:
        workdir = Path(staging)
        shutil.copy2(dataset, workdir / dataset.name)
        with working_directory(workdir):
            capture_plots(script, ARTIFACTS / "plots" / name)


def experiment(name):
    destination = ARTIFACTS / "experiments"
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as staging:
        workdir = Path(staging)
        shutil.copy2(MODEL_DATA, workdir / MODEL_DATA.name)
        script = MODEL_DIR / EXPERIMENTS[name]
        output = workdir / f"{name}.txt"
        with output.open("w", encoding="utf-8") as stream:
            if name == "forest-grid":
                with working_directory(workdir), redirect_stdout(stream):
                    capture_plots(script, ARTIFACTS / "plots" / name)
            else:
                run_source(script, workdir, stdout=stream)
        shutil.copy2(output, destination / output.name)
        print(output.read_text(encoding="utf-8"))


def notebook():
    try:
        import nbformat
        from nbclient import NotebookClient
    except ImportError as error:
        raise SystemExit("Install notebook support: python -m pip install nbclient ipykernel") from error

    directory = ROOT / "EDA"
    source = directory / "EDA_NOTEBOOK.ipynb"
    result = nbformat.read(source, as_version=4)
    client = NotebookClient(
        result, timeout=180, kernel_name="python3", resources={"metadata": {"path": str(directory)}}
    )
    client.execute()
    ARTIFACTS.mkdir(exist_ok=True)
    nbformat.write(result, ARTIFACTS / "EDA_NOTEBOOK_executed.ipynb")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    stages = {"inspect": inspect_data, "clean": clean, "report": report, "train": train}
    parser.add_argument("stage", choices=["all", *stages, *PLOTS, *EXPERIMENTS, "notebook"])
    stage = parser.parse_args().stage
    if stage in PLOTS:
        plots(stage)
        return
    if stage in EXPERIMENTS:
        experiment(stage)
        return
    if stage == "notebook":
        notebook()
        return
    for name in stages if stage == "all" else [stage]:
        stages[name]()
    if stage == "all":
        for name in PLOTS:
            plots(name)


if __name__ == "__main__":
    main()
