"""
Module: Filter and Sort
Description: Filter rows and sort data
"""

import pandas as pd
from typing import Tuple, Dict, Any, List, Optional


def apply_operations(
    df: pd.DataFrame,
    filters: Optional[List[Dict[str, str]]] = None,
    sort_by: Optional[List[Dict[str, Any]]] = None
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Apply filtering and sorting operations to DataFrame.

    Args:
        df: Input DataFrame
        filters: List of filter conditions
            Each filter: {column: str, operator: str, value: str}
        sort_by: List of sort specifications
            Each sort: {column: str, ascending: bool}

    Returns:
        Tuple of (modified_df, metadata_dict)

    Raises:
        ValueError: If filters or sorts are invalid
    """
    result_df = df.copy()
    original_count = len(df)

    # Apply filters
    if filters:
        for filter_cond in filters:
            column = filter_cond['column']
            operator = filter_cond['operator']
            value = filter_cond['value']

            if column not in result_df.columns:
                raise ValueError(f"Column '{column}' not found")

            # Apply operator
            if operator == '==':
                result_df = result_df[result_df[column] == value]
            elif operator == '!=':
                result_df = result_df[result_df[column] != value]
            elif operator == '>':
                result_df = result_df[result_df[column] > float(value)]
            elif operator == '<':
                result_df = result_df[result_df[column] < float(value)]
            elif operator == '>=':
                result_df = result_df[result_df[column] >= float(value)]
            elif operator == '<=':
                result_df = result_df[result_df[column] <= float(value)]
            elif operator == 'contains':
                result_df = result_df[result_df[column].astype(str).str.contains(value, na=False)]
            elif operator == 'startswith':
                result_df = result_df[result_df[column].astype(str).str.startswith(value, na=False)]
            elif operator == 'endswith':
                result_df = result_df[result_df[column].astype(str).str.endswith(value, na=False)]
            else:
                raise ValueError(f"Unsupported operator: {operator}")

    # Apply sorting
    if sort_by:
        columns = [s['column'] for s in sort_by]
        ascending = [s.get('ascending', True) for s in sort_by]

        for col in columns:
            if col not in result_df.columns:
                raise ValueError(f"Column '{col}' not found")

        result_df = result_df.sort_values(by=columns, ascending=ascending)

    metadata = {
        "original_row_count": original_count,
        "filtered_row_count": len(result_df),
        "affected_rows": len(result_df),
        "rows_removed": original_count - len(result_df),
    }

    return result_df, metadata
