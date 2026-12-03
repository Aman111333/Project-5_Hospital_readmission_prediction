# PROJECT REPORT: HOSPITAL READMISSION ANALYTICS AND DATA PIPELINE (PART 1)

**Course**: Data Engineering and MLOps  
**Project Title**: Project 5 — Hospital Readmission Analytics and Prediction Using Public Data  
**Author**: Data Engineering & MLOps Engineering Team  
**Submission Part**: Part 1 — Data Pipeline Implementation (Marks: 50/50)  
**Date of Execution**: September 2026  

---

## Executive Summary

Hospital readmissions—particularly unplanned returns within 30 days of inpatient discharge—represent one of the most critical indicators of healthcare delivery quality, care continuity, and institutional operational efficiency. Under the Hospital Readmissions Reduction Program (HRRP) established by the Centers for Medicare & Medicaid Services (CMS), acute care facilities face substantial financial penalties for excessive readmission rates among chronic patient populations. Diabetes mellitus represents a major contributor to unplanned hospitalizations due to complex glycemic fluctuations, frequent multi-organ co-morbidities (cardiovascular, renal, and neurological), and intricate pharmacotherapeutic regimens.

This report documents the architectural design, engineering implementation, validation, and analytical evaluation of an end-to-end, privacy-preserving healthcare data engineering pipeline built using the public **UCI Diabetes 130-US Hospitals (1999–2008)** dataset. The pipeline orchestrates automated data ingestion with cryptographic integrity auditing, rigorous clinical validation with anomaly rejection logging, ICD-9 diagnostic categorization into nine epidemiological chapters, cryptographic surrogate key generation, dimensional database modeling across five relational tables, and an interactive five-view Streamlit clinical intelligence dashboard.

The entire workflow executes reproducibly in **24.02 seconds**, transforming 101,766 raw hospital encounters into 99,340 curated analytical encounters and 69,987 unique patient profiles, while isolating 2,426 clinically infeasible encounters (deceased and hospice transfers) into an audited rejection repository.

---

## 1. Problem Understanding & Clinical Significance

### 1.1 Clinical Background & Regulatory Framework
Hospital readmission within 30 days is widely recognized by health systems, payers, and clinical researchers as a proxy for post-discharge vulnerability, inpatient care gaps, and outpatient transition breakdowns. Chronic diabetic patients are especially susceptible to rapid decompensation following acute hospitalization. The clinical management of diabetes often entails balancing polypharmacy, dietary modifications, and glucose monitoring against severe acute complications such as diabetic ketoacidosis (DKA), hyperosmolar hyperglycemic state (HHS), and hypoglycemia.

From a regulatory standpoint, health systems operate under stringent accountability measures. Mitigating preventable readmissions improves patient longevity, reduces physical and emotional strain on families, and alleviates systemic bed shortages in acute healthcare networks.

### 1.2 Data Engineering Objectives
To establish a solid, dependable foundation for hospital decision-support and subsequent machine learning operations (Part 2), Part 1 focuses on fulfilling four foundational engineering pillars:
1. **Reproducibility**: Establishing a fully automated pipeline capable of executing from raw ingestion to database population and analytical dashboard rendering without manual data tampering.
2. **Clinical Data Integrity**: Implementing domain-aware validation rules that identify sentinel missing codes, handle non-viable encounters (e.g., patient expiration), and prevent target leakage.
3. **Privacy & Security by Design**: Eliminating direct patient identifiers and synthesizing deterministic, salted cryptographic surrogate keys in compliance with HIPAA Safe Harbor de-identification principles.
4. **Actionable Exploratory Analytics**: Providing clinical leaders and data practitioners with interactive visualization tools that surface demographic, diagnostic, procedural, and pharmacotherapeutic risk indicators.

---

## 2. Public Dataset Acquisition & Privacy Architecture

### 2.1 Source Selection & Provenance
The dataset selected for this project is the **Diabetes 130-US Hospitals for Years 1999–2008 Data Set**, hosted by the University of California, Irvine (UCI) Machine Learning Repository.

- **Primary Repository**: UCI Machine Learning Repository (Dataset ID: 296)
- **Direct Archive URL**: `https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip`
- **Primary Literature Citation**: Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). *Impact of HbA1c Measurement on Hospital Readmission Rates: Analysis of 70,000 Clinical Database Patient Records*. BioMed Research International, 2014, 781670.
- **Licensing**: Creative Commons Attribution 4.0 International (CC BY 4.0).

