
import csv
import os
import sys
from pathlib import Path

EXPECTED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]

INPUT_FILE = Path(
    os.getenv("INPUT_FILE", "data/working/working-output.csv")
)


def validate_csv(file_path):
    if not file_path.exists():
        print(f"FAIL: Input file not found: {file_path}")
        return 1

    if file_path.stat().st_size == 0:
        print("FAIL: CSV file is empty.")
        return 1

    try:
        with file_path.open(
            "r", newline="", encoding="utf-8-sig"
        ) as csv_file:
            reader = csv.DictReader(csv_file)

            if reader.fieldnames != EXPECTED_COLUMNS:
                print("FAIL: CSV headers do not match expected columns.")
                return 1

            count = 0

            for row_number, row in enumerate(reader, start=2):
                count += 1

                for column in EXPECTED_COLUMNS:
                    if row[column] is None or not row[column].strip():
                        print(
                            f"FAIL: Missing value in "
                            f"{column}, row {row_number}."
                        )
                        return 1

                try:
                    duration = int(row["duration_seconds"])
                except ValueError:
                    print(
                        f"FAIL: duration_seconds must be an integer "
                        f"in row {row_number}."
                    )
                    return 1

                if duration < 0:
                    print(
                        f"FAIL: duration_seconds cannot be negative "
                        f"in row {row_number}."
                    )
                    return 1

        if count == 0:
            print("FAIL: CSV contains headers but no records.")
            return 1

        print("PASS: CSV validation successful.")
        print(f"Records validated: {count}")
        return 0

    except (OSError, UnicodeError, csv.Error) as error:
        print(f"FAIL: Unable to read CSV: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(validate_csv(INPUT_FILE))
