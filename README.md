# Netflix Titles Data Cleaning & Analysis Project

## Overview
This project cleans and analyses the Netflix Titles dataset using Python and Pandas.
The dataset contains 8,807 Netflix titles including Movies and TV Shows.

## What Was Cleaned
- Filled missing values in director, cast, country, rating, duration
- Removed duplicate rows
- Stripped whitespace from text columns
- Converted date_added to proper datetime format
- Split duration into separate value and unit columns
- Dataset grew from 12 to 14 columns after cleaning

## Analysis & Insights

### Movies vs TV Shows
![Movies vs TV Shows](visuals/movies_vs_tvshows.png)

### Top 10 Countries Producing Netflix Content
![Top Countries](visuals/top_countries.png)

### Netflix Content Added Per Year
![Content Per Year](visuals/content_per_year.png)

### Most Common Netflix Ratings
![Top Ratings](visuals/top_ratings.png)

## How to Run
1. Clone the repository: git clone https://github.com/Livhuwani-LM/netflix-titles-cleaning.git
2. Create a virtual environment: python -m venv venv
3. Activate it: venv\Scripts\activate
4. Install dependencies: pip install -r requirements.txt
5. Run cleaning: python clean_data.py
6. Run analysis: python analyse_data.py

## Tools Used
- Python 3.14
- Pandas
- Matplotlib
- Seaborn
- Git & GitHub