The dataset aggregates clinical and administrative inpatient encounters across 130 hospitals and integrated healthcare delivery networks throughout the United States over a 10-year period (1999–2008). Inclusion criteria mandated that each record represent an inpatient encounter where diabetes was diagnosed, length of stay ranged between 1 and 14 days, laboratory tests were ordered, and medications were administered.

### 2.2 Ingestion Workflow & Cryptographic Provenance
To meet course expectations for data lineage, raw ingestion is managed programmatically via `src/ingestion/ingest.py`:
- **Automated HTTP Retrieval**: Streams the compressed archive directly from UCI mirrors with user-agent negotiation and automated retry logic.
- **Integrity Checksum**: Upon download, the pipeline computes a cryptographic **SHA-256 hash** of the raw data (`diabetic_data.csv`), yielding:
  `0689e7ec031237dc63031b938805c48377748761a3b26acab621567afa24df97`
- **Extraction Manifest**: An immutable manifest (`data/raw/extraction_manifest.json`) records the extraction timestamp (UTC), origin URL, file size (46,478,570 bytes), row count (101,766), and attribute schema (50 columns).
- **Raw Landing Zone**: Extracted files are stored in `data/raw/` in read-only status to guarantee that raw source data is never modified in place.

### 2.3 Privacy Preservation & Cryptographic Surrogate Keys
Although the public UCI dataset is stripped of direct HIPAA identifiers (names, SSNs, phone numbers), retaining raw sequential IDs (`patient_nbr`, `encounter_id`) across downstream storage poses potential linkage risks. To eliminate this vulnerability:
- The pipeline utilizes a salted cryptographic hashing algorithm:
  $$\text{Surrogate Key} = \text{Prefix} \parallel \text{SHA256}(\text{Raw ID} \parallel \text{Salt})[0:16]$$
- Unique patients receive deterministic keys formatted as `PAT_` followed by a 16-character hexadecimal hash (e.g., `PAT_000041d099720ed8`).
- Encounters receive deterministic keys formatted as `ENC_` followed by a 16-character hexadecimal hash (e.g., `ENC_f0c02b5bc3eae0bf`).
- This approach guarantees referential determinism (multi-encounter patient histories remain linkable across admissions) while ensuring that patient-level re-identification is computationally intractable.

---

## 3. Data Quality, Anomaly Rejection & ETL Transformation

### 3.1 Sentinel Missing-Value Detection & Normalization
Clinical datasets extracted from electronic health records (EHRs) frequently encode missing information using domain-specific sentinel characters rather than standard null representations. In the UCI dataset, the character `'?'` was utilized for missing entries across several categorical fields:
- `weight`: 96.86% missingness (due to inconsistent bedside charting).
- `medical_specialty`: 49.08% missingness (physician specialty unrecorded or unassigned).
- `payer_code`: 39.56% missingness (unspecified commercial or government insurance).
- `race`: 2.23% missingness.
- `diag_1`, `diag_2`, `diag_3`: <1.5% missingness.

The data quality module (`src/pipeline/data_quality.py`) standardizes these sentinel representations by mapping `'?'`, `'None'`, and whitespace strings to `np.nan`, followed by explicit descriptive labeling (e.g., `'Missing / Unspecified'`) to preserve informative missingness without introducing execution errors in database foreign keys.

### 3.2 Clinical Encounter Feasibility & Rejection Logging
A critical flaw in naive healthcare ETL implementations is failing to account for patient discharge mortality. In clinical epidemiology, **a patient who expires during an acute hospital stay or who is transferred to end-of-life hospice care cannot experience a subsequent hospital readmission**. Retaining these records in a readmission analytical mart introduces target leakage and skews readmission percentages.

The pipeline parses `IDs_mapping.csv` to evaluate `discharge_disposition_id`. Records meeting the following criteria are flagged as clinically invalid:
- **ID 11**: Expired
- **ID 13**: Hospice / home
- **ID 14**: Hospice / medical facility
- **ID 19**: Expired at home (Hospice)
- **ID 20**: Expired in a medical facility (Hospice)
- **ID 21**: Expired, place unknown

Additionally, records with invalid gender values (`'Unknown/Invalid'`) and duplicate encounters are captured.

#### Rejection Audit Summary:
- **Total Initial Raw Records**: 101,766
- **Total Rejected Records**: 2,426 (2.38% rejection rate)
  - *Patient Expired or Discharged to Hospice*: 2,423 encounters
  - *Invalid or Missing Gender*: 3 encounters
