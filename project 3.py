import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# File Path
file_path = r"C:\Users\raiya\Documents\election_data.csv"
file_path = "election_data.csv"  # Replace with actual file path

# Check if file exists
if not os.path.exists(file_path):
    print(f"Error: The file '{file_path}' was not found. Please check the file path.")
    exit()

# Load Election Data
df = pd.read_csv(file_path)

# Standardize Column Names (Remove Extra Spaces)
df.columns = df.columns.str.strip()

# Display first few rows
print("Election Data Overview:")
print(df.head())

# Ensure required columns exist
required_columns = ["Voter Turnout", "Candidate", "Votes", "Region"]
for col in required_columns:
    if col not in df.columns:
        print(f"Error: Missing column '{col}' in dataset.")
        exit()

# Convert Votes to Numeric
df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce")

# Handle missing values
df = df.dropna()  # Remove rows with missing values

# Basic Statistics
print("\nData Summary:")
print(df.describe())

# Voter Turnout Analysis
plt.figure(figsize=(10, 5))
sns.histplot(df["Voter Turnout"], bins=20, kde=True, color="blue")
plt.title("Voter Turnout Distribution")
plt.xlabel("Turnout Percentage")
plt.ylabel("Frequency")
plt.grid()
plt.show()

# Candidate Performance
plt.figure(figsize=(12, 6))
sns.barplot(x="Candidate", y="Votes", hue="Candidate", data=df, palette="coolwarm", errorbar=None, legend=False)
plt.xticks(rotation=45)
plt.title("Candidate Performance")
plt.xlabel("Candidate")
plt.ylabel("Votes")
plt.grid(axis="y")
plt.show()

# Regional Voting Trends
plt.figure(figsize=(12, 6))
sns.boxplot(x="Region", y="Votes", hue="Region", data=df, palette="Set2", legend=False)
plt.xticks(rotation=45)
plt.title("Regional Voting Patterns")
plt.xlabel("Region")
plt.ylabel("Votes")
plt.grid(axis="y")
plt.show()

