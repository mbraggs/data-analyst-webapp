"""
Module: Change Date Format
Description: Convert date columns to different formats
"""

import pandas as pd
from typing import Tuple, Dict, Any


def convert_dates(
    df: pd.DataFrame,
    column_name: str,
    current_format: str,
    target_format: str
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Convert date column from one format to another.

    Args:
        df: Input DataFrame
        column_name: Name of the date column
        current_format: Current date format (e.g., '%m/%d/%Y')
        target_format: Target date format (e.g., '%Y-%m-%d')

    Returns:
        Tuple of (modified_df, metadata_dict)

    Raises:
        ValueError: If column not found or conversion fails
    """
    if column_name not in df.columns:
        raise ValueError(f"Column '{column_name}' not found")

    result_df = df.copy()

    try:
        # Parse dates with current format
        result_df[column_name] = pd.to_datetime(
            result_df[column_name],
            format=current_format,
            errors='coerce'
        )

        # Convert to target format
        result_df[column_name] = result_df[column_name].dt.strftime(target_format)

        # Count successful conversions
        null_count = result_df[column_name].isna().sum()
        affected_rows = len(result_df) - null_count

        metadata = {
            "affected_rows": int(affected_rows),
            "failed_conversions": int(null_count),
            "column": column_name,
            "target_format": target_format,
        }

        return result_df, metadata

    except Exception as e:
        raise ValueError(f"Error converting dates: {str(e)}")
