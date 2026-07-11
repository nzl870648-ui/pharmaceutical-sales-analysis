import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/salesdaily.csv")

# Display first 5 rows
print("===== FIRST 5 ROWS =====")
print(df.head())

# Dataset dimensions
print("\n===== SHAPE =====")
print(df.shape)

# Column names
print("\n===== COLUMNS =====")
print(df.columns)

# Data information
print("\n===== INFO =====")
print(df.info())

# Statistical summary
print("\n===== DESCRIBE =====")
print(df.describe())

# Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# duplicate rows
print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

# convert date column to datetime type
df['datum'] = pd.to_datetime(df['datum'])

print("\n===== DATA TYPES AFTER CONVERSION =====")
print(df.dtypes)

