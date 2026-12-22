"""Standalone entry point for Week 3 feature engineering and chronological splitting.
It delegates to the documented pipeline, which saves train/validation/test and
open-invoice scoring partitions. Run from project root.
"""
from pathlib import Path
import argparse
from week3_feature_engineering import run_pipeline

parser = argparse.ArgumentParser()
parser.add_argument('--input', default='data/raw/week1_cleaned_invoices.csv')
parser.add_argument('--output-dir', default='data/processed')
args = parser.parse_args()
summary, checks = run_pipeline(args.input, args.output_dir)
print('Chronological split completed.')
for item in summary['split_counts']:
    print(f"{item['split']}: {item['rows']:,} rows ({item['invoice_date_min']} to {item['invoice_date_max']})")
print('Leakage/chronology checks:', checks['leakage_targets_excluded_from_feature_list'], checks['train_max_before_validation_min'], checks['validation_max_before_test_min'])
