# Diabetes Prediction using Decision Tree Classifier

## Project Overview
This project is aimed at predicting whether a patient has diabetes or not based on health metrics using a **Decision Tree Classifier**. It leverages the Pima Indians Diabetes Dataset, which contains medical data collected from female patients at least 21 years old. The goal is to help medical practitioners or users quickly predict the likelihood of diabetes and take preventive measures.

---

## Dataset
The dataset used is **Pima Indians Diabetes Dataset** with the following features:

| Feature                       | Description                                         |
|--------------------------------|---------------------------------------------------|
| Pregnancies                   | Number of times pregnant                           |
| Glucose                       | Plasma glucose concentration                        |
| BloodPressure                 | Diastolic blood pressure (mm Hg)                   |
| SkinThickness                 | Triceps skin fold thickness (mm)                   |
| Insulin                       | 2-Hour serum insulin (mu U/ml)                     |
| BMI                           | Body mass index (weight in kg/(height in m)^2)    |
| DiabetesPedigreeFunction      | Diabetes pedigree function (genetic risk)         |
| Age                           | Age of the patient                                 |
| Outcome                       | Class label (0 = No Diabetes, 1 = Diabetes)       |

---

## Features of the Project
- **Data Preprocessing & EDA**: Analyzing distributions, correlations, and visualizing important features.
- **Model Training**: Decision Tree Classifier is trained on the dataset.
- **Model Saving**: The trained model is saved as a `.pkl` file for deployment.
- **Prediction**: Predicts diabetes outcome for new patients based on input features.
- **Streamlit Deployment**: A web app interface to enter patient details and get predictions.

---

## Technologies Used
- Python
- Pandas & NumPy (Data manipulation)
- Matplotlib & Seaborn (Data visualization)
- Scikit-learn (Decision Tree Classifier)
- Streamlit (Web app deployment)
- Joblib / Pickle (Model saving & loading)

---

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/vihashini-18/aug25.git
