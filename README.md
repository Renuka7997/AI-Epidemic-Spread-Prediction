## AI-Based Epidemic Spread Prediction



**Overview**



This project presents an AI-powered system for predicting the spread of infectious diseases using historical epidemiological data. The system analyzes time-series outbreak data and applies machine learning techniques to forecast future case growth. The objective is to demonstrate how data-driven tools can assist public health authorities in monitoring disease spread and preparing for potential outbreaks.



This project was developed as part of Codecure – AI Hackathon (SPIRIT 2026) organized by IIT (BHU) Varanasi.



**Problem Statement**



Predicting the spread of infectious diseases is critical for effective public health planning. By analyzing historical outbreak data and applying machine learning techniques, it is possible to forecast case growth and identify potential outbreak trends.



This project focuses on building a predictive model that estimates future infection cases using epidemiological time-series data.



Dataset



The project uses the Johns Hopkins COVID-19 Time Series Dataset, which provides global daily records of confirmed COVID-19 cases.



Dataset includes:



* Daily confirmed cases across countries and regions

* Time-series outbreak records

* Geographic information for regional analysis



Dataset Source:

Johns Hopkins Center for Systems Science and Engineering (CSSE)



**Technologies Used**



* Python

* Pandas

* NumPy

* Scikit-learn

* Matplotlib

* Streamlit



**Features**



* Analysis of historical epidemic outbreak data

* Machine learning model for predicting future case growth

* Time-series data processing

* Visualization of epidemic trends

* Interactive dashboard for exploring predictions across countries



**Machine Learning Model**



The system uses Polynomial Regression to model epidemic growth patterns and forecast future cases.



Steps involved:



1. Data preprocessing and cleaning

2. Time-series feature generation

3. Model training using historical outbreak data

4. Prediction of future case trends

5. Visualization of predicted epidemic growth



Interactive Dashboard



An interactive dashboard was built using Streamlit to allow users to:



* Select a country

* Visualize historical outbreak data

* View predicted case growth trends



The dashboard provides an intuitive interface for exploring epidemic predictions.





**How to Run the Project**



1. Clone the repository

git clone <repository-link>

2. Install required libraries

pip install -r requirements.txt

3. Run the Streamlit dashboard

streamlit run dashboard.py



The dashboard will open in your browser.



**Project Structure**



AI-Epidemic-Spread-Prediction

│

├── app.py

├── dashboard.py

├── time_series_covid19_confirmed_global.csv

├── epidemic_prediction.png

├── requirements.txt

└── README.md





**Future Improvements**

* Integrate mobility and demographic datasets

* Improve prediction accuracy using advanced models (LSTM, ARIMA)

* Add global outbreak risk heatmaps

* Include vaccination and healthcare indicators



**Conclusion**

This project demonstrates how machine learning and epidemiological data can be combined to develop predictive tools for monitoring disease outbreaks. Such AI-driven systems can help policymakers and healthcare organizations make data-informed decisions for better public health preparedness.



