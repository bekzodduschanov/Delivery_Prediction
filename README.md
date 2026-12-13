# 🚚 Delivery Time Prediction

**Machine Learning-Based Delivery Time Prediction Platform**

A Streamlit-based frontend application designed to predict delivery duration using historical delivery data and contextual delivery parameters.

The platform provides an interactive interface for submitting delivery orders, exploring datasets, visualizing delivery analytics, and displaying Machine Learning predictions.

## 🎯 Project Overview

The main objective of this project is to estimate delivery time based on different operational factors.

**Main features:**
- Delivery order submission
- Input validation
- Delivery time prediction interface
- Dataset exploration
- Dataset statistics and quality analysis
- Interactive delivery analytics
- Data visualization
- Backend API integration support

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend framework |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Plotly | Data visualization |
| Requests | Backend API communication |
| CSS | Custom UI styling |

## 📁 Project Structure

```text
Delivery_Prediction/
│
├── app.py
├── requirements.txt
├── README.md
│
├── components/
│   ├── __init__.py
│   ├── header.py
│   ├── order_form.py
│   ├── prediction.py
│   ├── metrics.py
│   ├── charts.py
│   ├── dataset.py
│   ├── dashboard.py
│   ├── data_service.py
│   ├── api_service.py
│   ├── process.py
│   └── footer.py
│
├── data/
│   └── processed/
│       └── delivery_clean.csv
│
└── styles/
    └── style.css
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Delivery_Prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## 📊 Dataset Information

The application uses a processed delivery dataset.

Dataset explorer provides:
- Total number of records
- Total number of columns
- Missing values
- Duplicate records
- Memory usage
- Column information
- Data types
- Sample values
- Dataset records

The dataset is currently loaded locally from:

`data/processed/delivery_clean.csv`

## 📈 Delivery Analytics

The analytics module visualizes the relationship between delivery duration and operational factors.

Available visualizations:

- Delivery Time Distribution
- Traffic Impact
- Weather Impact
- Vehicle Performance

## 🔌 Backend API Integration

The frontend includes an API service designed to communicate with the Machine Learning backend.

**API endpoint:**

```text
POST /predict
```

**Expected request format:**

```json
{
    "distance": 5.0,
    "weather": "Sunny",
    "traffic": "Low",
    "vehicle": "Motorcycle",
    "area": "Urban"
}
```

**Expected response format:**

```json
{
    "eta_minutes": 125.5,
    "model_name": "Random Forest"
}
```

These formats represent the proposed integration contract and should be confirmed with the backend developer.

### Configure API URL

Set the backend URL using an environment variable.

Windows PowerShell:

```powershell
$env:DELIVERY_API_URL="http://localhost:8000"
```

The frontend will send prediction requests to:

```text
http://localhost:8000/predict
```

The backend framework and final endpoint configuration are to be determined.

## 👥 Project Development

This project is developed as a collaborative Machine Learning project.

**Part 5 — Frontend Development**

Responsibilities:
- User interface development
- Dataset visualization
- Delivery analytics
- API integration interface
- Frontend validation and testing

## 📌 Project Status

Frontend development: Core features implemented.

Backend integration: Pending.

Machine Learning model integration: Pending.

---

**Delivery Time Prediction — Machine Learning Project**