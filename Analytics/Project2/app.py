#   ======================  GAME SCORES  ==============================
#
#   PROJECT NAME : GAME SCORES - A Data Journey Through Video Game Reviews
#   DATASET      : ign.csv (title, platform, score, genre, editors_choice, release_year)
#   TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
#   STORY: Video games span across many platforms, genres, and years.
#          In this project we load the review data, clean it, draw graphs,
#          and answer key questions about game quality over time.
#
#   HOW TO RUN : keep this app.py and the CSV file in the same folder, then
#                python app.py
#   NOTE       : All graphs are saved automatically inside a folder called
#                "graphs" (and also in the main folder as requested)
# =====================================================================


# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" folder
import pandas as pd                # to load the CSV and work with tables (DataFrame)
import numpy as np                 # for maths: np.array, np.diff, np.polyfit
import matplotlib.pyplot as plt    # to draw and save the graphs


# =====================================================================
# SETTINGS  (change them here only, nowhere else)
# =====================================================================
CSV_FILE = "ign.csv"               # name of the dataset file (change if needed)
GRAPH_FOLDER = "graphs"            # folder where all graphs will be saved

# Create the graphs folder. exist_ok=True means "no error if it already exists"
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Basic Data Loading & Cleaning
# =====================================================================
"""Load and clean the game reviews dataset so all later scenarios work smoothly.
Tasks:
1. Load the dataset using Pandas.
2. Display:
○ First 5 rows (head())
○ Last 5 rows (tail())
○ Shape of dataset
3. Remove the unnecessary column:
○ "Unnamed: 0" (index column)
4. Check for missing values in:
○ score, genre, platform
5. Handle missing values:
○ Fill numeric column score with mean
○ Fill categorical column genre with mode
6. Ensure correct data types:
○ score → float
○ release_year, release_month, release_day → integer"""

print("\n" + "=" * 60)
print("SCENARIO 1 : Basic Data Loading & Cleaning")
print("=" * 60)

#1. Load the dataset using Pandas.
df = pd.read_csv(CSV_FILE)

#2. Display: First 5 rows (head()),Last 5 rows (tail()) and  Shape of dataset
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("Shape of Dataset ",df.shape)

#3. Remove the unnecessary column:"Unnamed: 0" (index column)
if "Unnamed: 0" in df.columns:
    df = df.drop(columns = ["Unnamed: 0"])
    print("Unnamed: 0 columns are deleted ")

#4. Check for missing values in:score, genre, platform
print("\nMissing values (before handling):")
print(df[["score", "genre", "platform"]].isnull().sum())

# 5. Handle missing values
# Convert score to numeric first in case any text/bad values exist
df["score"] = pd.to_numeric(df["score"], errors="coerce")

# Fill numeric column 'score' with its mean
score_mean = df["score"].mean()
df["score"] = df["score"].fillna(score_mean)

# Fill categorical column 'genre' with its mode
genre_mode = df["genre"].mode()[0]
df["genre"] = df["genre"].fillna(genre_mode)

print("\nMissing values (after handling):")
print(df[["score", "genre", "platform"]].isnull().sum())

# 6. Ensure correct data types
df["score"] = df["score"].astype(float)

date_cols = ["release_year", "release_month", "release_day"]
for col in date_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

print("\nData types after conversion:")
print(df.dtypes)

# =====================================================================
# SCENARIO 2 : Line Graph (Score Trend) + Save
# =====================================================================
"""You want to analyze how game scores change over time.
Tasks:
1. Group data by release_year.
2. Calculate average score per year using Pandas.
3. Convert results into NumPy arrays.
4. Plot a line graph:
   o X-axis -> release_year
   o Y-axis -> average score
5. Add:
   o Title: "Average Game Score Over Years"
   o Axis labels
6. Save the graph: plt.savefig("avg_score_trend.png")"""

print("\n" + "=" * 60)
print("SCENARIO 2 : Line Graph (Score Trend)")
print("=" * 60)

