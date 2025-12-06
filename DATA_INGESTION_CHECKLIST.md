# 📋 Step-by-Step Guide: Processing New Raw CSV Data

This checklist provides a systematic approach to integrate new raw CSV data into your ML pipeline while maintaining the same project structure.

---

## 🔍 **PHASE 1: Data Preparation & Validation**

### Step 1.1: Place New Data File
- [ ] Copy your new raw CSV file to the appropriate location
  - **Location**: `notebook/data/` directory
  - **Naming Convention**: Use descriptive name (e.g., `stud_new.csv`, `stud_v2.csv`)
  - **Note**: Keep original file name for reference

### Step 1.2: Initial Data Exploration
- [ ] Open the CSV file and perform basic checks:
  - [ ] Check total number of rows and columns
  - [ ] Identify the target variable (what you want to predict)
  - [ ] List all feature columns (input variables)
  - [ ] Check for missing values
  - [ ] Identify data types (numeric vs categorical)

### Step 1.3: Data Schema Validation
- [ ] **Compare with existing schema**:
  - [ ] Does the new data have the same columns as the original dataset?
  - [ ] Are column names exactly the same (case-sensitive)?
  - [ ] Are data types consistent?
  - [ ] Is the target variable present and named correctly?

### Step 1.4: Data Quality Checks
- [ ] Check for:
  - [ ] Duplicate rows
  - [ ] Outliers in numerical columns
  - [ ] Inconsistent categorical values (e.g., typos, extra spaces)
  - [ ] Missing values percentage per column
  - [ ] Data distribution changes (if updating existing dataset)

### Step 1.5: Automated Validation (Recommended)
- [ ] **Run validation script** to automatically check data:
  ```bash
  python scripts/validate_new_data.py notebook/data/YOUR_NEW_FILE.csv
  ```
- [ ] **Compare with existing schema** (if you have reference data):
  ```bash
  python scripts/validate_new_data.py notebook/data/YOUR_NEW_FILE.csv \
    --reference notebook/data/stud.csv \
    --target math_score
  ```
- [ ] Review validation report:
  - [ ] Fix any errors before proceeding
  - [ ] Address warnings if critical
  - [ ] Note any schema differences

---

## 🔧 **PHASE 2: Code Updates (If Schema Changed)**

### Step 2.1: Update Data Ingestion Path
**File**: `src/components/data_ingestion.py`

- [ ] **If using same file name**: No changes needed (already points to `notebook/data/stud.csv`)
- [ ] **If using different file name**: Update line 32:
  ```python
  # Change from:
  df=pd.read_csv(os.path.join('notebook', 'data', 'stud.csv'))
  # To:
  df=pd.read_csv(os.path.join('notebook', 'data', 'YOUR_NEW_FILE.csv'))
  ```

### Step 2.2: Update Data Transformation Configuration
**File**: `src/components/data_transformation.py`

- [ ] **Check numerical columns** (line 31):
  - [ ] Update `numerical_columns` list if new numerical features exist
  - [ ] Example: `numerical_columns = ["writing_score", "reading_score", "new_score"]`

- [ ] **Check categorical columns** (lines 32-38):
  - [ ] Update `categorical_columns` list if new categorical features exist
  - [ ] Ensure all categorical columns are included
  - [ ] Example: `categorical_columns = ["gender", "race_ethnicity", ..., "new_category"]`

- [ ] **Check target column** (line 88):
  - [ ] Verify `target_column_name` matches your target variable
  - [ ] Update if different: `target_column_name="your_target_column"`

### Step 2.3: Update Prediction Pipeline (If Schema Changed)
**File**: `src/pipeline/predict_pipeline.py`

- [ ] **Update CustomData class** (lines 34-55):
  - [ ] Add new parameters to `__init__` method if new features exist
  - [ ] Add corresponding instance variables
  - [ ] Update `get_data_as_data_frame()` method to include new features

- [ ] **Update Flask App** (if needed):
  **File**: `app.py`
  - [ ] Update form fields in `templates/home.html` if new features added
  - [ ] Update `CustomData` instantiation in `predict_datapoint()` function

---

## 🚀 **PHASE 3: Data Ingestion**

### Step 3.1: Backup Existing Artifacts (IMPORTANT!)
- [ ] Create backup of current artifacts:
  ```bash
  # Create backup directory
  mkdir -p artifacts_backup_$(date +%Y%m%d)
  
  # Copy existing artifacts
  cp -r artifacts/* artifacts_backup_$(date +%Y%m%d)/
  ```

### Step 3.2: Run Data Ingestion
- [ ] Execute data ingestion script:
  ```bash
  python src/components/data_ingestion.py
  ```

- [ ] **Verify outputs**:
  - [ ] Check that `artifacts/raw.csv` is created/updated
  - [ ] Check that `artifacts/train.csv` is created
  - [ ] Check that `artifacts/test.csv` is created
  - [ ] Verify train/test split ratio (default: 80/20)
  - [ ] Check log files in `logs/` directory for any errors

