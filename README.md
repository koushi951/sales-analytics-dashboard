# Sales Analytics Dashboard

End-to-end sales analytics project using Python, SQL and Streamlit.

**Live dashboard:** https://sales-profit-analysis.streamlit.app

![Dashboard](dashboard.png)

## What I did
- Cleaned the Superstore dataset (9,994 line items, 5,009 orders) with Pandas
- Stored it in a SQLite database and answered business questions with SQL
- Built an interactive Streamlit dashboard with Region and Category filters

## Key insights
- Furniture has about 742K in sales but only a 2.5% profit margin
- Tables and Bookcases lose money, with average discounts of 26% and 21%
- Every order with a discount above 20% loses money, about 135K combined
- Discounts up to 20% stay profitable, so a 20% cap would protect profit

## Tech stack
Python, Pandas, SQL (SQLite), Streamlit

## Dataset
Superstore Sales dataset from Kaggle.

## Run locally
pip install -r requirements.txt
python -m streamlit run app.py
