"""Create KPI charts for the cleaned Airbnb dataset."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from data_cleaning import BASE_DIR, clean_and_export_data

CHARTS_DIR = BASE_DIR / "python" / "charts"


def ensure_chart_directory(output_dir: Path | None = None) -> Path:
    """Create the chart output folder if it does not already exist."""
    chart_dir = output_dir or CHARTS_DIR
    chart_dir.mkdir(parents=True, exist_ok=True)
    return chart_dir


def plot_listing_count_by_borough(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which borough has the largest listing inventory?"""
    chart_dir = ensure_chart_directory(output_dir)
    counts = df["neighbourhood_group"].value_counts().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    counts.plot(kind="bar", color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"])
    plt.title("Listings by Borough")
    plt.ylabel("Number of Listings")
    plt.xlabel("Borough")
    plt.tight_layout()
    path = chart_dir / "listings_by_borough.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_average_price_by_room_type(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which room type commands the highest average nightly price?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("room_type")["price"].mean().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar", color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    plt.title("Average Price by Room Type")
    plt.ylabel("Average Price (USD)")
    plt.xlabel("Room Type")
    for index, value in enumerate(summary):
        plt.text(index, value + 3, f"{value:.0f}", ha="center", va="bottom")
    plt.tight_layout()
    path = chart_dir / "average_price_by_room_type.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_average_price_by_borough(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: How do average listing prices vary across boroughs?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("neighbourhood_group")["price"].mean().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar", color=["#17becf", "#bcbd22", "#7f7f7f", "#e377c2", "#8c564b"])
    plt.title("Average Price by Borough")
    plt.ylabel("Average Price (USD)")
    plt.xlabel("Borough")
    for index, value in enumerate(summary):
        plt.text(index, value + 3, f"{value:.0f}", ha="center", va="bottom")
    plt.tight_layout()
    path = chart_dir / "average_price_by_borough.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_top_neighbourhoods_by_price(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which neighborhoods have the highest average nightly price?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("neighbourhood")["price"].mean().sort_values(ascending=False).head(10)
    plt.figure(figsize=(10, 6))
    summary.plot(kind="bar")
    plt.title("Top 10 Neighborhoods by Average Price")
    plt.ylabel("Average Price (USD)")
    plt.xlabel("Neighborhood")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    path = chart_dir / "top_neighbourhoods_by_price.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_room_type_mix(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: What share of listings are entire homes versus private rooms?"""
    chart_dir = ensure_chart_directory(output_dir)
    counts = df["room_type"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    plt.title("Room Type Mix")
    plt.axis("equal")
    path = chart_dir / "room_type_mix.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_review_activity_by_month(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: When were listings reviewed most actively over time?"""
    chart_dir = ensure_chart_directory(output_dir)
    review_counts = df["review_month"].value_counts().reindex([
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ], fill_value=0)
    plt.figure(figsize=(10, 5))
    review_counts.plot(kind="line", marker="o")
    plt.title("Review Activity by Month")
    plt.ylabel("Number of Reviews")
    plt.xlabel("Month")
    plt.tight_layout()
    path = chart_dir / "review_activity_by_month.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_availability_distribution(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: How much availability do listings typically have across a year?"""
    chart_dir = ensure_chart_directory(output_dir)
    plt.figure(figsize=(8, 5))
    plt.boxplot(df["availability_365"], vert=True)
    plt.title("Availability Distribution")
    plt.ylabel("Available Days per Year")
    plt.tight_layout()
    path = chart_dir / "availability_distribution.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_revenue_potential_by_borough(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which borough offers the strongest estimated revenue potential?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("neighbourhood_group")["estimated_annual_revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar", color=["#ffbb78", "#98df8a", "#c5b0d5", "#ff9896", "#c49c94"])
    plt.title("Estimated Annual Revenue Potential by Borough")
    plt.ylabel("Estimated Revenue (USD)")
    plt.xlabel("Borough")
    plt.tight_layout()
    path = chart_dir / "revenue_potential_by_borough.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_reviews_by_room_type(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which room type accumulates the highest review volume?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("room_type")["number_of_reviews"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar")
    plt.title("Review Volume by Room Type")
    plt.ylabel("Total Reviews")
    plt.xlabel("Room Type")
    plt.tight_layout()
    path = chart_dir / "reviews_by_room_type.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_numeric_correlation_heatmap(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which numeric variables move together most strongly?"""
    chart_dir = ensure_chart_directory(output_dir)
    numeric_columns = ["price", "minimum_nights", "number_of_reviews", "reviews_per_month", "availability_365"]
    corr_matrix = df[numeric_columns].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    path = chart_dir / "correlation_heatmap.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_price_distribution_by_borough(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: How dispersed are listing prices across boroughs?"""
    chart_dir = ensure_chart_directory(output_dir)
    plt.figure(figsize=(10, 5))
    df.boxplot(column="price", by="neighbourhood_group", grid=False)
    plt.title("Price Distribution by Borough")
    plt.suptitle("")
    plt.ylabel("Price (USD)")
    plt.xlabel("Borough")
    plt.tight_layout()
    path = chart_dir / "price_distribution_by_borough.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_reviews_per_month_by_borough(df: pd.DataFrame, output_dir: Path | None = None) -> Path:
    """Business question: Which boroughs receive the most review activity per listing?"""
    chart_dir = ensure_chart_directory(output_dir)
    summary = df.groupby("neighbourhood_group")["reviews_per_month"].mean().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar")
    plt.title("Average Reviews per Month by Borough")
    plt.ylabel("Average Reviews per Month")
    plt.xlabel("Borough")
    plt.tight_layout()
    path = chart_dir / "reviews_per_month_by_borough.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def build_all_visualizations(cleaned_df: pd.DataFrame, output_dir: Path | None = None) -> list[Path]:
    """Create the full set of KPI charts and return their output paths."""
    chart_dir = ensure_chart_directory(output_dir)
    print(f"Saving charts to {chart_dir}")
    chart_paths = [
        plot_listing_count_by_borough(cleaned_df, chart_dir),
        plot_average_price_by_room_type(cleaned_df, chart_dir),
        plot_average_price_by_borough(cleaned_df, chart_dir),
        plot_top_neighbourhoods_by_price(cleaned_df, chart_dir),
        plot_room_type_mix(cleaned_df, chart_dir),
        plot_review_activity_by_month(cleaned_df, chart_dir),
        plot_availability_distribution(cleaned_df, chart_dir),
        plot_revenue_potential_by_borough(cleaned_df, chart_dir),
        plot_reviews_by_room_type(cleaned_df, chart_dir),
        plot_numeric_correlation_heatmap(cleaned_df, chart_dir),
        plot_price_distribution_by_borough(cleaned_df, chart_dir),
        plot_reviews_per_month_by_borough(cleaned_df, chart_dir),
    ]
    return chart_paths


def main() -> None:
    """Build charts from the cleaned dataset as a standalone script."""
    cleaned_df, _ = clean_and_export_data()
    build_all_visualizations(cleaned_df)


if __name__ == "__main__":
    main()
