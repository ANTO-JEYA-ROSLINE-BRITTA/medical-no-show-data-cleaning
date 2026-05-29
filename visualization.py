import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv(
    "output/cleaned_medical_dataset.csv"
)

# AGE DISTRIBUTION GRAPH

plt.figure(figsize=(10,5))

sns.histplot(df['age'], bins=30)

plt.title("Age Distribution")

plt.xlabel("Age")

plt.ylabel("Count")

plt.savefig(
    "screenshots/age_distribution.png"
)

plt.close()

# NO SHOW ANALYSIS

plt.figure(figsize=(6,5))

sns.countplot(x='no-show', data=df)

plt.title("No Show Analysis")

plt.savefig(
    "screenshots/no_show_analysis.png"
)

plt.close()

print("Graphs Created Successfully!")