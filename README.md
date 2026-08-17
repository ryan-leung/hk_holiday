# Hong Kong Holidays

A Python project that generates Hong Kong public holiday CSV files from 2000 to 2027, including all weekends (Saturday and Sunday).

## Structure

```
hk_holiday/
├── src/              # Source code
│   ├── __init__.py
│   └── generate_hk_holidays.py
├── data/             # Generated CSV files (2000-2027 + merged)
├── tests/            # Tests
├── docs/             # Documentation
└── README.md
```

## Usage

Run the script to generate all CSV files:

```bash
cd src
python generate_hk_holidays.py
```

To generate CSV files **and** create a merged `all_holidays.csv`:

```bash
python generate_hk_holidays.py --merge
# or
python generate_hk_holidays.py -m
```

To **only** merge existing CSV files into `all_holidays.csv` (without regenerating):

```bash
python generate_hk_holidays.py --merge-only
```

Or run from the project root:

```bash
python -m src.generate_hk_holidays
python -m src.generate_hk_holidays --merge
```

## Output

Each CSV file contains two columns:
- `date` - The date in YYYY-MM-DD format
- `notes` - Holiday name or day name (Saturday/Sunday)

Generated files are saved in the `data/` directory:
- Individual year files: `2000.csv`, `2001.csv`, ..., `2027.csv`
- Merged file: `all_holidays.csv` (3322+ entries, sorted chronologically)

## Data Sources

Holiday data is based on official Hong Kong government holiday schedules from 2000-2027.
