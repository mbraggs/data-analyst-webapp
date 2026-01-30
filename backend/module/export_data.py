"""
Module: Export Data
Description: Export data to various formats (CSV, Excel, JSON)
"""

import pandas as pd
from io import BytesIO, StringIO
from typing import Literal


def export_csv(df: pd.DataFrame) -> bytes:
    """
    Export DataFrame to CSV format.

    Args:
        df: DataFrame to export

    Returns:
        CSV bytes
    """
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    return csv_buffer.getvalue().encode('utf-8')


def export_excel(df: pd.DataFrame, sheet_name: str = 'Sheet1') -> bytes:
    """
    Export DataFrame to Excel format.

    Args:
        df: DataFrame to export
        sheet_name: Name of the Excel sheet

    Returns:
        Excel bytes
    """
    excel_buffer = BytesIO()
    with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    excel_buffer.seek(0)
    return excel_buffer.getvalue()


def export_json(df: pd.DataFrame, orient: Literal['records', 'split', 'index'] = 'records') -> str:
    """
    Export DataFrame to JSON format.

    Args:
        df: DataFrame to export
        orient: JSON orientation

    Returns:
        JSON string
    """
    return df.to_json(orient=orient, date_format='iso')
