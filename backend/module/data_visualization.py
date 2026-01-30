"""
Module: Data Visualization
Description: Generate interactive charts using Plotly
"""

import pandas as pd
import plotly.express as px
from typing import Optional, Dict, Any, Literal


def generate_chart(
    df: pd.DataFrame,
    chart_type: Literal['bar', 'line', 'pie', 'scatter'],
    x_column: str,
    y_column: Optional[str] = None,
    config: Optional[Dict[str, Any]] = None
) -> str:
    """
    Generate Plotly chart specification.

    Args:
        df: Input DataFrame
        chart_type: Type of chart to generate
        x_column: Column for x-axis
        y_column: Column for y-axis (required for bar/line/scatter)
        config: Additional Plotly configuration

    Returns:
        Plotly chart JSON string

    Raises:
        ValueError: If columns not found or chart type unsupported
    """
    if x_column not in df.columns:
        raise ValueError(f"Column '{x_column}' not found")

    if y_column and y_column not in df.columns:
        raise ValueError(f"Column '{y_column}' not found")

    config = config or {}

    try:
        if chart_type == 'bar':
            if not y_column:
                raise ValueError("y_column required for bar chart")
            fig = px.bar(df, x=x_column, y=y_column, **config)

        elif chart_type == 'line':
            if not y_column:
                raise ValueError("y_column required for line chart")
            fig = px.line(df, x=x_column, y=y_column, **config)

        elif chart_type == 'scatter':
            if not y_column:
                raise ValueError("y_column required for scatter plot")
            fig = px.scatter(df, x=x_column, y=y_column, **config)

        elif chart_type == 'pie':
            if not y_column:
                raise ValueError("y_column required for pie chart (values)")
            fig = px.pie(df, names=x_column, values=y_column, **config)

        else:
            raise ValueError(f"Unsupported chart type: {chart_type}")

        # Convert to JSON
        return fig.to_json()

    except Exception as e:
        raise ValueError(f"Error generating chart: {str(e)}")
