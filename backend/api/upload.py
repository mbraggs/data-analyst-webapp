"""
Upload API Router - File upload endpoints
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import os

from module import upload_file
from storage.session_manager import session_manager
from storage.file_manager import file_manager
from models.responses import UploadResponse, PreviewResponse, FileInfo


router = APIRouter()

# Max file size (50 MB)
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE_MB", 50)) * 1024 * 1024
ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


@router.post("/file", response_model=UploadResponse)
async def upload_file_endpoint(
    file: UploadFile = File(...)
):
    """
    Upload CSV or Excel file and create a new session.

    Returns:
        UploadResponse with session_id and file metadata
    """
    # Validate file extension
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    # Read file content
    file_content = await file.read()

    # Validate file size
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024)}MB"
        )

    try:
        # Save file to disk
        file_path = await file_manager.save_upload(file_content, file.filename)

        # Process upload and get DataFrame
        file_type = file_ext[1:]  # Remove the dot
        df, metadata = await upload_file.process_upload(file_path, file_type)

        # Create session
        session_id = session_manager.create_session(df, original_filename=file.filename)

        # Clean up uploaded file (we've loaded it into memory)
        await file_manager.delete_file(file_path)

        return UploadResponse(
            session_id=session_id,
            file_info=FileInfo(**metadata)
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/session/{session_id}/preview", response_model=PreviewResponse)
async def get_preview_endpoint(session_id: str, limit: int = 100):
    """
    Get preview of data in session.

    Args:
        session_id: Session identifier
        limit: Number of rows to return

    Returns:
        PreviewResponse with preview data
    """
    try:
        df = session_manager.get_dataframe(session_id)
        preview_data = upload_file.get_preview(df, n_rows=limit)

        return PreviewResponse(
            session_id=session_id,
            data=preview_data,
            row_count=len(df)
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
