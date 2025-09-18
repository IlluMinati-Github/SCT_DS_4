import pandas as pd

# Load dataset (CSV file from Kaggle)
df = pd.read_csv(r"US_Accidents_March23.csv")

print(df.shape)   # rows, cols
print(df.info())  # column info
print(df.head())  # preview

print(df.isnull().sum().head(20))
df["Start_Time"] = pd.to_datetime(df["Start_Time"])
df["Hour"] = df["Start_Time"].dt.hour
df["DayOfWeek"] = df["Start_Time"].dt.day_name()

import seaborn as sns
import matplotlib.pyplot as plt

sns.countplot(x="Hour", data=df, order=range(0,24))
plt.title("Accidents by Hour of Day")
plt.show()

sns.countplot(x="DayOfWeek", data=df,
              order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
plt.title("Accidents by Day of Week")
plt.show()

top_weather = df["Weather_Condition"].value_counts().head(10)
sns.barplot(x=top_weather.index, y=top_weather.values)
plt.xticks(rotation=45)
plt.title("Top 10 Weather Conditions During Accidents")
plt.show()


import folium

# Pick a sample (first 5000 accidents to avoid slowdown)
sample = df.sample(5000)

m = folium.Map(location=[sample["Start_Lat"].mean(), sample["Start_Lng"].mean()], zoom_start=5)

for i, row in sample.iterrows():
    folium.CircleMarker(location=[row["Start_Lat"], row["Start_Lng"]],
                        radius=2, color="red", fill=True).add_to(m)

m.save("accidents_map.html")