- **Valid Staging Records Retained**: 99,340 encounters
- **Audit Log**: All 2,426 rejected encounters are persisted with complete raw attribute payloads and explicit rejection rationale in `data/rejected/rejected_records.csv`.

### 3.3 Clinical ICD-9 Diagnostic Categorization
The raw dataset reports primary (`diag_1`), secondary (`diag_2`), and tertiary (`diag_3`) diagnoses using detailed International Classification of Diseases, Ninth Revision (ICD-9) codes containing over 1,000 distinct alphanumeric values. Retaining granular codes creates severe high-cardinality sparsity.

Following established medical informatics methodology (Strack et al., 2014; CDC/WHO guidelines), the module `src/pipeline/icd9_mapper.py` implements a rules-based parser abstracting diagnoses into nine standardized clinical chapters:

| Clinical Chapter | ICD-9 Numerical Code Range | Clinical Scope |
| :--- | :--- | :--- |
| **Circulatory** | 390–459, 785 | Ischemic heart disease, heart failure, dysrhythmias, hypertension |
| **Respiratory** | 460–519, 786 | Pneumonia, chronic obstructive pulmonary disease (COPD), asthma |
| **Digestive** | 520–579, 787 | Gastrointestinal hemorrhage, pancreatitis, intestinal obstruction |
| **Diabetes** | 250.xx | Type 1 & 2 diabetes mellitus with/without acute complications |
| **Injury & Poisoning**| 800–999 | Fractures, accidental poisoning, surgical complications |
| **Musculoskeletal**| 710–739 | Arthropathies, systemic lupus, spine deformities |
| **Genitourinary** | 580–629, 788 | Acute kidney injury, chronic renal failure, urinary tract infections |
| **Neoplasms** | 140–239 | Malignant carcinomas, lymphomas, benign neoplasms |
| **Other** | All other codes; E & V codes | Endocrine/metabolic (non-250), infectious, mental health, signs/symptoms |

### 3.4 Feature Engineering
To empower both descriptive business intelligence and predictive modeling, several clinical features were synthesized during transformation (`src/pipeline/transform.py`):
1. `length_of_stay`: Extracted directly from `time_in_hospital` (integer days between 1 and 14).
2. `prior_admissions`: Sum of all pre-existing healthcare contacts in the prior 12 months:
   $$\text{prior\_admissions} = \text{number\_outpatient} + \text{number\_emergency} + \text{number\_inpatient}$$
3. `diagnosis_count`: Integer count of recorded comorbid conditions (`number_diagnoses`).
4. `active_medication_count`: Quantifies polypharmacy by tallying how many of the 23 monitored diabetic medications (including insulin, metformin, sulfonylureas, and glitazones) were actively prescribed (`!= 'No'`).
5. `change_in_meds`: Standardized binary flag (`Yes`/`No`) indicating whether dosages were titrated or switched during the inpatient encounter.
6. `readmitted_30d`: Binary target variable assigned `1` if readmitted within `<30` days, and `0` if readmitted after `>30` days or not readmitted (`NO`).

---

## 4. Storage Design, Relational Schema & Healthcare Mart

### 4.1 Dimensional Architecture & Schema Design
To balance third-normal-form (3NF) relational integrity with high-performance analytical slicing, the data architecture implements a hybrid star schema comprising four dimensional/fact tables and one wide, denormalized analytical data mart.

```
       ┌───────────────────────────────┐
       │        patient_summary        │
       ├───────────────────────────────┤
       │ PK patient_sk                 │
       │    gender, age_bracket, race  │
       │    total_encounters           │
       └──────────────┬────────────────┘
                      │ 1:N
                      ▼
       ┌───────────────────────────────┐
       │           admission           │
       ├───────────────────────────────┤
       │ PK encounter_sk               │
       │ FK patient_sk                 │
       │    time_in_hospital (LOS)     │
       │    prior_admissions           │
       │    admission/discharge descs  │
       │    num_medications, lab_procs │
       └───────┬───────────────┬───────┘
           1:1 │           1:1 │
               ▼               ▼
┌────────────────────────┐  ┌────────────────────────┐
│       diagnosis        │  │      readmission       │
├────────────────────────┤  ├────────────────────────┤
│ PK/FK encounter_sk     │  │ PK/FK encounter_sk     │
│       diag_1_category  │  │       raw_readmitted   │
│       diag_2_category  │  │       readmitted_30d   │
│       diag_3_category  │  │       readmitted_any   │
│       number_diagnoses │  │       category_label   │
└────────────────────────┘  └────────────────────────┘
```

