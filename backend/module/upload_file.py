"""
Module: File Upload
Description: Handle file uploads and schema detection
"""

import pandas as pd
from pathlib import Path
from typing import Tuple, Dict, Any, List


async def process_upload(file_path: Path, file_type: str) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Load CSV/Excel file and detect schema.

    Args:
        file_path: Path to uploaded file
        file_type: File extension (csv, xlsx, xls)

    Returns:
        Tuple of (DataFrame, metadata_dict)

    Raises:
        ValueError: If file type unsupported or file cannot be read
    """
    try:
        # Read file based on type
        if file_type == "csv":
            df = pd.read_csv(file_path)
        elif file_type in ["xlsx", "xls"]:
            df = pd.read_excel(file_path, engine="openpyxl" if file_type == "xlsx" else None)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")

        # Generate metadata
        metadata = {
            "columns": list(df.columns),
            "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
            "row_count": len(df),
            "column_count": len(df.columns),
            "preview": df.head(10).to_dict(orient="records"),
        }

        return df, metadata

    except Exception as e:
        raise ValueError(f"Error reading file: {str(e)}")


def get_preview(df: pd.DataFrame, n_rows: int = 100) -> List[Dict[str, Any]]:
    """
    Get preview of DataFrame as list of records.

    Args:
        df: DataFrame to preview
        n_rows: Number of rows to return

    Returns:
        List of row dictionaries
    """
    return df.head(n_rows).to_dict(orient="records")
