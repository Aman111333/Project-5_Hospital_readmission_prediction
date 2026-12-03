# Hospital Readmission Analytics and Prediction 

[![Python](https://img.shields.io/badge/Python-3.14%2B-blue.svg)](https://www.python.org/)
[![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20PostgreSQL-green.svg)](https://www.sqlite.org/)
[![Dashboard](https://img.shields.io/badge/UI-Streamlit-red.svg)](https://streamlit.io/)
[![Orchestration](https://img.shields.io/badge/Orchestrator-Airflow%20%7C%20Native%20Runner-orange.svg)](https://airflow.apache.org/)
[![Tests](https://img.shields.io/badge/Tests-7%2F7%20Passed-brightgreen.svg)](https://docs.pytest.org/)

**Course**: Data Engineering and MLOps  
**Project**: Project 5 — Hospital Readmission Analytics and Prediction Using Public Data  


---

## 📋 Project Overview

This repository provides an enterprise-grade, privacy-conscious healthcare data engineering pipeline using the **UCI Diabetes 130-US Hospitals (1999–2008)** public dataset. It addresses hospital readmission risk by orchestrating:
1. **Automated Data Ingestion**: Cryptographic SHA-256 integrity auditing and metadata manifest logging.
2. **Clinical Data Quality**: Sentinel missing-code handling (`'?'` $\to$ `NaN`) and clinical exclusion of deceased/hospice cases (2,426 invalid records isolated in `data/rejected/rejected_records.csv`).
3. **Clinical Feature Engineering**: ICD-9 mapping into 9 clinical chapters, cryptographic surrogate key generation, and quantification of prior admissions, medication count, and length of stay.
4. **Relational Storage & Mart**: Populating 5 star-schema tables in SQLite (`data/healthcare.db`) and providing full PostgreSQL DDL.
5. **Interactive Clinical Dashboard**: 5-indicator Streamlit analytics application with high-risk cohort filtering and CSV export.
6. **Comprehensive Project Report**: Full 8–10 page formal report in [`reports/PROJECT_REPORT.md`](reports/PROJECT_REPORT.md).

---

## 📍 Project Folder Location
```plaintext
C:\Users\Downloads\mlops
```

---

## ⚡ How to Run (Multiple Easy Methods)

### Method A: 1-Click Windows Batch Runner (Easiest)
Simply double-click [`run.bat`](run.bat) in the project folder, or run in terminal:
```cmd
run.bat
```
*This automatically checks dependencies, executes the ETL pipeline, and launches the live dashboard.*

---

### Method B: PowerShell / Terminal Execution

#### 1. Navigate to the project directory:
```powershell
cd C:\Users\navee\Downloads\mlops
```

#### 2. Install dependencies:
```powershell
pip install -r requirements.txt
```

#### 3. Run the ETL data pipeline (~24 seconds):
```powershell
python run_pipeline.py
```
*Ingests 101,766 records, performs data quality checks, maps ICD-9 codes, generates surrogate keys, populates the database, and exports sample tables.*

#### 4. Launch the 4K 120fps Streamlit Dashboard:
```powershell
streamlit run app/streamlit_app.py
```
*Opens automatically at `http://localhost:8501` featuring all 5 interactive clinical indicators.*

#### 5. Run the Automated Unit Tests:
```powershell
python -m pytest tests/test_pipeline.py -v
```
*(All 7 tests pass with 100% success rate).*

---

## 📦 Part 1 Submission Package Checklist

| Item | Required Deliverable | Repository File Location |
| :---: | :--- | :--- |
| **1** | Source code and ETL scripts | [`src/ingestion/`](src/ingestion/), [`src/pipeline/`](src/pipeline/), [`src/database/`](src/database/) |
| **2** | Airflow DAG or approved workflow | [`dags/hospital_readmission_dag.py`](dags/hospital_readmission_dag.py), [`run_pipeline.py`](run_pipeline.py) |
| **3** | Database schema and sample populated tables | [`sql/schema_sqlite.sql`](sql/schema_sqlite.sql), [`sql/schema_postgres.sql`](sql/schema_postgres.sql), [`data/sample_tables/`](data/sample_tables/) |
| **4** | Dataset source info and access instructions | [`docs/DATASET_INFO.md`](docs/DATASET_INFO.md) |
| **5** | Architecture diagram and pipeline flow | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| **6** | Data dictionary and validation rules | [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md) |
| **7** | Streamlit interactive dashboard | [`app/streamlit_app.py`](app/streamlit_app.py) |
| **8** | Project report (8–10 pages equivalent) | [`reports/PROJECT_REPORT.md`](reports/PROJECT_REPORT.md) |
| **9** | Screenshots & execution evidence | [`reports/execution_evidence/`](reports/execution_evidence/) (`.log`, `.json`) |
| **10**| README with setup and run instructions | [`README.md`](README.md) (this document) |

---

## 📂 Repository Directory Layout

```plaintext
mlops/
├── README.md                              # Complete setup and execution guide (Item 10)
├── requirements.txt                      # Project dependencies
├── run_pipeline.py                       # 1-click end-to-end execution runner
├── data/
│   ├── raw/                              # Downloaded raw UCI dataset zip and extracted CSV
│   │   ├── diabetic_data.csv
│   │   ├── IDs_mapping.csv
│   │   └── extraction_manifest.json      # Cryptographic hash & ingestion metadata
│   ├── staging/                          # Staging dataset and data quality audit report
│   │   ├── cleaned_staging_data.csv
│   │   └── data_quality_report.json
│   ├── curated/                          # Fully transformed dimensional CSVs
│   │   ├── patient_summary.csv           # 69,987 unique patient profiles
│   │   ├── admission.csv                 # 99,340 curated encounters
│   │   ├── diagnosis.csv                 # 99,340 diagnostic records
│   │   ├── readmission.csv               # 99,340 readmission labels
│   │   └── healthcare_mart.csv           # 99,340 denormalized mart rows
│   ├── rejected/                         # Log of rejected/invalid records
│   │   └── rejected_records.csv          # 2,426 expired/hospice records with reasons
│   ├── sample_tables/                    # Exported sample tables for submission (Item 3)
│   │   ├── sample_patient_summary.csv
│   │   ├── sample_admission.csv
│   │   ├── sample_diagnosis.csv
│   │   ├── sample_readmission.csv
│   │   ├── sample_healthcare_mart.csv
│   │   └── sample_tables_manifest.json
│   └── healthcare.db                     # Populated SQLite analytical database
├── dags/
│   └── hospital_readmission_dag.py       # Apache Airflow DAG definition (Item 2)
├── sql/
│   ├── schema_postgres.sql               # PostgreSQL production DDL (Item 3)
│   └── schema_sqlite.sql                 # SQLite production DDL (Item 3)
├── src/
│   ├── ingestion/
│   │   └── ingest.py                     # UCI downloader, hashing, extraction logging (Item 1)
│   ├── pipeline/
│   │   ├── data_quality.py               # Missing values ('?'), range checks, rejection log
│   │   ├── icd9_mapper.py                # ICD-9 coding to clinical diagnostic categories
│   │   └── transform.py                  # Surrogate key generation, feature engineering, marts
│   ├── database/
│   │   └── db_manager.py                 # Schema migration, transaction bulk loader
│   └── orchestrator.py                   # Sequential ETL orchestrator with status & telemetry
├── app/
│   └── streamlit_app.py                  # Interactive 5-view Streamlit dashboard (Item 7)
├── docs/
│   ├── ARCHITECTURE.md                   # Multi-layer architectural diagram and pipeline flow (Item 5)
│   ├── DATASET_INFO.md                   # Dataset provenance, citations, access instructions (Item 4)
│   └── DATA_DICTIONARY.md                # Field specs, types, validation rules (Item 6)
├── reports/
│   ├── PROJECT_REPORT.md                 # Formal 8–10 page academic project report (Item 8)
│   └── execution_evidence/               # Automated run logs and execution audit records (Item 9)
│       ├── pipeline_execution.log
│       └── pipeline_run_summary.json
└── tests/
    └── test_pipeline.py                  # Automated unit and integration tests (Item 9)
```

---

## 📊 Streamlit Dashboard: 5 Visual Indicators

The web application ([`app/streamlit_app.py`](app/streamlit_app.py)) includes five interactive clinical views:
1. **Readmission Rate by Age Group & Demographics**: Grouped bar charts exploring readmission risk across chronological age brackets and racial cohorts.
2. **Readmission by Diagnosis Category & Medical Specialty**: Horizontal risk rankings comparing Circulatory, Diabetes, Respiratory, and Digestive conditions alongside top clinical departments.
3. **Length-of-Stay (LOS) Analysis**: Box plots and non-linear risk curves highlighting the correlation between hospitalization duration and 30-day readmissions.
4. **Admission Sources & Discharge Destinations**: Inflow analysis (Emergency vs. Referral) and destination impacts (Home vs. Skilled Nursing Facilities).
5. **High-Risk Cohort Explorer**: Interactive multi-slider query tool filtering patients by polypharmacy, prior hospitalizations, and HbA1c stability, with instant CSV download.

---

## 🛠️ Verification & Testing

Run the automated test suite:
```bash
python -m pytest tests/test_pipeline.py -v
```

Inspect database table record counts directly:
```bash
python -c "import sqlite3; con = sqlite3.connect('data/healthcare.db'); print({t[0]: con.execute(f'select count(*) from {t[0]}').fetchone()[0] for t in con.execute(\"SELECT name FROM sqlite_master WHERE type='table';\").fetchall()})"
```
*Expected output*:
```json
{
  "patient_summary": 69987,
  "admission": 99340,
  "diagnosis": 99340,
  "readmission": 99340,
  "healthcare_mart": 99340
}
```

---

## 🚀 Part 2 MLOps Extension Preview

The curated `healthcare_mart` is ready to be directly ingested into Part 2:
- Machine Learning Models: Logistic Regression, Random Forest, XGBoost.
- Experiment Tracking: MLflow parameters, metrics (Recall, Precision, ROC-AUC, Brier score), and artifacts.
- Prediction Serving: FastAPI REST endpoint containerized in Docker.
- Explainability: SHAP summary plots and individual patient risk attribution.

Alternate Running this project locally manualy


Open the project folder in VS Code (`d:\pro\mlops`). Then open three terminals with **Terminal → New Terminal**. Use the `+` button for each extra one. Run one command in each terminal.

**Setup (first time only, in any terminal):**
```powershell
cd d:\pro\mlops
python -m pip install -r requirements.txt
```

**Optional: rebuild the data and model.** They already exist, so you can skip this unless you want a fresh run.
```powershell
python run_pipeline.py
```

**Terminal 1: Streamlit dashboard** at http://localhost:8501
```powershell
cd d:\pro\mlops
python -m streamlit run app/streamlit_app.py
```

**Terminal 2: Prediction API** at http://localhost:8000 (docs at `/docs`)
```powershell
cd d:\pro\mlops
python app/api.py
```

**Terminal 3: Airflow UI** at http://localhost:8088
```powershell
cd d:\pro\mlops
python app/airflow_webserver.py
```

- **Stopping:** press `Ctrl+C` in a terminal to stop that server.
- **Working directory:** run all commands from `d:\Amaan\mlops`. The paths such as `models/best_model.pkl` are relative to that folder.
- **Docker alternative:** `docker compose up --build` starts everything from the compose file. That runs the real Apache Airflow, not the standalone UI above, so it behaves differently.
- **Shortcut:** `run.bat` installs the requirements, runs the pipeline and launches Streamlit in one step. `run_airflow.bat` starts the Airflow UI through Docker.
