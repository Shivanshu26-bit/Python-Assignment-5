#Name - SHIVANSHU SHUKLA
#Rollno. - 2501060131
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)
#Assignment - 5 (Capstone Project)

import pandas as pd
import matplotlib.pyplot as plt
import os

print("CAMPUS ENERGY DASHBOARD PROJECT")

# -----------------------------
# CLASS DEFINITIONS (OOP PART)
# -----------------------------

class MeterReading:
    def __init__(self, date, kwh):
        self.date = date
        self.kwh = kwh

class Building:
    def __init__(self, name):
        self.name = name
        self.readings = []

    def add_reading(self, reading):
        self.readings.append(reading)

    def total_usage(self):
        t = 0
        for r in self.readings:
            t += r.kwh
        return t

class CampusManager:
    def __init__(self):
        self.buildings = []

    def add_building(self, b):
        self.buildings.append(b)

# -----------------------------
# DATA INGESTION (PANDAS PART)
# -----------------------------

path = "data"  # folder where CSVs are stored
files = os.listdir(path)
df = pd.DataFrame()

for file in files:
    if file.endswith(".csv"):
        temp = pd.read_csv(path + "/" + file)
        temp["Building"] = file.split(".")[0]   # building name from filename
        df = pd.concat([df, temp])

df["Date"] = pd.to_datetime(df["Date"])   # converting to date format

print("\nDATA LOADED SUCCESSFULLY")
print(df.head())

df.to_csv("cleaned_energy_data.csv", index=False)  # export cleaned data

# -----------------------------
# OOP POPULATION USING DATA
# -----------------------------

campus = CampusManager()

for bname in df["Building"].unique():
    b = Building(bname)
    sub = df[df["Building"] == bname]
    for i in range(len(sub)):
        read = MeterReading(sub["Date"].iloc[i], sub["KWH"].iloc[i])
        b.add_reading(read)
    campus.add_building(b)

# -----------------------------
# CALCULATIONS
# -----------------------------

daily = df.groupby("Date")["KWH"].sum()
weekly = df.resample("W", on="Date")["KWH"].sum()

summary = df.groupby("Building")["KWH"].sum()
summary.to_csv("building_summary.csv")

total_energy = summary.sum()
max_building = summary.idxmax()
peak_day = daily.idxmax()

# -----------------------------
# DASHBOARD VISUALIZATION
# -----------------------------

plt.figure(figsize=(12, 6))

plt.subplot(2, 1, 1)
plt.plot(daily)
plt.title("Daily Campus Electricity Usage")
plt.xlabel("Date")
plt.ylabel("KWH")

plt.subplot(2, 1, 2)
plt.bar(summary.index, summary.values)
plt.title("Building-wise Total Usage")
plt.xlabel("Buildings")
plt.ylabel("KWH")

plt.tight_layout()
plt.savefig("dashboard.png")
print("\nDashboard saved as dashboard.png")

# -----------------------------
# SUMMARY REPORT EXPORT
# -----------------------------

with open("summary.txt", "w") as f:
    f.write("CAMPUS ENERGY SUMMARY REPORT\n")
    f.write("---------------------------\n")
    f.write("Total Campus Consumption: " + str(total_energy) + " KWH\n")
    f.write("Highest Consuming Building: " + str(max_building) + "\n")
    f.write("Peak Load Day: " + str(peak_day.date()) + "\n")

print("\nSummary exported as summary.txt")
print("Project Completed Successfully!")