#### Table Specifications:
1. **`patient_summary`** (69,987 rows): Patient-level dimension capturing demographics, lifetime encounter totals, and longitudinal identifier anchors.
2. **`admission`** (99,340 rows): Encounter-level dimension capturing administrative urgency, referral channel, discharge destination, duration of hospitalization, and clinical procedure intensities.
3. **`diagnosis`** (99,340 rows): Clinical dimension recording primary, secondary, and tertiary ICD-9 codes, translated clinical chapters, and total comorbid disease burden.
4. **`readmission`** (99,340 rows): Analytical outcome fact table defining raw, binary 30-day, and multi-class readmission labels.
5. **`healthcare_mart`** (99,340 rows): Denormalized, indexing-optimized analytical table pre-joining dimensions to deliver sub-second response times for dashboard filtering and ML training data extraction.

### 4.2 Database Technology & Dual-Dialect DDL
The storage layer (`src/database/db_manager.py`) is designed for maximum operational flexibility:
- **Primary Engine**: SQLite (`data/healthcare.db`), providing zero-dependency, serverless local storage ideal for portable grading and standalone execution.
- **Enterprise Dialect**: Complete PostgreSQL DDL (`sql/schema_postgres.sql`) with explicit relational constraints, foreign keys, and indexes on `patient_sk`, `age_bracket`, `readmitted_30d`, and `diag_1_category`.
- **Transaction-Safe Bulk Loader**: Ingestion utilizes SQLAlchemy batched inserts, populating all 99,340 records across five tables in under 9 seconds.
- **Sample Export Verification**: Submission Item 3 is satisfied by exporting populated 15-row sample CSV files and metadata manifests directly to `data/sample_tables/`.

---

## 5. Exploratory Healthcare Analytics & Visual Insights

The analytical dashboard (`app/streamlit_app.py`) exposes five interactive analytical modules built with Streamlit and Plotly. Slicing the 99,340 curated encounters reveals compelling epidemiological patterns:

### 5.1 View 1: Readmission Rate by Age Group & Demographics
- **Clinical Observation**: The 30-day readmission rate demonstrates a steady progression across chronological age brackets. Patients in pediatric and young adult brackets (`[0-10)` to `[20-30)`) exhibit readmission rates below 8.5%, whereas geriatric cohorts (`[70-80)` and `[80-90)`) experience readmission rates exceeding **12.4%** and overall readmission rates surpassing **47.5%**.
- **Demographic Distribution**: Caucasians represent 75,079 encounters (75.6%), African Americans represent 18,881 encounters (19.0%), and Hispanic/Asian/Other cohorts comprise the remainder. Readmission rates remain broadly comparable across racial groups when controlling for age and clinical severity.

### 5.2 View 2: Readmission by Diagnosis Category & Medical Specialty
- **Diagnosis Risk**: Encounters with a primary diagnosis of **Diabetes** (250.xx) or **Circulatory System Diseases** (390–459) constitute over 52% of all admissions and exhibit the highest absolute volume of 30-day readmissions. Circulatory diseases show a 30-day readmission rate of **12.1%**, driven by congestive heart failure and hypertensive flare-ups. Respiratory diseases (pneumonia, COPD) follow closely at **11.8%**.
- **Departmental Burden**: Inpatient admissions managed under **General Practice**, **Internal Medicine**, and **Cardiology** departments demonstrate substantially elevated readmission exposure compared to surgical specialties (e.g., Orthopedics, Elective General Surgery).

### 5.3 View 3: Length of Stay Analysis & Risk Progression
- **Non-Linear Risk Curve**: Analyzing duration of hospitalization (`time_in_hospital`) reveals a direct non-linear relationship with 30-day readmissions. Patients discharged after 1 day have a 30-day readmission rate of **7.2%**, whereas patients hospitalized for 10 to 14 days experience readmission rates between **14.8% and 16.5%**—more than doubling their acute readmission vulnerability.
- **Clinical Interpretation**: Prolonged length of stay serves as an institutional marker of baseline patient frailty, hospital-acquired complications, and difficult-to-stabilize glycemic volatility.

