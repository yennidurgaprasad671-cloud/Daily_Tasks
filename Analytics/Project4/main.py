# =====================================================================
#
#    _   _  ___  _   _ ____  _____   ____    _    _     _____ ____
#   | | | |/ _ \| | | / ___|| ____| / ___|  / \  | |   | ____/ ___|
#   | |_| | | | | | | \___ \|  _|   \___ \ / _ \ | |   |  _| \___ \
#   |  _  | |_| | |_| |___) | |___   ___) / ___ \| |___| |___ ___) |
#   |_| |_|\___/ \___/|____/|_____| |____/_/   \_\_____|_____|____/
#
#   ======================  HOUSE SALES  ==============================
#
#   PROJECT NAME : HOUSE SALES - King County Real Estate Analysis
#   DATASET      : kc_house_data.csv (bedrooms, bathrooms, sqft_living, price)
#   TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
#   STORY: Real estate prices vary heavily based on size and rooms.
#          In this project we clean the dataset, build 6 charts, and
#          answer key market questions about luxury vs. affordable homes.
#
#   HOW TO RUN : Keep this script and kc_house_data.csv in the same folder,
#                then run: python main.py
#   NOTE       : All graphs are saved automatically inside a folder called
#                "graphs"
# =====================================================================


# =====================================================================
# IMPORTS (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" folder safely
import pandas as pd                # to load the CSV and work with DataFrames
import numpy as np                 # for maths: np.diff, np.select, arrays
import matplotlib.pyplot as plt    # to draw and save the graphs


# =====================================================================
# SETTINGS (change file/folder names here only)
# =====================================================================
CSV_FILE = "kc_house_data.csv"     # name of the dataset file
GRAPH_FOLDER = "graphs"            # folder where all graphs will be saved

# Key columns used in Scenario 1
TARGET_COLS = ["bedrooms", "bathrooms", "sqft_living", "price"]

# Create the graphs folder automatically if it does not exist
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Data Loading & Basic Cleaning
# =====================================================================
"""Tasks:
1. Load the dataset using Pandas.
2. Display first 5 rows and column names.
3. Check for missing values in bedrooms, bathrooms, sqft_living, price.
4. Fill missing values (bedrooms -> mode, others -> mean).
5. Convert these columns to numeric if required."""

print("\n" + "=" * 60)
print("SCENARIO 1 : Data Loading & Basic Cleaning")
print("=" * 60)

# 1. Load the dataset
df = pd.read_csv(CSV_FILE)

# 2. Display first 5 rows and column names
print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(list(df.columns))

# 3. Check for missing values before cleaning
print("\nMissing Values (Before Cleaning):")
print(df[TARGET_COLS].isnull().sum())

# 5. Convert columns to numeric first so text/corrupt values become NaN
for col in TARGET_COLS:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Fill missing values using mode for bedrooms and mean for others
df["bedrooms"] = df["bedrooms"].fillna(df["bedrooms"].mode()[0]).astype(int)
df["bathrooms"] = df["bathrooms"].fillna(df["bathrooms"].mean())
df["sqft_living"] = df["sqft_living"].fillna(df["sqft_living"].mean())
df["price"] = df["price"].fillna(df["price"].mean())

print("\nCleaned Data (First 5 Rows):")
print(df[TARGET_COLS].head())

print("\nMissing Values (After Cleaning):")
print(df[TARGET_COLS].isnull().sum())


# =====================================================================
# SCENARIO 2 : Line Graph + Save
# =====================================================================
"""Tasks:
1. Select id and price.
2. Take the first 10 rows only.
3. Convert price into a NumPy array.
4. Plot a line graph (X: index 0-9, Y: Price).
5. Add Title, X-label, and Y-label.
6. Save the graph as house_prices_line.png."""

print("\n" + "=" * 60)
print("SCENARIO 2 : First 10 House Prices (Line Graph)")
print("=" * 60)

# 1 & 2. Select id and price for the first 10 rows
house_data = df[["id", "price"]].head(10)
print("\nFirst 10 Houses:")
print(house_data)

# 3. Convert price into a NumPy array
prices = house_data["price"].to_numpy()

# 4 & 5. Plot line graph with labels
plt.figure(figsize=(8, 5))
plt.plot(range(10), prices, marker="o", color="darkblue")
plt.title("House Prices - First 10 Houses")
plt.xlabel("House Index (0-9)")
plt.ylabel("Price ($)")
plt.xticks(range(10))
plt.grid(True)
plt.tight_layout()

# 6. Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "house_prices_line.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 3 : Filtering + Bar Chart + Save
# =====================================================================
"""Tasks:
1. Filter houses where price > 1000000.
2. Count number of houses per bedrooms.
3. Select top bedroom categories.
4. Convert results to NumPy arrays.
5. Plot a bar chart (X: Bedrooms, Y: Count).
6. Rotate labels if needed.
7. Save graph as expensive_houses_bar.png."""

print("\n" + "=" * 60)
print("SCENARIO 3 : Expensive Houses > $1M (Bar Chart)")
print("=" * 60)

# 1. Filter houses with price > 1,000,000
expensive_houses = df[df["price"] > 1000000]
print(f"\nTotal Expensive Houses (> $1M): {len(expensive_houses)}")

# 2 & 3. Count per bedroom and take top categories sorted by bedroom count
bedroom_counts = expensive_houses["bedrooms"].value_counts().head(10).sort_index()
print("\nExpensive Houses Count by Bedrooms:")
print(bedroom_counts)

# 4. Convert results to NumPy arrays
bedrooms_arr = bedroom_counts.index.to_numpy()
counts_arr = bedroom_counts.to_numpy()

