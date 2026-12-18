# 🏥 Insurance Premium Category Predictor & Patient Management API

A full-stack Machine Learning and REST API project that combines **Pydantic** for strict data validation, **FastAPI** for high-performance backend APIs, and **Streamlit** for an interactive web frontend. The project provides two main services:

1. **Patient Management System** – A CRUD API to manage patient records with automatic BMI and health verdict computation.
2. **Insurance Premium Predictor** – A Machine Learning model (Random Forest) served via FastAPI that predicts the insurance premium category (Low / Medium / High) based on user details.

---

## 📂 Project Structure

```text
├── app.py                        # FastAPI app: ML insurance premium predictor
├── main.py                       # FastAPI app: Patient Management CRUD API
├── frontend.py                   # Streamlit frontend for the predictor
├── pydantic-test.py              # Standalone Pydantic validation demo
├── fastapi_ml_model.ipynb        # Notebook: ML training, preprocessing, and model export
├── model.pkl                     # Trained scikit-learn pipeline (RandomForest)
├── patients.json                 # JSON database for patient records
├── requirements.txt              # Python dependencies
└── README.md