### Step 3.3: Validate Split Data
- [ ] Open `artifacts/train.csv` and verify:
  - [ ] Correct number of rows
  - [ ] All columns present
  - [ ] No unexpected data loss

- [ ] Open `artifacts/test.csv` and verify:
  - [ ] Correct number of rows
  - [ ] All columns present
  - [ ] No data leakage between train and test sets

---

## 🔄 **PHASE 4: Data Transformation**

### Step 4.1: Run Data Transformation
- [ ] The transformation is automatically called in the ingestion script
- [ ] **OR** run separately if needed:
  ```python
  from src.components.data_transformation import DataTransformation
  
  data_transformation = DataTransformation()
  train_arr, test_arr, preprocessor_path = data_transformation.initiate_data_transformation(
      'artifacts/train.csv', 
      'artifacts/test.csv'
  )
  ```

### Step 4.2: Verify Preprocessor
- [ ] Check that `artifacts/preprocessor.pkl` is created/updated
- [ ] Verify preprocessing pipeline handles:
  - [ ] Missing values (imputation)
  - [ ] Numerical scaling
  - [ ] Categorical encoding
- [ ] Check logs for any transformation warnings or errors

### Step 4.3: Validate Transformed Data
- [ ] Verify transformed arrays:
  - [ ] `train_arr` shape matches expectations
  - [ ] `test_arr` shape matches expectations
  - [ ] No NaN or infinite values in transformed data
  - [ ] Target variable is correctly separated

---

## 🤖 **PHASE 5: Model Training**

### Step 5.1: Run Model Training
- [ ] Execute model training:
  ```python
  from src.components.model_trainer import ModelTrainer
  
  model_trainer = ModelTrainer()
  best_model, r2_score = model_trainer.initiate_model_trainer(train_arr, test_arr)
  ```

- [ ] **OR** run the complete pipeline:
  ```bash
  python src/components/data_ingestion.py
  ```

### Step 5.2: Verify Model Training Results
- [ ] Check that `artifacts/model.pkl` is created/updated
- [ ] Review training logs:
  - [ ] Best model selected
  - [ ] R² score on test set
  - [ ] Model performance meets threshold (default: R² > 0.6)
- [ ] Check `catboost_info/` directory for CatBoost training logs (if CatBoost was selected)

### Step 5.3: Model Performance Validation
- [ ] **Evaluate model quality**:
  - [ ] R² score should be acceptable for your use case
  - [ ] Check for overfitting (train vs test performance gap)
  - [ ] Review model comparison report in logs
- [ ] **If performance is poor**:
  - [ ] Consider feature engineering
  - [ ] Check data quality issues
  - [ ] Review hyperparameter tuning options

---

## ✅ **PHASE 6: Testing & Validation**

### Step 6.1: Test Prediction Pipeline
- [ ] Test with sample data:
  ```python
  from src.pipeline.predict_pipeline import PredictPipeline, CustomData
  
  # Create sample data
  sample_data = CustomData(
      gender="female",
      race_ethnicity="group A",
      parental_level_of_education="bachelor's degree",
      lunch="standard",
      test_preparation_course="none",
      reading_score=72,
      writing_score=74
  )
  
  # Make prediction
  pipeline = PredictPipeline()
  prediction = pipeline.predict(sample_data.get_data_as_data_frame())
  print(f"Prediction: {prediction}")
  ```

### Step 6.2: Test Flask Application
- [ ] Start Flask app:
  ```bash
  python app.py
  ```
- [ ] Navigate to `http://127.0.0.1:5001/predictdata`
- [ ] Test prediction form:
  - [ ] Fill in all required fields
  - [ ] Submit prediction
  - [ ] Verify prediction result is displayed
  - [ ] Check for any errors in console

### Step 6.3: End-to-End Validation
- [ ] Test multiple predictions with different inputs
- [ ] Verify predictions are reasonable
- [ ] Check that preprocessing is applied correctly
- [ ] Ensure no errors occur during prediction

---

## 📊 **PHASE 7: Documentation & Version Control**

### Step 7.1: Update Documentation
- [ ] Update `README.md` if:
  - [ ] Data source changed
  - [ ] New features added
  - [ ] Model performance metrics updated
  - [ ] Usage instructions changed

### Step 7.2: Version Control
- [ ] **Commit changes**:
  ```bash
  git add .
  git commit -m "Update: Processed new raw data - [Date] - [Brief description]"
  git push origin main
  ```

- [ ] **Tag model version** (optional but recommended):
  ```bash
  git tag -a v1.1 -m "Model trained on new dataset - [Date]"
  git push origin v1.1
  ```

