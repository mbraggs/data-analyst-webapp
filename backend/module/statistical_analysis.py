"""
Module: Statistical Analysis
Description: Compute statistics and correlations
"""

import pandas as pd
from typing import Tuple, Dict, Any, List, Optional, Literal


def compute_stats(
    df: pd.DataFrame,
    columns: Optional[List[str]] = None
) -> Dict[str, Dict[str, Any]]:
    """
    Compute statistics for numeric columns.

    Args:
        df: Input DataFrame
        columns: Specific columns to analyze (None = all numeric columns)

    Returns:
        Dictionary of statistics per column

    Raises:
        ValueError: If no numeric columns found
    """
    if columns:
        # Validate columns exist
        missing = [col for col in columns if col not in df.columns]
        if missing:
            raise ValueError(f"Columns not found: {', '.join(missing)}")
        analysis_df = df[columns]
    else:
        # Select only numeric columns
        analysis_df = df.select_dtypes(include=['number'])

    if analysis_df.empty:
        raise ValueError("No numeric columns found for analysis")

    stats = {}

    for column in analysis_df.columns:
        col_data = analysis_df[column]

        stats[column] = {
            "count": int(col_data.count()),
            "mean": float(col_data.mean()) if not col_data.isna().all() else None,
            "median": float(col_data.median()) if not col_data.isna().all() else None,
            "std": float(col_data.std()) if not col_data.isna().all() else None,
            "min": float(col_data.min()) if not col_data.isna().all() else None,
            "max": float(col_data.max()) if not col_data.isna().all() else None,
            "q25": float(col_data.quantile(0.25)) if not col_data.isna().all() else None,
            "q50": float(col_data.quantile(0.50)) if not col_data.isna().all() else None,
            "q75": float(col_data.quantile(0.75)) if not col_data.isna().all() else None,
        }

    return stats


def compute_correlations(
    df: pd.DataFrame,
    columns: List[str],
    method: Literal['pearson', 'spearman'] = 'pearson'
) -> Dict[str, Dict[str, float]]:
    """
    Compute correlation matrix for specified columns.

    Args:
        df: Input DataFrame
        columns: Columns to include in correlation
        method: Correlation method ('pearson' or 'spearman')

    Returns:
        Correlation matrix as nested dictionary

    Raises:
        ValueError: If columns not found or not numeric
    """
    # Validate columns exist
    missing = [col for col in columns if col not in df.columns]
    if missing:
        raise ValueError(f"Columns not found: {', '.join(missing)}")

    # Select columns and ensure numeric
    analysis_df = df[columns].select_dtypes(include=['number'])

    if analysis_df.shape[1] < 2:
        raise ValueError("Need at least 2 numeric columns for correlation")

    # Compute correlation
    corr_matrix = analysis_df.corr(method=method)

    # Convert to nested dict
    result = {}
    for col1 in corr_matrix.columns:
        result[col1] = {}
        for col2 in corr_matrix.columns:
            result[col1][col2] = float(corr_matrix.loc[col1, col2])

    return result
