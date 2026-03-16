import pandas
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
data=pandas.read_csv(r"C:\Users\RENUKA\OneDrive\Desktop\AI Epidemic\time_series_covid19_confirmed_global.csv")
# print(data.head())

india_data = data[data["Country/Region"] == "India"]
# print(india_data)

cases = india_data.iloc[:, 4:].sum()
cases_df = cases.reset_index()
cases_df.columns = ["date", "cases"]

cases_df["date"] = pandas.to_datetime(cases_df["date"],format="%m/%d/%y")
cases_df["day"] = np.arange(len(cases_df))
# print(cases_df.head())

# Visualizing
plt.figure(figsize=(10,5))
plt.plot(cases_df["date"], cases_df["cases"])
plt.title("COVID-19 Case Growth in India")
plt.xlabel("Date")
plt.ylabel("Total Cases")
# plt.show()

# Model training
from sklearn.linear_model import LinearRegression

X = cases_df[["day"]]
y = cases_df["cases"]
model = make_pipeline(PolynomialFeatures(3), LinearRegression())
model.fit(X, y)
future_days = np.arange(len(cases_df), len(cases_df)+14).reshape(-1,1)
predictions = model.predict(future_days)
future_dates = pandas.date_range(
    start=cases_df["date"].iloc[-1] + pandas.Timedelta(days=1),
    periods=14
)
plt.plot(cases_df["date"], cases_df["cases"], label="Actual Cases")
plt.plot(future_dates, predictions, label="Predicted Cases", color="red")
plt.legend()
plt.title("COVID Case Prediction")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.show()
# print(predictions)