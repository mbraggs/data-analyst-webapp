"""
Response models for API endpoints
"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class FileInfo(BaseModel):
    columns: List[str]
    dtypes: Dict[str, str]
    row_count: int
    column_count: int
    preview: List[Dict[str, Any]]


class UploadResponse(BaseModel):
    session_id: str
    file_info: FileInfo


class PreviewResponse(BaseModel):
    session_id: str
    data: List[Dict[str, Any]]
    row_count: int


class TransformResponse(BaseModel):
    success: bool
    session_id: str
    affected_rows: int
    message: str
    preview: Optional[List[Dict[str, Any]]] = None


class DuplicatesDetectResponse(BaseModel):
    session_id: str
    duplicate_count: int
    total_rows: int
    duplicate_indices: List[int]
    preview: List[Dict[str, Any]]


class StatisticsResponse(BaseModel):
    session_id: str
    stats: Dict[str, Dict[str, Any]]


class CorrelationResponse(BaseModel):
    session_id: str
    correlation_matrix: Dict[str, Dict[str, float]]


class VisualizeResponse(BaseModel):
    session_id: str
    plotly_json: str
    chart_type: str


class SessionInfo(BaseModel):
    session_id: str
    created_at: str
    last_accessed: str
    metadata: Dict[str, Any]
    operation_count: int
    operations: List[Dict[str, Any]]
