#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 19 17:20:47 2024

@author: azlannisar
"""

import pandas as pd
import os
import argparse
# Get input CSV file and output directory from environment variables
parser = argparse.ArgumentParser()
parser.add_argument("input_csv", help="input csv path")
parser.add_argument("output_dir", help="output directory path")
args = parser.parse_args()

print(f"[INFO] Input CSV: {args.input_csv}")
print(f"[INFO] Output directory: {args.output_dir}")


input_csv = args.input_csv
output_dir = args.output_dir

# Read the input CSV file
data = pd.read_csv(input_csv)

# Add a column called 'Bed_path' and populate it with values
data['Bam_data'] = data['pod5_path']
data['Bed_data'] = output_dir + '/' + data['File_name'] + '.bed'

input_base = os.path.splitext(os.path.basename(input_csv))[0]
updated_csv = os.path.join(output_dir, f"{input_base}_updated.csv")

os.makedirs(output_dir, exist_ok=True)

data = data[
    [
        "File_name",
        "Reference_path",
        "pod5_path",
        "Bam_data",
        "Bed_data"
    ]
]

data.to_csv(updated_csv, index=False)
