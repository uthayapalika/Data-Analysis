import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the CSV file
df = pd.read_csv('week-4/world_happiness_dataset.csv')

# Check exact column names in terminal if you get a KeyError
print(df.columns)

# --- CHART 1: BAR CHART ---
df_sorted = df.sort_values(by='Happiness_Score', ascending=False)

plt.figure(figsize=(10, 15))
plt.barh(df_sorted['Country'], df_sorted['Happiness_Score'], color='skyblue')
plt.gca().invert_yaxis()
plt.title('Happiness Score by Country (All Data)')
plt.xlabel('Happiness Score')
plt.ylabel('Country')
plt.tight_layout()
plt.show()  # Close this first window to make the second window pop up


# --- CHART 2: SCATTER PLOT ---
plt.figure(figsize=(10, 6))
scatter = plt.scatter(
    df['GDP_per_Capita'],              # Added quotes
    df['Happiness_Score'],             # Added quotes
    c=df['Healthy_Life_Expectancy'],   # Added quotes & fixed typo (check print(df.columns) if this errors)
    cmap='viridis',
    alpha=0.8,
    edgecolors='black'
)

cbar = plt.colorbar(scatter)           # Changed plt2 -> plt
cbar.set_label('Life Expectancy')

plt.title('Happiness Score vs. GDP per Capita (Colored by Life Expectancy)')
plt.xlabel('GDP per Capita')
plt.ylabel('Happiness Score')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()                             # Changed plt2 -> plt

corr_matrix = df.corr(numeric_only=True)
cols = corr_matrix.columns

plt.figure(figsize=(10, 8))
heatmap = plt.imshow(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1)
plt.colorbar(heatmap, label='Correlation Coefficient')

plt.xticks(range(len(cols)), cols, rotation=45, ha='right')
plt.yticks(range(len(cols)), cols)

# Display exact correlation numbers inside each square
for i in range(len(cols)):
    for j in range(len(cols)):
        plt.text(j, i, f"{corr_matrix.iloc[i, j]:.2f}",
                 ha='center', va='center', color='black', fontsize=9)

plt.title('Correlation Heatmap of World Happiness Variables')
plt.tight_layout()
plt.show()