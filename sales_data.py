import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / 'input'/'sales_data.csv'
OUTPUT_FILE = BASE_DIR / 'out'/'csv'/'sales_summary.csv'


def load_rows(input_file):

    rows = []
    prices_per_sqft = []

    with open(input_file, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                price = float(row['price'])
                sqft = float(row['sq__ft'])

                if sqft <= 0:
                    continue

                price_per_sqft = price / sqft
                row['_price_per_sqft'] = price_per_sqft

                rows.append(row)
                prices_per_sqft.append(price_per_sqft)
            except (ValueError, KeyError):
                continue
        return rows, prices_per_sqft


def write_summary(rows, avg_price_per_sqft, output_file):
    filtered_rows = [
        row for row in rows if row['_price_per_sqft'] < avg_price_per_sqft]

    for row in filtered_rows:
        del row['_price_per_sqft']

    if not filtered_rows:
        print('No rows with price per square foot below average.')
        return

    fieldnames = filtered_rows[0].keys()

    with open(output_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(filtered_rows)

    print(f'Wrote {len(filtered_rows)} rows to {output_file}')


def main():
    rows, prices_per_sqft = load_rows(INPUT_FILE)
    print(f'Total valid rows processed: {len(rows)}')

    if not prices_per_sqft:
        print('No valid price per square foot data found.')
        return

    average_price_per_sqft = sum(prices_per_sqft) / len(prices_per_sqft)

    print(f'Average price per square foot: ${average_price_per_sqft:.2f}')
    print(f'Writing summary to {OUTPUT_FILE}')
    write_summary(rows, average_price_per_sqft, OUTPUT_FILE)


if __name__ == '__main__':
    main()
