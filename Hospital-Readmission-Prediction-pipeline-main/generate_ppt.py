import collections
import collections.abc
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt

def create_presentation():
    prs = Presentation()

    # Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Hospital Readmission Analytics and Prediction"
    subtitle.text = "Data Engineering & MLOps Pipeline (Phase 1 & 2)\nEnd-to-End Project Fulfillment"

    # Slide 2: Project Overview & Objectives (Phase 1 & 2)
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Project Objectives & Requirements Met"
    tf = body_shape.text_frame
    tf.text = "Phase 1: Data Engineering (Completed)"
    p = tf.add_paragraph()
    p.text = "Ingested & cleaned UCI Diabetes 130-US Hospitals Dataset"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Created Snowflake/Star schema Data Mart using Python ETL"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Interactive Streamlit Dashboards (Demographics, Clinical, Readmission)"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Phase 2: MLOps Extension (Completed)"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Trained Logistic Regression, Random Forest, & XGBoost models"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Tracked metrics (ROC-AUC, Precision, Recall) using MLflow"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Data drift monitoring via Evidently AI"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Real-time model serving via FastAPI"
    p.level = 1

    # Slide 3: Architecture Diagram (Flowchart Text)
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "End-to-End System Architecture Flow"
    tf = body_shape.text_frame
    tf.text = "[Data Source] -> Raw UCI Diabetes CSV"
    
    p = tf.add_paragraph()
    p.text = "↓ (ETL Python Scripts / pipeline)"
    
    p = tf.add_paragraph()
    p.text = "[Storage] -> SQLite Database (healthcare_mart)"
    
    p = tf.add_paragraph()
    p.text = "↓ (Model Training / mlops.train)"
    
    p = tf.add_paragraph()
    p.text = "[MLOps] -> MLflow Registry + Evidently Drift Monitor"
    
    p = tf.add_paragraph()
    p.text = "↓ (Model Serving)"
    
    p = tf.add_paragraph()
    p.text = "[API] -> FastAPI Real-time Inference Endpoint"
    
    p = tf.add_paragraph()
    p.text = "↓ (UI / Dashboard)"
    
    p = tf.add_paragraph()
    p.text = "[Frontend] -> Streamlit App (Analytics + Prediction Engine)"

    # Slide 4: Streamlit Overview Dashboard Screenshot
    blank_slide_layout = prs.slide_layouts[5] # Title only
    slide = prs.slides.add_slide(blank_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    title_shape.text = "Actual Project Website: Overview Dashboard"
    
    try:
        img_path = r"C:\Users\wanim\.gemini\antigravity-ide\brain\5c2a4289-0bf1-410d-8346-71315015c655\overview_1791143890204.png"
        slide.shapes.add_picture(img_path, Inches(1), Inches(1.5), height=Inches(5))
    except Exception as e:
        print(f"Overview image not found: {e}")

    # Slide 5: MLOps Predictor Dashboard Screenshot
    slide = prs.slides.add_slide(blank_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    title_shape.text = "Actual Project Website: MLOps Prediction Engine"
    
    try:
        img_path = r"C:\Users\wanim\.gemini\antigravity-ide\brain\5c2a4289-0bf1-410d-8346-71315015c655\mlops_1791144115425.png"
        slide.shapes.add_picture(img_path, Inches(1), Inches(1.5), height=Inches(5))
    except Exception as e:
        print(f"MLOps image not found: {e}")

    # Slide 6: Automated Testing & Validation
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Robust Testing & Validation Strategy"
    tf = body_shape.text_frame
    tf.text = "End-to-End Test Suite (Pytest)"
    p = tf.add_paragraph()
    p.text = "Phase 1: Validated dimensional schema logic, surrogate key generation, and missing data imputation."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Phase 2: Evaluated model metrics generation, API schema logic, and robust exception handling."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Continuous Drift Check"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Checks distribution drift between training reference data and live inference."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Successfully Passed 24/24 Automated Test Cases"
    p.level = 0

    # Slide 7: Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = "Project Final Delivery Summary"
    tf = body_shape.text_frame
    tf.text = "100% Alignment with Project Assignment Specs"
    p = tf.add_paragraph()
    p.text = "All required stages across Data Engineering & Machine Learning Operations successfully integrated."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Privacy-compliant with de-identified records."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Project runs entirely locally with lightweight, reproducible scripts."
    p.level = 1

    prs.save("Final_Project_Presentation.pptx")
    print("Successfully generated Final_Project_Presentation.pptx")

if __name__ == '__main__':
    create_presentation()
