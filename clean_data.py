import pandas as pd
import os

# ── Paths ──────────────────────────────────────────────
RAW_PATH     = os.path.join("data", "raw", "netflix_titles.csv")
CLEANED_PATH = os.path.join("data", "cleaned", "netflix_titles_cleaned.csv")

# ── Load ───────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv(RAW_PATH)
print(f"Original shape: {df.shape}")

# ── 1. Remove duplicates ───────────────────────────────
df.drop_duplicates(inplace=True)

# ── 2. Fill missing values ─────────────────────────────
df["director"].fillna("Unknown", inplace=True)
df["cast"].fillna("Unknown", inplace=True)
df["country"].fillna("Unknown", inplace=True)
df["rating"].fillna("Not Rated", inplace=True)
df["duration"].fillna("Unknown", inplace=True)
df["date_added"].fillna("Unknown", inplace=True)

# ── 3. Clean text columns ──────────────────────────────
df["title"]    = df["title"].str.strip()
df["director"] = df["director"].str.strip()
df["country"]  = df["country"].str.strip()

# ── 4. Fix date_added column ───────────────────────────
df["date_added"] = pd.to_datetime(
    df["date_added"], errors="coerce"
)

# ── 5. Split duration into number + unit ───────────────
df["duration_value"] = df["duration"].str.extract(r"(\d+)").astype("Int64")
df["duration_unit"]  = df["duration"].str.extract(r"([A-Za-z]+)")

# ── 6. Rename columns to lowercase with underscores ────
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# ── Save ───────────────────────────────────────────────
df.to_csv(CLEANED_PATH, index=False)
print(f"Cleaned shape: {df.shape}")
print(f"Saved to: {CLEANED_PATH}")
print("Done!")