#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File: json_to_tsv.py
Created: 2026-12-19 22:50:30
Purpose: Converts LOB JSON files to TSV event files

@author: Davide Raffaelli
"""

import argparse
from src.bfxapi.lob_data_converter import LobDataConverter


if __name__ == "__main__":
    help_str = "Convert LOB JSON files to TSV event files"
    parser = argparse.ArgumentParser(description=help_str)

    dflt_str  = "lob_data"
    help_str = f"Path where lob files are stored. Default: {dflt_str}"
    parser.add_argument("-l", "--lob_path", type=str, 
                        default=dflt_str, help=help_str
                        )

    dflt_str  = "data"
    help_str = f"Path where TSV event files are stored. Default {dflt_str}"
    parser.add_argument("-t", "--tsv_path", type=str, 
                        default=dflt_str, help=help_str
                        )
    
    args = parser.parse_args()

    lob_converter = LobDataConverter(lob_path=args.lob_path, tsv_path=args.subdirectory)
    lob_converter.convert_files()