# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create outputs folder
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("data.csv")

# -------------------------------
# 📊 Basic Info
# -------------------------------
print("First 5 rows:\n", df.head())
print("\nStatistical Summary:\n", df.describe())

# -------------------------------
# 📈 Correlation Matrix
# -------------------------------
corr = df.corr()
print("\nCorrelation Matrix:\n", corr)

# -------------------------------
# 🔥 Heatmap
# -------------------------------
plt.figure()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.savefig("outputs/heatmap.png")
plt.close()

# -------------------------------
# 📊 Pairplot (FIXED)
# -------------------------------
pair = sns.pairplot(df)
pair.fig.suptitle("Pairplot", y=1.02)
pair.savefig("outputs/pairplot.png")

# -------------------------------
# 📉 Histograms (FIXED)
# -------------------------------
plt.figure()
df.hist()
plt.tight_layout()
plt.savefig("outputs/histograms.png")
plt.close()

print("\n✅ All graphs saved in 'outputs' folder!")
