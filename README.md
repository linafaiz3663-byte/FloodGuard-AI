# 🌧️ FloodGuard AI
### Rainfall Pattern Analysis Using Machine Learning – KPK, Pakistan

## 📌 Project Overview
FloodGuard AI is a beginner-level machine learning project that analyzes historical NASA rainfall data for Khyber Pakhtunkhwa (KPK), Pakistan.

It uses unsupervised machine learning to group geographical locations according to their rainfall patterns and displays the results through an interactive Streamlit dashboard.

## 🎯 Objectives
- Analyze historical rainfall data.
- Identify locations with different rainfall patterns.
- Apply machine learning using K-Means clustering.
- Visualize rainfall patterns on an interactive map.
- Classify user-provided rainfall measurements into learned clusters.

## 🛰️ Dataset
- **Source:** NASA GPM IMERG
- **Region:** KPK, Pakistan
- **Period:** August 2022
- **Records:** 97,185
- **Measurements:** Daily precipitation (mm/day)

## 🤖 Machine Learning
The project uses **K-Means Clustering**, an unsupervised machine learning algorithm.

### Features
- Mean rainfall
- Maximum daily rainfall
- Total rainfall

### Preprocessing
- Data aggregation by geographical location.
- Feature scaling using StandardScaler.

### Clusters
- Cluster 1: Lower rainfall pattern
- Cluster 0: Moderate rainfall pattern
- Cluster 2: Higher rainfall pattern

## 📊 Dashboard Features
- Rainfall statistics
- Cluster distribution chart
- Interactive geographical map
- Highest rainfall locations
- User-input rainfall classification

## 🛠️ Technologies Used
- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit
- Plotly
- NASA GPM IMERG data

## ▶️ How to Run

Install the required libraries:

```bash
python -m pip install pandas scikit-learn joblib streamlit plotly
```

Run the application:

```bash
python -m streamlit run app.py
```

## ⚠️ Project Limitations
This project analyzes historical rainfall patterns. It does not currently predict actual floods or provide real-time flood warnings.

The clusters have not been validated against observed flood events. The analysis is limited to the available August 2022 dataset.

## 👩‍💻 Project Author
**Gulalai Faiz**

Artificial Intelligence Student  
International Islamic University Islamabad