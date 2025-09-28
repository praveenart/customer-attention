#!/usr/bin/env python3
"""
Convert parquet files to CSV format while preserving the fold structure.

This script converts all parquet files in the client_split directory
from parquet format to CSV format, maintaining the same directory structure.
"""

import pandas as pd
import os
import glob
from pathlib import Path

def convert_parquet_to_csv(input_dir, output_dir):
    """
    Convert all parquet files in input_dir to CSV files in output_dir.
    
    Args:
        input_dir (str): Path to the directory containing parquet files
        output_dir (str): Path to the directory where CSV files will be saved
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Find all parquet files recursively
    parquet_files = glob.glob(os.path.join(input_dir, "**", "*.parquet"), recursive=True)
    
    if not parquet_files:
        print(f"No parquet files found in {input_dir}")
        return
    
    print(f"Found {len(parquet_files)} parquet files to convert")
    
    for parquet_file in parquet_files:
        try:
            # Read parquet file
            df = pd.read_parquet(parquet_file)
            
            # Create corresponding CSV file path
            relative_path = os.path.relpath(parquet_file, input_dir)
            csv_path = os.path.join(output_dir, relative_path.replace('.parquet', '.csv'))
            
            # Create directory for CSV file if it doesn't exist
            os.makedirs(os.path.dirname(csv_path), exist_ok=True)
            
            # Save as CSV
            df.to_csv(csv_path, index=False)
            
            print(f"Converted: {relative_path} -> {os.path.relpath(csv_path, output_dir)}")
            print(f"  Shape: {df.shape}, Memory: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
            
        except Exception as e:
            print(f"Error converting {parquet_file}: {e}")

def main():
    """Main function to convert parquet files to CSV."""
    # Define paths
    input_dir = "client_split"
    output_dir = "../processed/client_split_csv"
    
    print("Starting parquet to CSV conversion...")
    print(f"Input directory: {input_dir}")
    print(f"Output directory: {output_dir}")
    print("-" * 50)
    
    # Convert files
    convert_parquet_to_csv(input_dir, output_dir)
    
    print("-" * 50)
    print("Conversion completed!")
    
    # Summary
    csv_files = glob.glob(os.path.join(output_dir, "**", "*.csv"), recursive=True)
    print(f"Total CSV files created: {len(csv_files)}")

if __name__ == "__main__":
    main()