### Step 7.3: Create Model Registry Entry
- [ ] Document model version:
  - [ ] Dataset version/date
  - [ ] Model performance metrics (R² score)
  - [ ] Best model selected
  - [ ] Training date
  - [ ] Any notable changes from previous version

---

## 🔄 **PHASE 8: Deployment Checklist**

### Step 8.1: Pre-Deployment Checks
- [ ] All tests passed
- [ ] Model performance validated
- [ ] No errors in logs
- [ ] Artifacts are in correct location
- [ ] Dependencies are up to date (`requirements.txt`)

### Step 8.2: Production Deployment
- [ ] Backup production artifacts before deployment
- [ ] Deploy new model artifacts:
  - [ ] `artifacts/model.pkl`
  - [ ] `artifacts/preprocessor.pkl`
- [ ] Restart application/service
- [ ] Monitor application logs for errors

### Step 8.3: Post-Deployment Monitoring
- [ ] Monitor prediction accuracy
- [ ] Check for any runtime errors
- [ ] Monitor application performance
- [ ] Collect user feedback (if applicable)

---

## 🚨 **TROUBLESHOOTING GUIDE**

### Common Issues & Solutions

#### Issue 1: Column Mismatch Error
**Symptom**: `KeyError` or column not found
**Solution**:
- Verify column names match exactly (case-sensitive)
- Check for extra spaces in column names
- Update `data_transformation.py` with correct column names

#### Issue 2: Missing Values Error
**Symptom**: `ValueError` during transformation
**Solution**:
- Check data quality in raw CSV
- Verify imputation strategy in preprocessing pipeline
- Handle missing values before ingestion if needed

#### Issue 3: Model Performance Too Low
**Symptom**: R² score < 0.6 threshold
**Solution**:
- Review data quality
- Check for data leakage
- Consider feature engineering
- Adjust model hyperparameters
- Review train/test split

#### Issue 4: Prediction Errors
**Symptom**: Errors during prediction
**Solution**:
- Verify preprocessor and model are compatible
- Check input data format matches training data
- Ensure all required features are provided
- Check feature order matches training data

---

## 📝 **QUICK REFERENCE: File Locations**

| Component | File Path | Purpose |
|-----------|-----------|---------|
| Raw Data | `notebook/data/stud.csv` | Source CSV file |
| Data Ingestion | `src/components/data_ingestion.py` | Load and split data |
| Data Transformation | `src/components/data_transformation.py` | Preprocessing pipeline |
| Model Training | `src/components/model_trainer.py` | Train and select best model |
| Prediction Pipeline | `src/pipeline/predict_pipeline.py` | Make predictions |
| Flask App | `app.py` | Web application |
| Artifacts | `artifacts/` | Models and preprocessors |
| Logs | `logs/` | Training and execution logs |

---

## 🎯 **SUMMARY: Quick Start for Same Schema**

If your new CSV has the **exact same schema** as the original:

1. ✅ Place CSV in `notebook/data/stud.csv` (or update path in `data_ingestion.py`)
2. ✅ Run: `python src/components/data_ingestion.py`
3. ✅ Verify artifacts are created
4. ✅ Test: `python app.py` and make a prediction
5. ✅ Done!

---

## 📞 **Notes**

- Always backup existing artifacts before processing new data
- Keep a log of dataset versions and model performance
- Test thoroughly before deploying to production
- Monitor model performance over time
- Consider implementing automated data validation pipelines

---

---

## 🚀 **COMMAND REFERENCE: Quick Copy-Paste**

### Validation Commands
```bash
# Basic validation
python scripts/validate_new_data.py notebook/data/YOUR_FILE.csv

# Validation with schema comparison
python scripts/validate_new_data.py notebook/data/YOUR_FILE.csv \
  --reference notebook/data/stud.csv \
  --target math_score

# Custom expected columns
python scripts/validate_new_data.py notebook/data/YOUR_FILE.csv \
  --expected-cols col1 col2 col3 --target target_col
```

### Pipeline Execution Commands
```bash
# Complete pipeline (ingestion + transformation + training)
python src/components/data_ingestion.py

# Backup artifacts before processing new data
mkdir -p artifacts_backup_$(date +%Y%m%d) && \
cp -r artifacts/* artifacts_backup_$(date +%Y%m%d)/

# Run Flask app
python app.py
```

### Testing Commands
```bash
# Test prediction pipeline (Python)
python -c "
from src.pipeline.predict_pipeline import PredictPipeline, CustomData
data = CustomData(
    gender='female', race_ethnicity='group A',
    parental_level_of_education=\"bachelor's degree\",
    lunch='standard', test_preparation_course='none',
    reading_score=72, writing_score=74
)
pipeline = PredictPipeline()
print('Prediction:', pipeline.predict(data.get_data_as_data_frame())[0])
"
```

---

**Last Updated**: [Date]
**Maintained By**: [Your Name/Team]

