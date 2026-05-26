import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── Load cleaned data ──────────────────────────────────
df = pd.read_csv(os.path.join("data", "cleaned", "netflix_titles_cleaned.csv"))

# ── Setup ──────────────────────────────────────────────
sns.set_theme(style="darkgrid")
os.makedirs("visuals", exist_ok=True)

# ── 1. Movies vs TV Shows ──────────────────────────────
plt.figure(figsize=(6, 4))
df["type"].value_counts().plot(kind="bar", color=["#E50914", "#221F1F"], edgecolor="white")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visuals/movies_vs_tvshows.png")
plt.close()
print("Chart 1 saved")

# ── 2. Top 10 countries ────────────────────────────────
plt.figure(figsize=(8, 5))
top_countries = df["country"].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index, palette="Reds_r")
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("visuals/top_countries.png")
plt.close()
print("Chart 2 saved")

# ── 3. Content added per year ──────────────────────────
plt.figure(figsize=(10, 5))
df["year_added"] = pd.to_datetime(df["date_added"], errors="coerce").dt.year
yearly = df["year_added"].value_counts().sort_index()
sns.lineplot(x=yearly.index, y=yearly.values, color="#E50914", linewidth=2.5)
plt.title("Netflix Content Added Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("visuals/content_per_year.png")
plt.close()
print("Chart 3 saved")

# ── 4. Top 10 ratings ─────────────────────────────────
plt.figure(figsize=(8, 5))
top_ratings = df["rating"].value_counts().head(10)
sns.barplot(x=top_ratings.index, y=top_ratings.values, palette="Reds_r")
plt.title("Most Common Netflix Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("visuals/top_ratings.png")
plt.close()
print("Chart 4 saved")

print("\nAll charts saved to visuals/ folder!")