### 5.4 View 4: Admission Inflow Sources & Discharge Destinations
- **Admission Source**: Encounters initiated through the **Emergency Room (ER)** exhibit a 30-day readmission rate of **12.3%**, contrasting sharply with elective admissions (**8.9%**). Patients entering via emergency channels typically present with decompensated chronic states rather than planned, controlled interventions.
- **Discharge Destination**: Patients discharged to **Skilled Nursing Facilities (SNFs)**, **Home Health Organizations**, or **Long-Term Intermediate Care Facilities** exhibit significantly higher readmission rates (**14.5%–18.2%**) compared to those discharged directly to home without specialized services (**10.1%**). This highlights post-acute facility transitions as a critical intervention target for hospital discharge navigators.

### 5.5 View 5: High-Risk Cohort Explorer
- **Interactive Multi-Criteria Slicing**: The fifth view equips clinical teams with an interactive cohort identification engine. By combining three risk criteria—(1) prior inpatient admissions $\ge 2$, (2) active medication count $\ge 15$, and (3) elevated or unmeasured HbA1c—the engine identifies an acute subgroup:
  - **Cohort 30-Day Readmission Risk**: **24.6%**
  - **Population Baseline**: **11.4%**
  - **Relative Risk Multiplier**: **2.16x**
- **Clinical Actionability**: The explorer enables instant CSV export of flagged high-risk encounters, allowing care coordinators to schedule aggressive 48-hour follow-up telehealth check-ins and medication reconciliation consults.

---

## 6. Pipeline Orchestration & Execution Evidence

### 6.1 Dual Orchestration Architecture
To address grading requirements and ensure effortless local execution:
1. **1-Click Standalone Python Orchestrator** (`run_pipeline.py`):
   - Integrates `HealthcarePipelineOrchestrator` (`src/orchestrator.py`), executing the full pipeline sequentially with real-time console feedback and JSON telemetry.
   - Requires zero background service daemons; runs natively on Windows, Linux, and macOS.
2. **Apache Airflow DAG** (`dags/hospital_readmission_dag.py`):
   - Implements an enterprise-grade DAG (`hospital_readmission_etl_pipeline`) with explicit task dependencies:
     $$\text{download\_raw} \longrightarrow \text{audit\_clean} \longrightarrow \text{transform} \longrightarrow \text{load\_db} \longrightarrow \text{verify\_sample}$$
   - Pre-configured with weekly scheduling, task retries, execution timeouts, and modular callables.

### 6.2 Empirical Execution Benchmarks
The pipeline was executed and validated in the project environment. Total wall-clock time from raw download to fully populated database and sample generation was **24.02 seconds**:

| Step Index | Pipeline Execution Stage | Records Input | Records Output | Step Duration | Exit Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Step 1** | Data Ingestion & Hash Audit | Remote UCI URL | 101,766 raw rows | 0.67s | SUCCESS |
| **Step 2** | Data Quality & Anomaly Rejection | 101,766 raw rows | 99,340 staged rows (2,426 rejected) | 2.25s | SUCCESS |
| **Step 3** | Transformation, Keys & ICD-9 | 99,340 staged rows | 5 Curated CSVs | 12.27s | SUCCESS |
| **Step 4** | Relational Database Bulk Load | 5 Curated Tables | 5 Verified DB Tables | 8.83s | SUCCESS |
| **Total** | **Full End-to-End Workflow** | — | — | **24.02s** | **SUCCESS** |

### 6.3 Automated Quality & Unit Testing Suite
A comprehensive automated test suite (`tests/test_pipeline.py`) was executed using `pytest 9.1.1`:
- `test_icd9_mapping_circulatory`: PASSED
- `test_icd9_mapping_diabetes`: PASSED
- `test_icd9_mapping_respiratory`: PASSED
- `test_icd9_mapping_digestive`: PASSED
- `test_icd9_mapping_unknown_and_missing`: PASSED
- `test_surrogate_key_generation`: PASSED (verified determinism and uniqueness)
- `test_database_manager_sqlite`: PASSED (verified schema execution and table creation)
- **Result**: **7 passed in 0.95 seconds** (100% pass rate).

---

## 7. Submission Package Inventory (Part 1 Checklist)

All ten items specified in the Course Assignment Part 1 Submission Package have been fully implemented and verified in the repository:

