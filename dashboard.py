import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression

st.title("AI Epidemic Spread Prediction")

data = pd.read_csv("time_series_covid19_confirmed_global.csv")

countries = data["Country/Region"].unique()
country = st.selectbox("Select Country", countries)

country_data = data[data["Country/Region"] == country]

cases = country_data.iloc[:,4:].sum()
cases_df = cases.reset_index()
cases_df.columns = ["date","cases"]

cases_df["date"] = pd.to_datetime(cases_df["date"],format="%m/%d/%y")
cases_df["day"] = np.arange(len(cases_df))

X = cases_df[["day"]]
y = cases_df["cases"]

model = make_pipeline(PolynomialFeatures(3), LinearRegression())
model.fit(X,y)

future_days = np.arange(len(cases_df),len(cases_df)+14).reshape(-1,1)
predictions = model.predict(future_days)

future_dates = pd.date_range(
    start=cases_df["date"].iloc[-1] + pd.Timedelta(days=1),
    periods=14
)

fig, ax = plt.subplots(figsize=(14,10))

ax.plot(cases_df["date"],cases_df["cases"],label="Actual Cases")
ax.plot(future_dates,predictions,label="Predicted Cases",color="red")

ax.set_title("COVID Case Prediction")
ax.set_xlabel("Date")
ax.set_ylabel("Cases")

ax.legend()

st.pyplot(fig)