# Parse Invoice CSV

## 1. Project Overview
This project is part of the SWYNEX Python Developer Internship Task 1. It reads invoice records from a CSV file, validates the data, separates valid and invalid records, and logs errors.

The project uses fictional practice data.

## 2. Technologies Used
- Python 3
- CSV module
- Logging module
- Decimal module
- Pathlib module

All modules used are included in Python's standard library.

## 3. Project Structure
```text
SWYNEX-Parse-invoice-CSV/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── mock-input.json
│
├── output/
│   ├── parsed_invoices.csv
│   └── initial_working_copy.csv
│
├── logs/
│   └── parser.log
│
├── tests/
│   ├── invalid_quantity.csv
│   └── empty.csv
│
├── main.py
└── README.md
```

## 4. How to Run
1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Check the generated files in the `output` and `logs` folders.

## 5. Input Fields
The input CSV contains these fields:

- `invoice_id` – Invoice identification number.
- `date` – Invoice date.
- `customer_code` – Customer identification code.
- `quantity` – Number of items.
- `unit_price` – Price per item.
- `tax_rate` – Tax percentage.

## 6. Validation Rules and Assumptions
- All six expected columns must be present in the correct order.
- Invoice ID and customer code cannot be empty.
- Date must follow the `YYYY-MM-DD` format.
- Quantity must be a positive integer.
- Unit price must be a finite, non-negative decimal value.
- Tax rate must be between 0 and 100.
- Rows with missing or extra values are rejected.
- Only valid invoice records are written to the output CSV.

## 7. Output
- `parsed_invoices.csv` – Contains validated invoice records.
- `initial_working_copy.csv` – Preserves a copy of the original input.
- `parser.log` – Records rejected rows and parsing information.

## 8. Validation
The project is checked using:
1. Normal input containing the supplied practice records.
2. Empty input file.
3. Constraint violation using a synthetic invoice with an invalid quantity.

Detailed expected results, observed results and evidence are recorded in `validation-template.csv`.

## 9. Limitations
- The parser processes CSV files only.
- It does not connect to any real customer or invoice system.
- It does not calculate invoice totals.
- The input CSV must use the expected column names and order.

## 10. Conclusion
The project demonstrates CSV file handling, data type conversion, input validation, exception handling and error logging using Python.
