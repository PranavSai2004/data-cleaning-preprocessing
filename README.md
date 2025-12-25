# Data Cleaning & Preprocessing

## Objective
Clean and preprocess raw customer data by handling duplicates, missing values,
incorrect data types, and inconsistent formatting to produce an analysis-ready dataset.

## Dataset
- Simulated e-commerce customer dataset
- Common issues:
  - Duplicate records
  - Missing customer IDs
  - Inconsistent categorical values
  - Numeric fields stored as strings

## Project Structure
- data/raw → Original dataset
- data/cleaned → Cleaned output
- src → Data cleaning script
- notebooks → Exploratory analysis

## Cleaning Steps
1. Data ingestion & sanity checks
2. Duplicate detection and removal
3. Column pruning & renaming
4. Missing value handling (drop & impute)
5. Data type correction
6. Format standardization
7. Validation checks

## Tools Used
- Python
- Pandas
- NumPy
- VS Code

## Output
Cleaned dataset saved as:
