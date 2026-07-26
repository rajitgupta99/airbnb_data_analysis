"""Clean and export the Airbnb dataset for downstream analysis."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_PATH = DATA_DIR / "AB_NYC_2019.csv"
TABLEAU_EXPORT_PATH = BASE_DIR / "tableau" / "cleaned_data.csv"
POWERBI_EXPORT_PATH = BASE_DIR / "powerbi" / "cleaned_data.csv"


def detect_encoding(file_path: Path) -> str:
    """Return a likely encoding for the raw CSV file."""
    for encoding in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            with file_path.open("r", encoding=encoding):
                pass
            return encoding
        except UnicodeDecodeError:
            continue
    return "utf-8"


def load_raw_data(raw_path: Path | None = None) -> pd.DataFrame:
    """Load the raw CSV file and log the detected encoding and shape."""
    path = raw_path or RAW_DATA_PATH
    print(f"Loading raw data from {path}")
    encoding = detect_encoding(path)
    print(f"Detected encoding: {encoding}")
    df = pd.read_csv(path, encoding=encoding)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns")
    return df


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names to a consistent snake_case style."""
    df = df.copy()
    renamed = {}
    for column in df.columns:
        cleaned = column.strip().lower().replace(" ", "_")
        cleaned = cleaned.replace("-", "_")
        renamed[column] = cleaned
    df = df.rename(columns=renamed)
    if "last_review" in df.columns:
        df = df.rename(columns={"last_review": "last_review_date"})
    return df


def clean_text_fields(df: pd.DataFrame) -> pd.DataFrame:
    """Strip whitespace and standardize common text fields."""
    df = df.copy()
    text_columns = ["name", "host_name", "neighbourhood_group", "neighbourhood", "room_type"]
    for column in text_columns:
        if column in df.columns:
            df[column] = df[column].fillna("Unknown").astype(str).str.strip()

    df["name"] = df["name"].str.replace(r"\s+", " ", regex=True)
    df["host_name"] = df["host_name"].str.replace(r"\s+", " ", regex=True)
    df["neighbourhood_group"] = df["neighbourhood_group"].str.title()
    df["neighbourhood"] = df["neighbourhood"].str.title()

    room_type_map = {
        "entire home/apt": "Entire home/apt",
        "private room": "Private room",
        "shared room": "Shared room",
    }
    df["room_type"] = df["room_type"].str.lower().map(room_type_map).fillna(df["room_type"])
    return df


def clean_numeric_fields(df: pd.DataFrame) -> pd.DataFrame:
    """Convert numeric columns to the right type and fill missing values sensibly."""
    df = df.copy()
    numeric_columns = {
        "id": "int64",
        "host_id": "int64",
        "latitude": "float64",
        "longitude": "float64",
        "price": "float64",
        "minimum_nights": "float64",
        "number_of_reviews": "float64",
        "reviews_per_month": "float64",
        "calculated_host_listings_count": "float64",
        "availability_365": "float64",
    }
    for column, dtype in numeric_columns.items():
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
            if column in {"id", "host_id"}:
                df[column] = df[column].astype("Int64")
            else:
                df[column] = df[column].astype(dtype)

    df["price"] = df["price"].fillna(df["price"].median())
    df["minimum_nights"] = df["minimum_nights"].fillna(1)
    df["number_of_reviews"] = df["number_of_reviews"].fillna(0)
    df["reviews_per_month"] = df["reviews_per_month"].fillna(0)
    df["calculated_host_listings_count"] = df["calculated_host_listings_count"].fillna(1)
    df["availability_365"] = df["availability_365"].fillna(df["availability_365"].median())
    df["latitude"] = df["latitude"].fillna(df["latitude"].median())
    df["longitude"] = df["longitude"].fillna(df["longitude"].median())
    return df


def clean_date_fields(df: pd.DataFrame) -> pd.DataFrame:
    """Parse review dates and keep missing values explicit."""
    df = df.copy()
    if "last_review_date" in df.columns:
        df["last_review_date"] = pd.to_datetime(df["last_review_date"], errors="coerce")
        df["review_month"] = df["last_review_date"].dt.month_name()
        df["review_year"] = df["last_review_date"].dt.year
    else:
        df["review_month"] = pd.Series(["Unknown"] * len(df), index=df.index)
        df["review_year"] = pd.Series([np.nan] * len(df), index=df.index)
    return df


def handle_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """Cap extreme values in numeric fields that would skew visualizations."""
    df = df.copy()
    price_cap = df["price"].quantile(0.99)
    minimum_nights_cap = df["minimum_nights"].quantile(0.90)
    df["price_outlier_flag"] = df["price"] > price_cap
    df["minimum_nights_outlier_flag"] = df["minimum_nights"] > minimum_nights_cap
    df["price"] = df["price"].clip(upper=price_cap)
    df["minimum_nights"] = df["minimum_nights"].clip(upper=minimum_nights_cap)
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create derived fields useful for KPI reporting."""
    df = df.copy()
    df["availability_ratio"] = df["availability_365"] / 365
    df["review_presence"] = df["number_of_reviews"] > 0
    df["estimated_annual_revenue"] = (df["price"] * df["availability_365"] / 365) * 30
    df["listing_age_bucket"] = np.select(
        [df["minimum_nights"] <= 2, df["minimum_nights"] <= 7, df["minimum_nights"] <= 30],
        ["Short stay", "Medium stay", "Long stay"],
        default="Extended stay",
    )
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove exact duplicate records while preserving the first occurrence."""
    original_rows = len(df)
    df = df.drop_duplicates()
    print(f"Removed {original_rows - len(df)} duplicate rows")
    return df


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Run the full cleaning pipeline and return a cleaned dataframe."""
    print("Starting data cleaning")
    df = standardize_columns(df)
    df = clean_text_fields(df)
    df = clean_numeric_fields(df)
    df = clean_date_fields(df)
    df = handle_outliers(df)
    df = engineer_features(df)
    df = remove_duplicates(df)
    print(f"Cleaned dataset contains {len(df)} rows")
    return df


def export_cleaned_data(df: pd.DataFrame, output_paths: Iterable[Path] | None = None) -> list[Path]:
    """Write the cleaned dataset to the Tableau and Power BI export locations."""
    paths = list(output_paths or [TABLEAU_EXPORT_PATH, POWERBI_EXPORT_PATH])
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(path, index=False)
        print(f"Exported cleaned data to {path}")
    return paths


def clean_and_export_data(raw_path: Path | None = None) -> tuple[pd.DataFrame, list[Path]]:
    """Load, clean, and export the Airbnb data."""
    raw_df = load_raw_data(raw_path)
    cleaned_df = clean_dataset(raw_df)
    export_paths = export_cleaned_data(cleaned_df)
    return cleaned_df, export_paths


def main() -> None:
    """Run the cleaning pipeline as a standalone script."""
    clean_and_export_data()


if __name__ == "__main__":
    main()
