
import csv
import logging
import shutil
from pathlib import Path
from datetime import datetime
from decimal import Decimal, InvalidOperation

# Project folders
BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_FILE = OUTPUT_DIR / "parsed_invoices.csv"
WORKING_COPY = OUTPUT_DIR / "initial_working_copy.csv"
LOG_FILE = LOG_DIR / "parser.log"

# Create folders if they do not exist
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

EXPECTED_FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def parse_invoice(row):
    """Convert CSV values into their correct Python types."""

    invoice_id = row["invoice_id"].strip()
    customer_code = row["customer_code"].strip()

    if not invoice_id:
        raise ValueError("Invoice ID is missing")

    if not customer_code:
        raise ValueError("Customer code is missing")

    invoice_date = datetime.strptime(
        row["date"].strip(), "%Y-%m-%d"
    ).date()

    quantity = int(row["quantity"])
    unit_price = Decimal(row["unit_price"])
    tax_rate = Decimal(row["tax_rate"])

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    if not unit_price.is_finite():
        raise ValueError("Unit price must be finite")

    if not tax_rate.is_finite() or not Decimal("0") <= tax_rate <= Decimal("100"):
        raise ValueError("Tax rate must be between 0 and 100")

    return {
        "invoice_id": invoice_id,
        "date": invoice_date.isoformat(),
        "customer_code": customer_code,
        "quantity": quantity,
        "unit_price": str(unit_price),
        "tax_rate": str(tax_rate)
    }


def main():

    if not INPUT_FILE.exists():
        logging.error("Input file is missing: %s", INPUT_FILE)
        print("Error: Input CSV file not found.")
        return

    # Preserve original input in a separate working copy
    shutil.copy2(INPUT_FILE, WORKING_COPY)

    valid_invoices = []
    valid_count = 0
    invalid_count = 0

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            logging.error("Input CSV file is empty.")
            print("Error: Input CSV file is empty.")
            return

        if reader.fieldnames != EXPECTED_FIELDS:
            logging.error("CSV header does not match expected fields.")
            print("Error: Invalid CSV header.")
            return

        for row_number, row in enumerate(reader, start=2):

            try:
                if None in row or any(
                    value is None or value.strip() == ""
                    for value in row.values()
                ):
                    raise ValueError("Missing or extra CSV values")

                invoice = parse_invoice(row)
                valid_invoices.append(invoice)
                valid_count += 1

            except (ValueError, TypeError, InvalidOperation) as error:
                invalid_count += 1
                logging.error(
                    "Row %d rejected: %s | Data: %s",
                    row_number, error, row
                )

    # Save successfully parsed invoices
    with open(
        OUTPUT_FILE, "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=EXPECTED_FIELDS
        )

        writer.writeheader()
        writer.writerows(valid_invoices)

    logging.info(
        "Parsing completed. Valid: %d, Invalid: %d",
        valid_count, invalid_count
    )

    print("\nINVOICE CSV PARSER")
    print("------------------")
    print("Valid invoices:", valid_count)
    print("Invalid invoices:", invalid_count)
    print("Output file:", OUTPUT_FILE)
    print("Log file:", LOG_FILE)


if __name__ == "__main__":
    main()
