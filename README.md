# Data Cleaning & Preprocessing Project

## Objective
The objective of this project is to transform raw, unstructured customer data into a
clean, consistent, and analysis-ready dataset using systematic data cleaning and
preprocessing techniques.

This project demonstrates real-world data handling skills such as schema normalization,
duplicate detection, missing value handling, data type correction, and validation checks.

## Dataset Description
- **Source**: Simulated e-commerce customer dataset
- **Records**: 100
- **Initial Issues Identified**:
  - Inconsistent column naming conventions
  - Redundant index column
  - Date fields stored as strings
  - Multiple phone number fields
  - Potential duplicate records

## Project Structure
data-cleaning-preprocessing/
│
├── data/
│ ├── raw/ # Original dataset (unchanged)
│ └── cleaned/ # Cleaned output dataset
│
├── src/ # Data cleaning script
├── notebooks/ # Exploratory analysis notebook
├── requirements.txt
├── README.md
└── .gitignore

## Data Cleaning Workflow

1. **Data Ingestion**
   - Loaded CSV data using pandas
   - Performed initial shape, schema, and memory inspection

2. **Column Standardization**
   - Converted column names to lowercase
   - Replaced spaces with underscores for consistency

3. **Duplicate Handling**
   - Checked for duplicate records and removed them if found

4. **Column Management**
   - Dropped redundant index column
   - Created a unified `customer_name` field
   - Reordered columns for better readability

5. **Missing Value Handling**
   - Removed rows with missing customer identifiers
   - Filled optional phone fields with empty values

6. **Data Type Correction**
   - Converted subscription date from string to datetime format

7. **Format Standardization**
   - Normalized text columns (lowercase, trimmed whitespace)

8. **Validation Checks**
   - Ensured no duplicate records remain
   - Verified absence of missing customer IDs

## Tools & Technologies Used
- Python 3
- Pandas
- NumPy
- VS Code
- Git & GitHub

## Output
The final cleaned dataset is saved at:
data/cleaned/customers_cleaned.csv

This dataset is ready for downstream analysis or modeling.

## How to Run the Project

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies:

pip install -r requirements.txt

Run the data cleaning script:

python src/data_cleaning.py

Key Skills Demonstrated:

Data quality assessment
Pandas data manipulation
Real-world data cleaning practices
Reproducible project structuring
Validation-driven data processing

Author
Pranav Sai
