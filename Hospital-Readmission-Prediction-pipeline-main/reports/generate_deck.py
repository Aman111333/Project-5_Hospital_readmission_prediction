"""
Script to generate a PowerPoint presentation for Project 5 (Phase 1).
Presenters: Muhammad Ahmad and Mohammad Aman
Course: Data Engineering and MLOps
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck(output_filename="PulseIQ_Phase1_Presentation.pptx"):
    prs = Presentation()
    # 16:9 Widescreen standard
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_slide_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_DARK = RGBColor(10, 15, 29)        # #0A0F1D Deep Navy
    CARD_BG = RGBColor(21, 29, 47)        # #151D2F Card Navy
    CARD_BORDER = RGBColor(45, 58, 86)    # #2D3A56 Border
    TEXT_WHITE = RGBColor(248, 250, 252)  # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)  # #94A3B8
    TEXT_LIGHT = RGBColor(203, 213, 225)  # #CBD5E1
    ORANGE = RGBColor(255, 107, 0)        # #FF6B00 Accent Orange
    CYAN = RGBColor(6, 182, 212)          # #06B6D4 Accent Cyan
    GREEN = RGBColor(16, 185, 129)        # #10B981 Emerald
    ROSE = RGBColor(244, 63, 94)          # #F43F5E Coral Rose

    def apply_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="HEALTHCARE DATA ENGINEERING & MLOPS • PHASE 1"):
        # Category tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.7), Inches(0.35))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_right = tf_tag.margin_top = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = category_text.upper()
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = ORANGE
        p_tag.font.name = "Segoe UI"

        # Main Slide Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.6))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_right = tf_title.margin_top = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.font.name = "Segoe UI"

        # Bottom subtle separator
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = CARD_BORDER
        line.line.fill.background()

    def add_card(slide, left, top, width, height, title, items, badge_text=None, badge_color=CYAN):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1)

        # Card Title and badge
        tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.5), Inches(0.4))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.font.name = "Segoe UI"

        if badge_text:
            run_badge = p.add_run()
            run_badge.text = f"  [{badge_text}]"
            run_badge.font.size = Pt(11)
            run_badge.font.color.rgb = badge_color
            run_badge.font.bold = True

        # Items / Bullet points
        content_box = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), width - Inches(0.5), height - Inches(0.8))
        tf_content = content_box.text_frame
        tf_content.word_wrap = True
        tf_content.margin_left = tf_content.margin_right = tf_content.margin_top = tf_content.margin_bottom = 0

        for i, item in enumerate(items):
            p_item = tf_content.paragraphs[0] if i == 0 else tf_content.add_paragraph()
            p_item.space_before = Pt(6)
            p_item.font.size = Pt(11)
            p_item.font.color.rgb = TEXT_LIGHT
            p_item.font.name = "Segoe UI"
            
            # Format label if bold header prefix exists
            if "::" in item:
                parts = item.split("::", 1)
                r_bold = p_item.add_run()
                r_bold.text = "• " + parts[0].strip() + ": "
                r_bold.font.bold = True
                r_bold.font.color.rgb = TEXT_WHITE
                r_text = p_item.add_run()
                r_text.text = parts[1].strip()
                r_text.font.color.rgb = TEXT_LIGHT
            else:
                p_item.text = "• " + item

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s1)

    # Accent decorative banner
    banner = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(11.733), Inches(0.08))
    banner.fill.solid()
    banner.fill.fore_color.rgb = ORANGE
    banner.line.fill.background()

    # Project Tag Badge
    badge_tag = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(2.2), Inches(0.45))
    badge_tag.fill.solid()
    badge_tag.fill.fore_color.rgb = ORANGE
    badge_tag.line.fill.background()
    tf_bt = badge_tag.text_frame
    p_bt = tf_bt.paragraphs[0]
    p_bt.text = "PULSE IQ • PROJECT 5"
    p_bt.alignment = PP_ALIGN.CENTER
    p_bt.font.size = Pt(11)
    p_bt.font.bold = True
    p_bt.font.color.rgb = TEXT_WHITE

    # Main Title
    t_box = s1.shapes.add_textbox(Inches(0.8), Inches(2.25), Inches(11.7), Inches(1.8))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = "Hospital Readmission Analytics\n& Clinical Data Pipeline"
    p_t.font.size = Pt(36)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE
    p_t.font.name = "Segoe UI"

    # Subtitle
    sub_box = s1.shapes.add_textbox(Inches(0.8), Inches(4.3), Inches(11.7), Inches(0.8))
    tf_sub = sub_box.text_frame
    tf_sub.word_wrap = True
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = "Phase 1: Enterprise Healthcare ETL Orchestration, HIPAA-Compliant Mart, & Real-Time Analytics"
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = CYAN
    p_sub.font.name = "Segoe UI"

    # Team Members Card
    team_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.3), Inches(11.733), Inches(1.5))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = CARD_BG
    team_card.line.color.rgb = CARD_BORDER
    team_card.line.width = Pt(1)

    tf_tc = team_card.text_frame
    tf_tc.word_wrap = True
    tf_tc.margin_left = Inches(0.4)
    tf_tc.margin_top = Inches(0.25)
    p1 = tf_tc.paragraphs[0]
    p1.text = "PRESENTED BY:"
    p1.font.size = Pt(10)
    p1.font.bold = True
    p1.font.color.rgb = ORANGE

    p2 = tf_tc.add_paragraph()
    p2.text = "Muhammad Ahmad   &   Mohammad Aman"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE

    p3 = tf_tc.add_paragraph()
    p3.text = "Course: Data Engineering and MLOps  |  Assignment Part 1 (Data Pipeline Implementation — 50 Marks)"
    p3.font.size = Pt(11)
    p3.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & CLINICAL SIGNIFICANCE
    # =========================================================================
    s2 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s2)
    add_header(s2, "Problem Statement & Clinical Importance")

    add_card(s2, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "The Healthcare Challenge",
             [
                 "30-Day Readmission Metric:: High unplanned hospital returns within 30 days signal post-discharge breakdown and poor transition care.",
                 "Financial Penalty (HRRP):: Under CMS Medicare policies, hospitals face millions in penalties for excessive 30-day readmissions.",
                 "Chronic Diabetes Complexity:: Diabetic patients suffer acute glycemic swings and multi-organ complications (cardiovascular, renal, neurological).",
                 "Goal of Phase 1:: Construct an automated, verifiable data pipeline that ingests, cleans, normalizes, and exposes clinical intelligence for risk prediction."
             ],
             badge_text="CLINICAL IMPACT", badge_color=ROSE)

    add_card(s2, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Core Engineering Objectives",
             [
                 "100% Reproducibility:: Automated 1-click execution (`run_pipeline.py`) taking raw data to a fully populated relational database.",
                 "Strict Clinical Integrity:: Eliminate data leakage by systematically removing non-viable encounters (deceased and hospice patients).",
                 "HIPAA De-Identification:: Mask all sequential IDs with cryptographically salted SHA-256 surrogate keys.",
                 "Star-Schema Data Mart:: Deliver query-optimized tables for downstream ML and executive reporting.",
                 "Interactive UI Portal:: Provide doctors and administrators with real-time multi-dimensional cohort filtering."
             ],
             badge_text="ENGINEERING PILLARS", badge_color=CYAN)

    # =========================================================================
    # SLIDE 3: DATASET & PRIVACY INGESTION
    # =========================================================================
    s3 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s3)
    add_header(s3, "Dataset Provenance & Privacy-Preserving Ingestion")

    add_card(s3, Inches(0.8), Inches(1.7), Inches(3.6), Inches(5.2),
             "UCI Dataset Provenance",
             [
                 "Source:: UCI Machine Learning Repository (130-US Hospitals, 1999–2008).",
                 "Scale:: 101,766 inpatient encounters with 50 distinct attributes.",
                 "Cohort Criteria:: Diabetic patients, 1–14 day hospital stays, verified laboratory tests & medications.",
                 "Citation:: Strack et al. (2014), BioMed Research International."
             ],
             badge_text="PUBLIC DATA", badge_color=CYAN)

    add_card(s3, Inches(4.7), Inches(1.7), Inches(3.6), Inches(5.2),
             "Cryptographic Integrity",
             [
                 "Automated Ingestion:: Streams dataset archive directly from repository mirrors with retry logic.",
                 "SHA-256 Checksum:: Every extraction verified against cryptographic hash `0689e7ec031237dc...`.",
                 "Extraction Manifest:: Immutable JSON audit trail (`extraction_manifest.json`) logging file size, row count, and schema.",
                 "Read-Only Raw Zone:: Source data preserved unaltered in `data/raw/`."
             ],
             badge_text="TAMPER-PROOF", badge_color=GREEN)

    add_card(s3, Inches(8.6), Inches(1.7), Inches(3.933), Inches(5.2),
             "HIPAA Privacy Safeguards",
             [
                 "Direct Identifier Masking:: Replaced sequential `patient_nbr` and `encounter_id`.",
                 "Salted Hashing Algorithm:: `Surrogate Key = Prefix || SHA-256(Raw_ID || Salt)[0:16]`.",
                 "Generated Keys:: `encounter_sk` (16-char hex) and `patient_sk`.",
                 "Compliance:: Satisfies HIPAA Safe Harbor de-identification and eliminates linkage attack risks."
             ],
             badge_text="SAFE HARBOR", badge_color=ORANGE)

    # =========================================================================
    # SLIDE 4: DATA QUALITY & CLINICAL EXCLUSION LOGIC
    # =========================================================================
    s4 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s4)
    add_header(s4, "Data Quality Engine & Clinical Anomaly Rejection")

    add_card(s4, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "Clinical Rejection Logic (2,426 Excluded)",
             [
                 "Target Leakage Elimination:: Patients who expired during hospitalization or were discharged to hospice care CANNOT biologically be readmitted.",
                 "Discharge Codes Flagged:: ID 11 (Expired), ID 13/14 (Hospice / Terminal), ID 19/20/21 (Expired at home/medical facility).",
                 "Audit Isolation:: 2,426 records extracted into `data/rejected/rejected_records.csv` with exact rejection reasons.",
                 "Clean Cohort:: 99,340 clinically valid encounters preserved for modeling."
             ],
             badge_text="2,426 REJECTED", badge_color=ROSE)

    add_card(s4, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Missing Value Handling & Validation",
             [
                 "Sentinel Value Cleansing:: Converted clinical sentinel codes (e.g., `'?'` in `payer_code`, `weight`, `medical_specialty`) to standardized `NaN`.",
                 "High-Missingness Isolation:: Documented `weight` (>96% missing) and isolated it from biasing predictive features.",
                 "Relational Integrity:: Enforced foreign keys across encounter and patient entities.",
                 "Range Verification:: Validated bounds on `time_in_hospital` (1–14 days) and medication count (1–81)."
             ],
             badge_text="QUALITY AUDITED", badge_color=GREEN)

    # =========================================================================
    # SLIDE 5: CLINICAL FEATURE ENGINEERING & ICD-9 MAPPING
    # =========================================================================
    s5 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s5)
    add_header(s5, "Clinical Feature Engineering & ICD-9 Categorization")

    add_card(s5, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "ICD-9 Clinical Mapping Engine",
             [
                 "The Dimensionality Problem:: Raw dataset contains thousands of unique, sparse ICD-9 diagnosis codes.",
                 "Clinical Grouping:: Mapped primary (`diag_1`), secondary (`diag_2`), and tertiary (`diag_3`) diagnoses into 9 recognized clinical chapters.",
                 "Top Diagnostic Categories::\n  • Circulatory (Codes 390–459, 785) — 30.5%\n  • Diabetes (Code 250.xx) — 13.9%\n  • Respiratory (Codes 460–519, 786) — 13.2%\n  • Digestive, Genitourinary, Injury, Musculoskeletal, Neoplasms, Other.",
                 "Impact:: Dramatically reduces model sparsity and eliminates curse of dimensionality."
             ],
             badge_text="9 CHAPTERS", badge_color=CYAN)

    add_card(s5, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Engineered Clinical Indicators",
             [
                 "Prior Healthcare Utilization:: Aggregated historical emergency, inpatient, and outpatient encounters (`prior_admissions`).",
                 "Medication Regimen Complexity:: Quantified total medications administered (polypharmacy indicator).",
                 "Dosage Adjustment Signal:: Binary flag tracking whether diabetic medications were titrated/modified (`change_in_meds`).",
                 "Categorical Readmission Target:: Formatted target into binary acute readmission (`readmitted_30d`) and standard 3-class target (`<30`, `>30`, `NO`)."
             ],
             badge_text="PREDICTIVE SIGNALS", badge_color=ORANGE)

    # =========================================================================
    # SLIDE 6: DATABASE SCHEMA & STAR-SCHEMA MODELING
    # =========================================================================
    s6 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s6)
    add_header(s6, "Relational Database Architecture & Star Schema")

    add_card(s6, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "5 Populated Relational Tables",
             [
                 "patient_summary (69,987 rows):: Dimension table storing patient demographic profiles, age brackets, race, and cumulative visits.",
                 "admission (99,340 rows):: Inpatient encounter dimension with admission source, type, discharge status, and length of stay.",
                 "diagnosis (99,340 rows):: Primary/secondary/tertiary ICD-9 codes and mapped clinical categories.",
                 "readmission (99,340 rows):: Fact table tracking 30-day binary and multi-class readmission outcomes.",
                 "healthcare_mart (99,340 rows):: Denormalized analytical mart designed for sub-second dashboard and ML querying."
             ],
             badge_text="5 TABLES", badge_color=CYAN)

    add_card(s6, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Dual-Database Implementation",
             [
                 "SQLite Execution (`data/healthcare.db`):: Lightweight, zero-setup, self-contained embedded database used for local pipeline runs and Streamlit dashboard.",
                 "PostgreSQL Enterprise DDL (`sql/schema_postgres.sql`):: Production-ready DDL script with explicit PRIMARY KEY, FOREIGN KEY, and CHECK constraints.",
                 "Sample Populated Tables:: Exported CSVs in `data/sample_tables/` meeting assignment requirements.",
                 "Optimized Indexing:: B-Tree indexes on `encounter_sk`, `patient_sk`, and `readmitted_30d`."
             ],
             badge_text="SQLITE + POSTGRES", badge_color=GREEN)

    # =========================================================================
    # SLIDE 7: PIPELINE ORCHESTRATION & TELEMETRY
    # =========================================================================
    s7 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s7)
    add_header(s7, "Pipeline Orchestration & Execution Telemetry")

    add_card(s7, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "Orchestration Architecture",
             [
                 "Apache Airflow DAG (`dags/hospital_readmission_dag.py`):: Task-based DAG orchestrating Ingestion -> Quality -> Transform -> Load -> Audit.",
                 "Native 1-Click Runner (`run_pipeline.py`):: Standalone sequential orchestrator running without heavyweight Airflow infrastructure.",
                 "Windows Batch Script (`run.bat`):: 1-click execution verifying pip dependencies, running pipeline, and opening UI.",
                 "Deterministic Execution:: Idempotent design ensures identical runs yield identical database states."
             ],
             badge_text="AIRFLOW + NATIVE", badge_color=ORANGE)

    add_card(s7, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Performance & Audit Evidence",
             [
                 "Execution Speed:: Processes all 101,766 records and populates database in ~24–50 seconds.",
                 "Structured Logging:: All pipeline steps stream timestamps, row counts, and memory checkpoints to `pipeline_execution.log`.",
                 "JSON Summary Evidence:: Outputs verified execution metrics directly into `reports/execution_evidence/pipeline_run_summary.json`.",
                 "Status Audit:: Records status `SUCCESS` with exact verified record counts across all 5 tables."
             ],
             badge_text="AUDIT READY", badge_color=GREEN)

    # =========================================================================
    # SLIDE 8: INTERACTIVE STREAMLIT DASHBOARD
    # =========================================================================
    s8 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s8)
    add_header(s8, "Interactive Clinical Analytics Dashboard")

    add_card(s8, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "Streamlit Portal (`app/streamlit_app.py`)",
             [
                 "Live Access:: Runs on `http://localhost:8501` backed by caching (`@st.cache_data`) for instant responses.",
                 "Modern Visual Design:: Dark glassmorphic aesthetic with custom CSS, branded hero KPIs, and responsive metrics.",
                 "Dynamic Cohort Filters:: Slicing by age bracket, clinical diagnosis chapter, and medication adjustment in real time.",
                 "Export Capability:: Instant CSV download of filtered high-risk patient cohorts for clinician follow-up."
             ],
             badge_text="REAL-TIME UI", badge_color=CYAN)

    add_card(s8, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "5 Core Clinical Visual Indicators",
             [
                 "1. Demographics & Age:: Readmission rate grouped across age brackets ([70-80] has peak volume).",
                 "2. Length of Stay vs. Risk:: Correlation between inpatient days (1–14) and 30-day readmission risk.",
                 "3. Medication Dosage Changes:: Readmission outcomes for patients with active dosage titration.",
                 "4. ICD-9 Chapter Distribution:: High-risk prevalence in Circulatory and Diabetes cohorts.",
                 "5. Prior Utilization History:: Inpatient vs. Emergency visit impact on recidivism."
             ],
             badge_text="5 KEY INDICATORS", badge_color=ORANGE)

    # =========================================================================
    # SLIDE 9: QUALITY ASSURANCE & VERIFICATION
    # =========================================================================
    s9 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s9)
    add_header(s9, "Automated Testing & Project Verification")

    add_card(s9, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "Automated Pytest Suite (7/7 Passed)",
             [
                 "Test 1 - Ingestion Verification:: Confirms raw dataset and ID mapping presence and row counts.",
                 "Test 2 - Checksum Integrity:: Asserts SHA-256 hash against ground truth.",
                 "Test 3 - Sentinel Cleaning:: Validates zero `'?'` characters remain in staging data.",
                 "Test 4 - Deceased Exclusion:: Asserts zero discharge disposition codes 11, 13, 14, 19, 20 exist in curated encounters.",
                 "Test 5 - ICD-9 Mapping Accuracy:: Confirms all diagnostic codes map to valid clinical chapters.",
                 "Test 6 - Surrogate Key Format:: Verifies 16-character hex format and zero nulls.",
                 "Test 7 - Database Population:: Confirms all 5 relational tables match expected row counts."
             ],
             badge_text="100% PASS RATE", badge_color=GREEN)

    add_card(s9, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Submission Package Deliverables",
             [
                 "ETL Pipeline Scripts:: `src/ingestion/`, `src/pipeline/`, `src/database/`.",
                 "Airflow DAG & Native Runner:: `dags/` and `run_pipeline.py`.",
                 "SQL Schemas & Sample Tables:: `sql/` and `data/sample_tables/`.",
                 "Formal Project Report:: 8–10 page equivalent in `reports/PROJECT_REPORT.md`.",
                 "Architecture & Data Dictionary:: `docs/ARCHITECTURE.md` and `docs/DATA_DICTIONARY.md`."
             ],
             badge_text="ALL 10 ITEMS", badge_color=CYAN)

    # =========================================================================
    # SLIDE 10: CONCLUSION & PHASE 2 ROADMAP
    # =========================================================================
    s10 = prs.slides.add_slide(blank_slide_layout)
    apply_background(s10)
    add_header(s10, "Summary & Phase 2 MLOps Roadmap")

    add_card(s10, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.2),
             "Phase 1 Key Accomplishments",
             [
                 "Robust Data Engineering:: Successfully processed 101,766 encounters into 99,340 curated records.",
                 "Audited Data Quality:: Handled missing data and isolated 2,426 invalid records without data loss.",
                 "Enterprise Star Schema:: Fully populated relational database in SQLite with PostgreSQL DDL.",
                 "Clinician-Centric Dashboard:: Interactive Streamlit UI providing real-time risk cohort intelligence."
             ],
             badge_text="PHASE 1 COMPLETE", badge_color=GREEN)

    add_card(s10, Inches(6.8), Inches(1.7), Inches(5.733), Inches(5.2),
             "Phase 2 Machine Learning Roadmap",
             [
                 "Model Development:: Train XGBoost, LightGBM, and Cost-Sensitive Logistic Regression for 30-day readmission prediction.",
                 "Addressing Class Imbalance:: Apply SMOTE and focal loss to handle skewed readmission distributions (~11% acute readmission).",
                 "MLflow Experiment Tracking:: Log hyperparameter tuning, ROC-AUC, and F1-score across model iterations.",
                 "Model Serving & Deployment:: Containerize with Docker and expose a FastAPI REST endpoint for real-time patient risk scoring."
             ],
             badge_text="PHASE 2 READY", badge_color=ORANGE)

    # Save Presentation
    output_path = os.path.abspath(output_filename)
    prs.save(output_path)
    print(f"[SUCCESS] PowerPoint presentation saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    create_deck()