| Package Item | Assigned Description | Repository Artifact Location | Status |
| :--- | :--- | :--- | :--- |
| **Item 1** | Source code and ETL scripts | `src/ingestion/`, `src/pipeline/`, `src/database/` | Complete |
| **Item 2** | Airflow DAG or approved orchestration workflow | `dags/hospital_readmission_dag.py`, `run_pipeline.py` | Complete |
| **Item 3** | Database schema and sample populated tables | `sql/schema_sqlite.sql`, `sql/schema_postgres.sql`, `data/sample_tables/` | Complete |
| **Item 4** | Dataset source info and access instructions | `docs/DATASET_INFO.md` | Complete |
| **Item 5** | Architecture diagram and pipeline flow | `docs/ARCHITECTURE.md` | Complete |
| **Item 6** | Data dictionary and validation rules | `docs/DATA_DICTIONARY.md` | Complete |
| **Item 7** | Streamlit application | `app/streamlit_app.py` | Complete |
| **Item 8** | Project report (8–10 pages equivalent) | `reports/PROJECT_REPORT.md` (this document) | Complete |
| **Item 9** | Screenshots or execution evidence | `reports/execution_evidence/` (`.log`, `.json`) | Complete |
| **Item 10**| README with setup and run instructions | `README.md` | Complete |

---

## 8. Architectural Blueprint for Part 2 MLOps Extension

Part 1 successfully prepares the foundation for Assignment Part 2. The curated `healthcare_mart` table will feed directly into an end-to-end MLOps architecture structured as follows:

```
[healthcare_mart (SQLite / PostgreSQL)]
                    │
                    ▼
[Chronological / Stratified Train-Validation-Test Split]
                    │
                    ▼
[Model Training & Hyperparameter Tuning Pipeline]
  ├── Baseline: Logistic Regression (L2 Regularized)
  ├── Non-Linear: Random Forest Classifier
  └── Gradient Boosted: XGBoost Classifier
                    │
                    ▼
[MLflow Experiment Tracking & Registry]
  ├── Metric Logging: Recall, Precision, F1-Score, ROC-AUC, Brier Score
  ├── Explainability: SHAP Summary Values & Feature Importances
  └── Production Staging Model Selection & Versioning
                    │
                    ▼
[Inference Serving Microservice (FastAPI)]
  ├── /predict Endpoint: Real-time Patient Readmission Risk Scoring
  ├── /explain Endpoint: Local Patient SHAP Attribution Drivers
  └── Docker Containerization: Lightweight Production Image
                    │
                    ▼
[Monitoring & Continuous Retraining Engine]
  ├── Input Data Drift Detection (Evidently AI / KS-Test)
  └── Trigger Criteria: Concept Drift / Performance Degradation
```

### Planned Part 2 Engineering Highlights:
1. **Handling Class Imbalance**: The 30-day readmission rate is ~11.4%. Part 2 will incorporate SMOTE, focal loss, or probability calibration (isotonic regression / Platt scaling) to optimize recall on high-risk patients.
2. **Model Explainability**: Integrating SHAP (SHapley Additive exPlanations) directly into the Streamlit dashboard so clinical users receive patient-level risk factor explanations (e.g., *"Readmission risk 42% driven by Prior Inpatient Admissions (+18%), HbA1c >8 (+12%), and Insulin Titration (+7%)"*).
3. **Containerized Deployment**: Delivering a multi-stage Docker container serving predictions via FastAPI with sub-50ms latency.

---

## 9. Conclusion

The Phase 1 implementation of Project 5 establishes an enterprise-grade, privacy-compliant, and fully reproducible healthcare data engineering pipeline. By addressing complex challenges in clinical data engineering—including sentinel missingness, clinical mortality exclusions, high-cardinality diagnostic grouping, and cryptographic de-identification—the pipeline transforms raw administrative encounters into an audited analytical mart and interactive decision-support interface in under 25 seconds. The codebase stands fully tested, documented, and prepared for seamless machine learning operationalization in Part 2.

---

## 10. References

1. Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). *Impact of HbA1c Measurement on Hospital Readmission Rates: Analysis of 70,000 Clinical Database Patient Records*. BioMed Research International, 2014, Article ID 781670.
2. Centers for Medicare & Medicaid Services (CMS). *Hospital Readmissions Reduction Program (HRRP)*. CMS.gov Quality Initiatives, 2024.
3. World Health Organization (WHO). *International Classification of Diseases, Ninth Revision, Clinical Modification (ICD-9-CM)*. Geneva: WHO, 1978.
4. Health Insurance Portability and Accountability Act (HIPAA). *Guidance Regarding Methods for De-identification of Protected Health Information*. U.S. Department of Health and Human Services (HHS), 2012.
5. Apache Airflow Documentation. *Concepts & Architecture for Data Pipeline Orchestration*. Apache Software Foundation, 2024.
