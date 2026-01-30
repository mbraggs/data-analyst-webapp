"""
Request models for API endpoints
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Literal


# Transform requests
class DateFormatRequest(BaseModel):
    session_id: str
    column_name: str
    current_format: str
    target_format: str


class DetectDuplicatesRequest(BaseModel):
    session_id: str
    subset: Optional[List[str]] = None


class RemoveDuplicatesRequest(BaseModel):
    session_id: str
    keep: Literal['first', 'last', 'none'] = 'first'
    subset: Optional[List[str]] = None


class CalculatedColumnRequest(BaseModel):
    session_id: str
    new_column_name: str
    formula: str
    formula_type: Literal['simple'] = 'simple'


class FilterCondition(BaseModel):
    column: str
    operator: Literal['==', '!=', '>', '<', '>=', '<=', 'contains', 'startswith', 'endswith']
    value: str


class SortColumn(BaseModel):
    column: str
    ascending: bool = True


class FilterSortRequest(BaseModel):
    session_id: str
    filters: Optional[List[FilterCondition]] = None
    sort_by: Optional[List[SortColumn]] = None


# Analysis requests
class StatisticsRequest(BaseModel):
    session_id: str
    columns: Optional[List[str]] = None


class CorrelationRequest(BaseModel):
    session_id: str
    columns: List[str]
    method: Literal['pearson', 'spearman'] = 'pearson'


class VisualizeRequest(BaseModel):
    session_id: str
    chart_type: Literal['bar', 'line', 'pie', 'scatter']
    x_column: str
    y_column: Optional[str] = None
    config: Optional[dict] = None


# Export requests
class ExportRequest(BaseModel):
    session_id: str
    orient: Optional[Literal['records', 'split', 'index']] = 'records'
    sheet_name: Optional[str] = 'Sheet1'
