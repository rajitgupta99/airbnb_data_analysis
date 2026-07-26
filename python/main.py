"""Run the full Airbnb data analysis pipeline end-to-end."""

from __future__ import annotations

from data_cleaning import clean_and_export_data
from data_visualization import build_all_visualizations


def main() -> None:
    """Clean the data, export it, and generate KPI charts."""
    print("Starting end-to-end Airbnb analysis")
    cleaned_df, _ = clean_and_export_data()
    build_all_visualizations(cleaned_df)
    print("Analysis pipeline completed successfully")


if __name__ == "__main__":
    main()
