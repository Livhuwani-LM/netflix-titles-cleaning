<<<<<<< HEAD
# Netflix Titles Data Cleaning Project

## Overview
This project cleans the Netflix Titles dataset using Python and Pandas.

## Dataset
- Source: Netflix Titles CSV (8,807 rows, 12 columns)
- Raw data is stored in `data/raw/`
- Cleaned data is saved in `data/cleaned/`

## What Was Cleaned
- Filled missing values in director, cast, country, rating, duration
- Removed duplicate rows
- Stripped whitespace from text columns
- Converted date_added to proper datetime format
- Split duration into separate value and unit columns

## How to Run
1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the script: `python clean_data.py`

## Tools Used
- Python 3.14
- Pandas
- OpenPyXL
=======
# netflix-titles-cleaning
Data cleaning project for Netflix Titles dataset
>>>>>>> b1b65a8595bc5fc65eb72f3222bafeeab5182f85
