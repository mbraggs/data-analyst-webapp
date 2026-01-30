"""
Module: Find Duplicates
Description: Detect and remove duplicate rows
"""

import pandas as pd
from typing import Tuple, Dict, Any, List, Optional, Literal


def detect_duplicates(
    df: pd.DataFrame,
    subset: Optional[List[str]] = None
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Detect duplicate rows in DataFrame.

    Args:
        df: Input DataFrame
        subset: Columns to check for duplicates (None = all columns)

    Returns:
        Tuple of (original_df, metadata_dict with duplicate info)
    """
    # Find duplicates
    duplicated_mask = df.duplicated(subset=subset, keep=False)
    duplicate_rows = df[duplicated_mask]

    metadata = {
        "duplicate_count": int(duplicated_mask.sum()),
        "total_rows": len(df),
        "duplicate_indices": duplicate_rows.index.tolist()[:100],  # First 100
        "preview": duplicate_rows.head(10).to_dict(orient="records"),
    }

    return df, metadata


def remove_duplicates(
    df: pd.DataFrame,
    keep: Literal['first', 'last', 'none'] = 'first',
    subset: Optional[List[str]] = None
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Remove duplicate rows from DataFrame.

    Args:
        df: Input DataFrame
        keep: Which duplicates to keep ('first', 'last', or 'none')
        subset: Columns to check for duplicates (None = all columns)

    Returns:
        Tuple of (modified_df, metadata_dict)
    """
    original_count = len(df)

    # Convert 'none' to False for pandas
    keep_param = False if keep == 'none' else keep

    result_df = df.drop_duplicates(subset=subset, keep=keep_param)
    removed_count = original_count - len(result_df)

    metadata = {
        "removed_count": int(removed_count),
        "original_row_count": original_count,
        "new_row_count": len(result_df),
        "affected_rows": int(removed_count),
    }

    return result_df, metadata