# 5 & 6. Plot bar chart with rotated labels
plt.figure(figsize=(9, 5))
plt.bar(bedrooms_arr.astype(str), counts_arr, color="teal")
plt.title("Expensive Houses (> $1M) by Bedrooms")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")
plt.xticks(rotation=45)
plt.tight_layout()

# 7. Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "expensive_houses_bar.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 4 : Pie Chart (Bedroom Distribution) + Save
# =====================================================================
"""Tasks:
1. Count number of houses by bedrooms.
2. Select top 5 bedroom categories.
3. Prepare Labels and Values.
4. Plot a pie chart with percentage labels.
5. Save graph as bedroom_distribution.png."""

print("\n" + "=" * 60)
print("SCENARIO 4 : Top 5 Bedroom Distribution (Pie Chart)")
print("=" * 60)

# 1 & 2. Count houses by bedrooms and take top 5
bedroom_dist = df["bedrooms"].value_counts().head(5)
print("\nTop 5 Bedroom Categories:")
print(bedroom_dist)

# 3. Prepare labels and values
labels = [f"{b} Bedrooms" for b in bedroom_dist.index]
values = bedroom_dist.values

# 4. Plot pie chart
plt.figure(figsize=(8, 6))
plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Top 5 Bedroom Categories Distribution")
plt.tight_layout()

# 5. Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "bedroom_distribution.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 5 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""Tasks:
Part 1: Create 'Price Category' (Luxury, Mid Range, Affordable).
Part 2: Convert price to NumPy array & compute np.diff().
Part 3: Plot Line Graph, Stacked Bar Chart, and Histogram.
Part 4: Save all three graphs.
Part 5: Print final insights."""

print("\n" + "=" * 60)
print("SCENARIO 5 : Advanced Analysis & Multiple Graphs")
print("=" * 60)

# ---- Part 1: Feature Creation ----
conditions = [
    df["price"] >= 1000000,
    (df["price"] >= 500000) & (df["price"] < 1000000),
    df["price"] < 500000
]
categories = ["Luxury", "Mid Range", "Affordable"]
df["Price Category"] = np.select(conditions, categories, default="Affordable")

print("\nSample Price Categories:")
print(df[["price", "Price Category"]].head())

# ---- Part 2: NumPy Usage ----
price_array = df["price"].to_numpy()
price_differences = np.diff(price_array)

print("\nPrice Array (First 5):", price_array[:5])
print("Price Differences (First 5):", price_differences[:5])

# ---- Part 3a & 4: Line Graph (All House Prices) ----
plt.figure(figsize=(10, 5))
plt.plot(price_array, linewidth=0.8, color="steelblue")
plt.title("Price Trend of All Houses")
plt.xlabel("House Index")
plt.ylabel("Price ($)")
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "price_trend.png"))
plt.show()
plt.close()

# ---- Part 3b & 4: Stacked Bar Chart (Price Category per Bedroom) ----
stacked_data = pd.crosstab(df["bedrooms"], df["Price Category"])
# Order columns logically from Affordable to Luxury
ordered_cols = [c for c in ["Affordable", "Mid Range", "Luxury"] if c in stacked_data.columns]
stacked_data = stacked_data[ordered_cols]

stacked_data.plot(kind="bar", stacked=True, figsize=(10, 6))
plt.title("Price Category Count per Bedroom")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")
plt.xticks(rotation=45)
plt.legend(title="Price Category")
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "price_category_stacked.png"))
plt.show()
plt.close()

# ---- Part 3c & 4: Histogram (Price Distribution) ----
plt.figure(figsize=(9, 5))
plt.hist(df["price"], bins=30, edgecolor="black", color="coral")
plt.title("Distribution of House Prices")
plt.xlabel("House Price ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "price_histogram.png"))
plt.show()
plt.close()

# ---- Part 5: Final Insights ----
print("\n" + "=" * 60)
print("FINAL INSIGHTS")
print("=" * 60)

#Insight 1: Bedroom category with the MOST expensive houses (by count)

expensive_by_bed = (
expensive_houses.groupby("bedrooms")["price"]
.agg(House_Count="count", Avg_Price="mean", Max_Price="max")
.sort_values("House_Count", ascending=False)
)
print("\n1. Expensive Houses (> $1M) Breakdown by Bedrooms:")
print(expensive_by_bed.head(5))
top_exp_bed = expensive_by_bed.index[0]
print(f"-> Answer: {top_exp_bed}-bedroom houses have the MOST expensive houses "
f"({expensive_by_bed['House_Count'].iloc[0]} houses).")

#Insight 2: Most common price category

category_counts = df["Price Category"].value_counts()
print("\n2. House Count by Price Category:")
print(category_counts)
print(f"-> Answer: '{category_counts.idxmax()}' is the most common price category.")

#Insight 3: Distribution pattern of house prices

mean_price = df["price"].mean()
median_price = df["price"].median()
skew_val = df["price"].skew()
print("\n3. House Price Distribution Pattern:")
print(f"   Mean Price   : ${mean_price:,.2f}")
print(f"   Median Price : ${median_price:,.2f}")
print(f"   Skewness     : {skew_val:.2f}")
if skew_val > 0:
    print("-> Answer: House prices are RIGHT-SKEWED and concentrated in the lower price range.")
elif skew_val < 0:
    print("-> Answer: House prices are LEFT-SKEWED.")
else:
    print("-> Answer: House prices are NORMALLY DISTRIBUTED.")
print("\n" + "=" * 60)
print(f"END OF PROJECT - All 6 graphs saved in '{GRAPH_FOLDER}/'")
print("=" * 60)


# =====================================================================
#   END OF PROJECT - HOUSE SALES
#   All 5 scenarios done. Check the "graphs" folder for the saved images.
# =====================================================================






