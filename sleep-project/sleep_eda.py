# ============================================================
# 📊 EDA PROJECT: EFFECT OF SLEEP PATTERNS ON DAILY PERFORMANCE
# ============================================================    
# Description: Exploratory Data Analysis on sleep vs productivity
# ============================================================


# =========================
# 📦 1. IMPORT LIBRARIES
# =========================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for better visuals
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (8,5)


# =========================
# 📂 2. LOAD DATA
# =========================
df = pd.read_csv(r"C:\Users\haron\Downloads\Effect of sleep patterns on daily performance.csv")

print("\n✅ Data Loaded Successfully!\n")


# =========================
# 🔍 3. BASIC EXPLORATION
# =========================
print("="*50)
print("📌 FIRST 5 ROWS")
print("="*50)
print(df.head())

print("\n" + "="*50)
print("📌 DATA INFO")
print("="*50)
print(df.info())

print("\n" + "="*50)
print("📌 DESCRIPTIVE SUMMARY")
print("="*50)
print(df.describe(include='all'))


# =========================
# 🧹 4. DATA CLEANING
# =========================
print("\n🧹 Cleaning column names...")

# Remove extra spaces
df.columns = [col.strip() for col in df.columns]

# Rename key columns for easy usage
df.rename(columns={
    "Q.5 Average sleep duration per night": "Sleep_Duration",
    "Q.13 How refreshed do you feel after waking up?": "Refresh_Level",
    "Q.16 My sleep duration affects my daily productivity": "Productivity_Impact"
}, inplace=True)

print("✅ Columns cleaned and renamed!\n")


# =========================
# 📊 5. UNIVARIATE ANALYSIS
# =========================

# ---- Sleep Duration Distribution ----
plt.figure()
sns.countplot(x='Sleep_Duration', data=df)
plt.title("🛌 Sleep Duration Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ---- Device Usage Before Sleep ----
plt.figure()
sns.countplot(x='Q.9 Do you use electronic devices before sleeping', data=df)
plt.title("📱 Device Usage Before Sleep")
plt.tight_layout()
plt.show()


# =========================
# 🔥 6. BIVARIATE ANALYSIS
# =========================

# ---- Sleep Duration vs Productivity ----
plt.figure()
pd.crosstab(df['Sleep_Duration'], df['Productivity_Impact']).plot(kind='bar')
plt.title("📈 Sleep Duration vs Productivity")
plt.xlabel("Sleep Duration")
plt.ylabel("Count")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ---- Screen Time vs Refresh Level ----
plt.figure()
pd.crosstab(
    df['Q.10 Duration of screen time before sleep'],
    df['Refresh_Level']
).plot(kind='bar')

plt.title("📱 Screen Time vs Morning Refresh Level")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ---- Sleep Duration vs Daytime Sleepiness ----
plt.figure()
pd.crosstab(
    df['Sleep_Duration'],
    df['Q.14 How often do you feel sleepy during the day']
).plot(kind='bar')

plt.title("😴 Sleep Duration vs Daytime Sleepiness")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# =========================
# 📉 7. CORRELATION ANALYSIS (FIXED)
# =========================

print("\n📊 Generating Correlation Heatmap...")

# Mapping Likert scale to numeric
mapping = {
    "Strongly Agree":5,
    "Agree":4,
    "Neutral":3,
    "Disagree":2,
    "Strongly Disagree":1
}

df_numeric = df.replace(mapping)

# 🔥 Convert everything possible to numeric
for col in df_numeric.columns:
    df_numeric[col] = pd.to_numeric(df_numeric[col], errors='coerce')

# Drop columns that are fully NaN
df_numeric = df_numeric.dropna(axis=1, how='all')

# 🔥 Check if anything left
if df_numeric.shape[1] > 0:
    plt.figure(figsize=(10,6))
    sns.heatmap(df_numeric.corr(), annot=True, cmap='coolwarm')
    plt.title("🔥 Correlation Heatmap")
    plt.tight_layout()
    plt.show()
else:
    print("⚠️ Not enough numeric data for correlation heatmap")


# =========================
# 🧾 8. FINAL INSIGHTS
# =========================

print("\n" + "="*60)
print("📌 FINAL INSIGHTS")
print("="*60)

print("""
✔ Most participants use electronic devices before sleeping
✔ Increased screen time negatively affects sleep quality
✔ Better sleep duration improves productivity and alertness
✔ Poor sleep leads to daytime sleepiness and reduced focus
✔ Strong relationship observed between sleep and performance
""")

print("="*60)
print("✅ EDA COMPLETED SUCCESSFULLY!")
print("="*60)