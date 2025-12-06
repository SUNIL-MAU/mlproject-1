"""
Data Validation Script
This script helps validate new CSV data before processing it through the ML pipeline.
Run this script before running data ingestion to catch issues early.
"""

import os
import sys
import pandas as pd
from pathlib import Path

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def validate_csv_data(csv_path, expected_columns=None, target_column=None):
    """
    Validate a CSV file for ML pipeline compatibility.
    
    Args:
        csv_path: Path to the CSV file
        expected_columns: List of expected column names (optional)
        target_column: Name of target column (optional)
    
    Returns:
        dict: Validation results
    """
    results = {
        'valid': True,
        'errors': [],
        'warnings': [],
        'info': {}
    }
    
    try:
        # Check if file exists
        if not os.path.exists(csv_path):
            results['valid'] = False
            results['errors'].append(f"File not found: {csv_path}")
            return results
        
        # Load CSV
        print(f"📂 Loading CSV: {csv_path}")
        df = pd.read_csv(csv_path)
        
        # Basic info
        results['info']['total_rows'] = len(df)
        results['info']['total_columns'] = len(df.columns)
        results['info']['columns'] = list(df.columns)
        
        print(f"✅ Loaded {len(df)} rows and {len(df.columns)} columns")
        
        # Check for expected columns
        if expected_columns:
            missing_cols = set(expected_columns) - set(df.columns)
            extra_cols = set(df.columns) - set(expected_columns)
            
            if missing_cols:
                results['valid'] = False
                results['errors'].append(f"Missing columns: {list(missing_cols)}")
            
            if extra_cols:
                results['warnings'].append(f"Extra columns found: {list(extra_cols)}")
        
        # Check target column
        if target_column:
            if target_column not in df.columns:
                results['valid'] = False
                results['errors'].append(f"Target column '{target_column}' not found")
            else:
                # Check target column for issues
                target_missing = df[target_column].isna().sum()
                if target_missing > 0:
                    results['warnings'].append(
                        f"Target column has {target_missing} missing values ({target_missing/len(df)*100:.2f}%)"
                    )
        
        # Check for missing values
        missing_data = df.isna().sum()
        if missing_data.sum() > 0:
            cols_with_missing = missing_data[missing_data > 0]
            results['info']['missing_values'] = cols_with_missing.to_dict()
            results['warnings'].append(
                f"Found missing values in {len(cols_with_missing)} columns"
            )
        
        # Check for duplicates
        duplicates = df.duplicated().sum()
        if duplicates > 0:
            results['warnings'].append(f"Found {duplicates} duplicate rows")
        
        # Check data types
        results['info']['dtypes'] = df.dtypes.to_dict()
        
        # Check for empty dataframe
        if len(df) == 0:
            results['valid'] = False
            results['errors'].append("DataFrame is empty")
        
        return results
        
    except Exception as e:
        results['valid'] = False
        results['errors'].append(f"Error reading CSV: {str(e)}")
        return results


def compare_schemas(csv_path1, csv_path2):
    """
    Compare schemas of two CSV files.
    
    Args:
        csv_path1: Path to first CSV (reference)
        csv_path2: Path to second CSV (new data)
    
    Returns:
        dict: Comparison results
    """
    comparison = {
        'match': True,
        'differences': []
    }
    
    try:
        df1 = pd.read_csv(csv_path1)
        df2 = pd.read_csv(csv_path2)
        
        cols1 = set(df1.columns)
        cols2 = set(df2.columns)
        
        # Column differences
        missing_in_df2 = cols1 - cols2
        extra_in_df2 = cols2 - cols1
        
        if missing_in_df2:
            comparison['match'] = False
            comparison['differences'].append(f"Columns in reference but not in new data: {list(missing_in_df2)}")
        
        if extra_in_df2:
            comparison['match'] = False
            comparison['differences'].append(f"Columns in new data but not in reference: {list(extra_in_df2)}")
        
        # Data type differences for common columns
        common_cols = cols1 & cols2
        for col in common_cols:
            if df1[col].dtype != df2[col].dtype:
                comparison['match'] = False
                comparison['differences'].append(
                    f"Column '{col}': type mismatch ({df1[col].dtype} vs {df2[col].dtype})"
                )
        
        return comparison
        
    except Exception as e:
        comparison['match'] = False
        comparison['differences'].append(f"Error comparing schemas: {str(e)}")
        return comparison


def print_validation_report(results):
    """Print a formatted validation report."""
    print("\n" + "="*60)
    print("📊 DATA VALIDATION REPORT")
    print("="*60)
    
    # Info
    print("\n📋 Dataset Information:")
    for key, value in results['info'].items():
        if key == 'columns':
            print(f"  {key}: {len(value)} columns")
            print(f"    {', '.join(value)}")
        elif key == 'dtypes':
            print(f"  {key}:")
            for col, dtype in value.items():
                print(f"    {col}: {dtype}")
        elif key == 'missing_values':
            print(f"  {key}:")
            for col, count in value.items():
                print(f"    {col}: {count} missing")
        else:
            print(f"  {key}: {value}")
    
    # Errors
    if results['errors']:
        print("\n❌ ERRORS:")
        for error in results['errors']:
            print(f"  • {error}")
    
    # Warnings
    if results['warnings']:
        print("\n⚠️  WARNINGS:")
        for warning in results['warnings']:
            print(f"  • {warning}")
    
    # Final status
    print("\n" + "="*60)
    if results['valid']:
        print("✅ VALIDATION PASSED - Data is ready for processing")
    else:
        print("❌ VALIDATION FAILED - Please fix errors before proceeding")
    print("="*60 + "\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Validate CSV data for ML pipeline')
    parser.add_argument('csv_path', type=str, help='Path to CSV file to validate')
    parser.add_argument('--reference', type=str, help='Path to reference CSV for schema comparison')
    parser.add_argument('--target', type=str, help='Name of target column')
    parser.add_argument('--expected-cols', nargs='+', help='List of expected column names')
    
    args = parser.parse_args()
    
    # Expected columns for student performance dataset (default)
    if not args.expected_cols:
        args.expected_cols = [
            "gender", "race_ethnicity", "parental_level_of_education",
            "lunch", "test_preparation_course", "reading_score",
            "writing_score", "math_score"
        ]
    
    # Target column (default)
    if not args.target:
        args.target = "math_score"
    
    # Validate new data
    print(f"\n🔍 Validating: {args.csv_path}\n")
    results = validate_csv_data(
        args.csv_path,
        expected_columns=args.expected_cols,
        target_column=args.target
    )
    print_validation_report(results)
    
    # Compare with reference if provided
    if args.reference:
        print(f"\n🔍 Comparing with reference: {args.reference}\n")
        comparison = compare_schemas(args.reference, args.csv_path)
        
        print("="*60)
        print("📊 SCHEMA COMPARISON")
        print("="*60)
        
        if comparison['match']:
            print("✅ Schemas match!")
        else:
            print("❌ Schema differences found:")
            for diff in comparison['differences']:
                print(f"  • {diff}")
        print("="*60 + "\n")
    
    # Exit with error code if validation failed
    sys.exit(0 if results['valid'] else 1)