# 1 & 2. Group by release_year and calculate average score per year
yearly_avg = df.groupby("release_year")["score"].mean().sort_index()
print(yearly_avg.head())

# 3. Convert results into NumPy arrays
years_arr = yearly_avg.index.to_numpy()
avg_scores_arr = yearly_avg.to_numpy()

# 4. Plot a line graph
plt.figure(figsize=(10, 5))
plt.plot(years_arr, avg_scores_arr, marker="o", color="darkblue")

# 5. Add title and axis labels
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True)
plt.tight_layout()

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "avg_score_trend.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 3 : Filtering + Bar Chart + Save
# =====================================================================
"""You want to compare top platforms.
Tasks:
1. Filter dataset where: score > 7
2. Count number of high-rated games per platform.
3. Select top 10 platforms using Pandas.
4. Convert data into NumPy arrays.
5. Plot a bar chart:
   o X-axis -> platform
   o Y-axis -> count of games
6. Rotate x-axis labels for readability.
7. Save the graph: plt.savefig("top_platforms_bar.png")"""

print("\n" + "=" * 60)
print("SCENARIO 3 : Top Platforms for High-Rated Games (Bar Chart)")
print("=" * 60)

# 1. Filter dataset where score > 7
high_rated = df[df["score"] > 7]

# 2 & 3. Count high-rated games per platform and select top 10
top_platforms = high_rated["platform"].value_counts().head(10)
print("\nTop 10 Platforms (score > 7):")
print(top_platforms)

# 4. Convert data into NumPy arrays
platforms_arr = top_platforms.index.to_numpy()
counts_arr = top_platforms.to_numpy()

# 5 & 6. Plot a bar chart and rotate x-axis labels
plt.figure(figsize=(11, 6))
plt.bar(platforms_arr, counts_arr, color="teal")
plt.title("Top 10 Platforms by High-Rated Games (Score > 7)")
plt.xlabel("Platform")
plt.ylabel("Count of Games")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# 7. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "top_platforms_bar.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 4 : Aggregation + Pie Chart + Save
# =====================================================================
"""You want to analyze genre distribution.
Tasks:
1. Count the number of games per genre.
2. Select top 5 genres using Pandas.
3. Prepare labels and values.
4. Plot a pie chart:
   o Labels -> genre
   o Values -> count
5. Add percentage labels (autopct).
6. Save the graph: plt.savefig("genre_distribution.png")"""

print("\n" + "=" * 60)
print("SCENARIO 4 : Genre Distribution (Pie Chart)")
print("=" * 60)

# 1 & 2. Count games per genre and select top 5
top_genres = df["genre"].value_counts().head(5)
print("\nTop 5 Genres:")
print(top_genres)

# 3. Prepare labels and values
genre_labels = top_genres.index.to_numpy()
genre_values = top_genres.to_numpy()

