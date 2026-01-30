"""
Module: Add Calculated Column
Description: Create new columns with formulas/calculations
"""

import pandas as pd
from typing import Tuple, Dict, Any


def add_column(
    df: pd.DataFrame,
    new_column_name: str,
    formula: str,
    formula_type: str = "simple"
) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Add calculated column using formula.

    Args:
        df: Input DataFrame
        new_column_name: Name for the new column
        formula: Formula to evaluate
        formula_type: Type of formula ('simple' uses df.eval())

    Returns:
        Tuple of (modified_df, metadata_dict)

    Raises:
        ValueError: If formula is invalid or column exists
    """
    if new_column_name in df.columns:
        raise ValueError(f"Column '{new_column_name}' already exists")

    result_df = df.copy()

    try:
        if formula_type == "simple":
            # Use df.eval() for safe evaluation
            # Supports arithmetic, comparisons, column references
            result_df[new_column_name] = result_df.eval(formula)
        else:
            raise ValueError(f"Unsupported formula type: {formula_type}")

        metadata = {
            "column_added": new_column_name,
            "dtype": str(result_df[new_column_name].dtype),
            "sample_values": result_df[new_column_name].head(5).tolist(),
            "affected_rows": len(result_df),
        }

        return result_df, metadata

    except Exception as e:
        raise ValueError(f"Error evaluating formula: {str(e)}")
