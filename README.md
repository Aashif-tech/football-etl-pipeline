# Football ETL Pipeline 🏆

## Project Overview
An end-to-end ETL pipeline that fetches real Premier League 
data from a REST API, stores it in MySQL, transforms it 
using Python and visualizes it in Google Looker Studio.

## Tech Stack
- Python (requests, pandas, mysql-connector)
- MySQL
- Google Looker Studio

## Pipeline Flow
Football API → Python → MySQL → Transformation → Dashboard

## What It Does
- Fetches live Premier League standings from API-Football
- Stores raw data in MySQL database
- Transforms data with custom metrics:
  - Goal difference
  - Win percentage
  - Form rating (Excellent/Good/Average/Poor)
- Visualizes results in interactive dashboard