# Early Disease Detection
A Streamlit data analytics project with two separate data branches and a demonstration form. The original cleaning, exploratory analysis and training scripts retain their supplied code.

## Run locally

Use Python 3.12 in a fresh virtual environment. From the project directory:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard overview opens without data. To run the full analytics workflow, restore the following inputs locally from your original archive or supply authorized, schema-compatible replacements. These files are ignored by Git.

- `Data/realistic_early_disease.csv` for modeling and inspection
- `DS/Enhanced_Lab_test_dataset.csv` for lab cleaning
- `DS/Filtered_Diabetes_Heart_Hypertension.xlsx` for reporting
- `EDA/reprocessed_dataset.xlsx` for dataset exploration

Then run `python workflow.py all` to regenerate local models, reports and plots. To run standalone scripts from Model building/, place a local copy of the modeling CSV in that directory as needed. The release contains source and notebooks with saved outputs cleared.

## Individual stages

| Command | Input | Output |
| --- | --- | --- |
| `python workflow.py inspect` | Modeling CSV | Output from the original dataset and feature inspection scripts |
| `python workflow.py clean` | `DS/Enhanced_Lab_test_dataset.csv` | Three independent output folders under `artifacts/cleaning/`, one per existing cleaning script |
| `python workflow.py report` | `Main_Dataset_Filtered` in the supplied DS workbook | Markdown and Word reports, chart images and metric text under `artifacts/reports/` |
| `python workflow.py train` | `Data/realistic_early_disease.csv` | Both fitted pipelines and their holdout metrics under `artifacts/` |
| `python workflow.py dataset-eda` | Main EDA workbook | Original charts under `artifacts/plots/dataset-eda/` |
| `python workflow.py lab-eda` or `python workflow.py lab-eda-report` | Supplied DS workbook | Original lab charts in separate folders under `artifacts/plots/` |
| `python workflow.py forest-grid` | Same modeling CSV | Original random forest grid experiment, saved metrics and a confusion matrix |
| `python workflow.py text-features` | Same modeling CSV | Original text-feature experiment and saved metrics |

The report uses the supplied workbook. The archive does not contain a recipe to derive that workbook or the modeling CSV from the raw lab CSV. The modeling flow uses the copy in `Data/`; the original copy in `Model building/` is identical in the original archive.

The original EDA notebooks are under `EDA/`. Open `EDA_NOTEBOOK.ipynb` with its working directory set to `EDA/`, or install `nbclient ipykernel` and run `python workflow.py notebook` to write an executed copy under `artifacts/`. The legacy `EDA 2.ipynb` references upstream files absent from the upload, so it is retained for reference. The additional experiment scripts are optional and can take substantially longer than the dashboard training step.

This project is an educational demonstration. Its predictions and holdout scores do not establish clinical validity.

## License

Original project code is available under the [MIT License](LICENSE). Third-party components retain their respective licenses.
