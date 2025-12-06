# Scripts Directory

This directory contains utility scripts to help with the ML pipeline workflow.

## Available Scripts

### `validate_new_data.py`

A data validation script that helps you check new CSV data before processing it through the ML pipeline.

#### Usage

**Basic validation:**
```bash
python scripts/validate_new_data.py notebook/data/your_file.csv
```

**With schema comparison:**
```bash
python scripts/validate_new_data.py notebook/data/your_file.csv \
  --reference notebook/data/stud.csv \
  --target math_score
```

**With custom expected columns:**
```bash
python scripts/validate_new_data.py notebook/data/your_file.csv \
  --expected-cols gender race_ethnicity parental_level_of_education \
  --target math_score
```

#### What it checks:
- ✅ File existence and readability
- ✅ Column presence and names
- ✅ Missing values
- ✅ Duplicate rows
- ✅ Data types
- ✅ Target column presence
- ✅ Schema comparison with reference data

#### Output:
The script provides a detailed validation report including:
- Dataset information (rows, columns, data types)
- Errors (must be fixed before proceeding)
- Warnings (should be reviewed)
- Schema comparison results (if reference provided)

#### Exit Codes:
- `0`: Validation passed
- `1`: Validation failed (errors found)

---

## Adding New Scripts

When adding new utility scripts:
1. Follow Python best practices
2. Add docstrings and comments
3. Include command-line argument parsing if applicable
4. Update this README with usage instructions

