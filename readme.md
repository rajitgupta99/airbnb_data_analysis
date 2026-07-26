# NYC Airbnb Listing Analysis

This project analyzes New York City Airbnb listing data to uncover pricing, availability, review, and location patterns derived from the raw file in the data folder.

## Dataset Description
- Source: Airbnb listings dataset for New York City (AB_NYC_2019)
- Size: 48,895 listing records
- Key fields: listing id, listing name, host, borough, neighborhood, room type, latitude, longitude, price, minimum nights, reviews, availability, and review dates

## Project Structure
- python/data_cleaning.py: loads, cleans, and exports the dataset
- python/data_visualization.py: builds KPI charts and saves them as PNG files
- python/main.py: runs the full pipeline end-to-end
- notebook/analysis.ipynb: interactive notebook version of the workflow
- tableau/cleaned_data.csv and tableau_notes.md: Tableau-ready export and dashboard notes
- powerbi/cleaned_data.csv and powerbi_notes.md: Power BI-ready export and dashboard notes

## How to Run
1. Create and activate a virtual environment
2. Install dependencies: pip install -r requirement.txt
3. Run the project: python python/main.py

## KPI Summary
- Listings by borough: shows where the largest inventory is concentrated
- Average price by room type: identifies the most expensive accommodation format
- Average price by borough: highlights market pricing differences
- Top neighborhoods by price: flags premium neighborhoods
- Room type mix: shows how listings are distributed by accommodation type
- Review activity by month: reveals seasonal review patterns
- Availability distribution: summarizes how often listings are bookable
- Estimated revenue potential by borough: highlights borough-level revenue opportunity
- Review volume by room type: shows where guest feedback is concentrated
- Correlation heatmap: identifies relationships among price, availability, and reviews
- Price distribution by borough: shows the spread of prices across markets
- Reviews per month by borough: highlights neighborhoods with stronger engagement

## Screenshots
Charts are saved in python/charts/ and can be reviewed there.

## Tools Used
- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook
- Tableau
- Power BI