# 4 & 5. Plot pie chart with percentage labels
plt.figure(figsize=(7, 7))
plt.pie(genre_values, labels=genre_labels, autopct="%1.1f%%", startangle=90)
plt.title("Top 5 Game Genres Distribution")
plt.tight_layout()

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "genre_distribution.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 5 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""You are asked to perform a detailed analysis of review patterns.
Part 1: Feature Engineering (score_category, editors_choice binary)
Part 2: NumPy Analysis (np.diff on average yearly scores)
Part 3: Visualizations (Line graph, Stacked Bar Chart, Histogram)
Part 4: Save All Graphs
Part 5: Insights"""

print("\n" + "=" * 60)
print("SCENARIO 5 : Advanced Analysis + Multiple Graphs")
print("=" * 60)

# ---- Part 1: Feature Engineering ----
# 1. Create score_category column
def categorize_score(s):
    if s >= 9:
        return "Excellent"
    elif s >= 7:
        return "Good"
    else:
        return "Average"

df["score_category"] = df["score"].apply(categorize_score)

# 2. Convert editors_choice: Y -> 1, N -> 0
df["editors_choice_num"] = df["editors_choice"].map({"Y": 1, "N": 0}).fillna(0).astype(int)

print("\nSample after Feature Engineering:")
print(df[["score", "score_category", "editors_choice", "editors_choice_num"]].head())


# ---- Part 2: NumPy Analysis ----
# Calculate yearly score growth using np.diff() on average yearly scores
yearly_growth = np.diff(avg_scores_arr)
growth_years = years_arr[1:]

print("\nYearly Score Growth (first 5 transitions):")

for yr, gr in list(zip(growth_years, yearly_growth))[:5]:
    print(f"  {yr}: {gr:+.3f}")

#----Part 3 & 4 - Visualizations & Saving-----
# ---------------------------------------------------------------------
# GRAPH 1 : Line Graph (Trend of Average Score Per Release Year)
# ---------------------------------------------------------------------

plt.figure(figsize=(11, 5))

plt.plot(
    years_arr,
    avg_scores_arr,
    marker="o",
    linewidth=2,
    color="purple",
    label="Average Score"
)

plt.title("Trend of Average Game Score Per Release Year", fontsize=13, fontweight="bold")
plt.xlabel("Release Year", fontsize=11)
plt.ylabel("Average Score", fontsize=11)
plt.xticks(years_arr[::2], rotation=45)        # show every 2nd year so labels don't overlap
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"))
plt.show()
plt.close()

# ---------------------------------------------------------------------
# GRAPH 2 : Stacked Bar Chart (Count of Score Categories Per Year)
# ---------------------------------------------------------------------

# Build a table with release_year as rows and score_category as columns
category_counts = pd.crosstab(df["release_year"], df["score_category"])

# Ensure all 3 categories exist in the exact order we want to stack them
categories = ["Average", "Good", "Excellent"]
colors = ["#ff9933", "#3399ff", "#33cc66"]    # Orange, Blue, Green

for cat in categories:
    if cat not in category_counts.columns:
        category_counts[cat] = 0
category_counts = category_counts[categories]

plt.figure(figsize=(12, 6))

# Start stacking from 0 at the bottom
bottom_vals = np.zeros(len(category_counts))
years_list = category_counts.index.to_numpy()

for cat, color in zip(categories, colors):
    values = category_counts[cat].to_numpy()
    plt.bar(
        years_list,
        values,
        bottom=bottom_vals,
        label=cat,
        color=color,
        edgecolor="white",
        width=0.75
    )
    bottom_vals = bottom_vals + values        # update bottom for the next layer

plt.title("Count of Score Categories Per Release Year", fontsize=13, fontweight="bold")
plt.xlabel("Release Year", fontsize=11)
plt.ylabel("Number of Games", fontsize=11)
plt.xticks(years_list[::2], rotation=45)
plt.legend(title="Score Category", loc="upper left")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"))
plt.show()
plt.close()

# ---------------------------------------------------------------------
# GRAPH 3 : Histogram (Distribution of Game Scores)
# ---------------------------------------------------------------------
plt.figure(figsize=(10, 5))

plt.hist(
    df["score"].to_numpy(),
    bins=20,
    color="steelblue",
    edgecolor="black",
    alpha=0.85
)

# Add a vertical dashed line showing the overall average score
mean_score = df["score"].mean()
plt.axvline(mean_score, color="red", linestyle="--", linewidth=2, label=f"Mean Score ({mean_score:.2f})")

plt.title("Distribution of Game Scores", fontsize=13, fontweight="bold")
plt.xlabel("Game Score", fontsize=11)
plt.ylabel("Frequency (Number of Games)", fontsize=11)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"))
plt.show()
plt.close()

print("\nAll Scenario 5 graphs saved successfully!")
print("\n" + "=" * 60)
print("END OF PROJECT - GAME SCORES")
print("=" * 60)

# =====================================================================
#   END OF PROJECT - GAME SCORES
#   All 5 scenarios done. Check the "graphs" folder for the saved images.
# =====================================================================



