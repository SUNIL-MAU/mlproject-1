# 🚀 Quick Start Guide: Processing New CSV Data

This is a condensed guide for quickly processing new raw CSV data. For detailed instructions, see [DATA_INGESTION_CHECKLIST.md](DATA_INGESTION_CHECKLIST.md).

---

## ⚡ Quick Process (Same Schema)

If your new CSV has the **exact same columns** as the original:

```bash
# 1. Place your CSV file
cp your_new_data.csv notebook/data/stud.csv

# 2. (Optional) Validate the data
python scripts/validate_new_data.py notebook/data/stud.csv

# 3. Run the complete pipeline
python src/components/data_ingestion.py

# 4. Test the application
python app.py
# Then visit: http://127.0.0.1:5001/predictdata
```

**Done!** ✅

---

## 🔄 Standard Process (Any Schema)

### Step 1: Validate Data
```bash
python scripts/validate_new_data.py notebook/data/your_file.csv \
  --reference notebook/data/stud.csv \
  --target math_score
```

### Step 2: Update Code (if schema changed)
- Update `src/components/data_ingestion.py` - change CSV path if needed
- Update `src/components/data_transformation.py` - update column lists
- Update `src/pipeline/predict_pipeline.py` - update CustomData class if needed

### Step 3: Backup & Process
```bash
# Backup existing artifacts
mkdir -p artifacts_backup_$(date +%Y%m%d)
cp -r artifacts/* artifacts_backup_$(date +%Y%m%d)/

# Run pipeline
python src/components/data_ingestion.py
```

### Step 4: Test & Deploy
```bash
# Test Flask app
python app.py
```

---

## 📋 Full Checklist

For comprehensive step-by-step instructions with all details, troubleshooting, and best practices, see:

**[DATA_INGESTION_CHECKLIST.md](DATA_INGESTION_CHECKLIST.md)**

The full checklist includes:
- ✅ Detailed validation steps
- ✅ Code update instructions
- ✅ Testing procedures
- ✅ Troubleshooting guide
- ✅ Deployment checklist
- ✅ Version control best practices

---

## 🆘 Need Help?

1. **Check the full checklist**: [DATA_INGESTION_CHECKLIST.md](DATA_INGESTION_CHECKLIST.md)
2. **Review troubleshooting section** in the checklist
3. **Check logs**: Look in `logs/` directory for error details
4. **Validate your data**: Use `scripts/validate_new_data.py` to catch issues early

---

**Last Updated**: [Date]

