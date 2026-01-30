"""
Export API Router - Data export endpoints
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from datetime import datetime

from module import export_data
from storage.session_manager import session_manager
from models.requests import ExportRequest


router = APIRouter()


@router.get("/csv/{session_id}")
async def export_csv_endpoint(session_id: str):
    """
    Export data to CSV format.
    """
    try:
        df = session_manager.get_dataframe(session_id)
        csv_bytes = export_data.export_csv(df)

        # Get original filename or use timestamp
        session_info = session_manager.get_session_metadata(session_id)
        original_name = session_info['metadata'].get('original_filename', 'data')
        filename = f"{original_name.rsplit('.', 1)[0]}_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        return Response(
            content=csv_bytes,
            media_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'}
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/excel/{session_id}")
async def export_excel_endpoint(session_id: str, sheet_name: str = 'Sheet1'):
    """
    Export data to Excel format.
    """
    try:
        df = session_manager.get_dataframe(session_id)
        excel_bytes = export_data.export_excel(df, sheet_name)

        # Get original filename or use timestamp
        session_info = session_manager.get_session_metadata(session_id)
        original_name = session_info['metadata'].get('original_filename', 'data')
        filename = f"{original_name.rsplit('.', 1)[0]}_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

        return Response(
            content=excel_bytes,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'}
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/json")
async def export_json_endpoint(request: ExportRequest):
    """
    Export data to JSON format.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        json_str = export_data.export_json(df, request.orient)

        return Response(
            content=json_str,
            media_type="application/json",
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
