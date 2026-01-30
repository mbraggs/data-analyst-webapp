"""
Transform API Router - Data transformation endpoints
"""

from fastapi import APIRouter, HTTPException

from module import change_date_format, find_duplicates, add_calculated_column, filter_and_sort
from storage.session_manager import session_manager
from models.requests import (
    DateFormatRequest,
    DetectDuplicatesRequest,
    RemoveDuplicatesRequest,
    CalculatedColumnRequest,
    FilterSortRequest,
)
from models.responses import TransformResponse, DuplicatesDetectResponse


router = APIRouter()


@router.post("/date-format", response_model=TransformResponse)
async def change_date_format_endpoint(request: DateFormatRequest):
    """
    Convert date column format.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        result_df, metadata = change_date_format.convert_dates(
            df,
            request.column_name,
            request.current_format,
            request.target_format
        )
        session_manager.update_dataframe(
            request.session_id,
            result_df,
            "change_date_format",
            metadata
        )

        preview = result_df.head(10).to_dict(orient="records")

        return TransformResponse(
            success=True,
            session_id=request.session_id,
            affected_rows=metadata["affected_rows"],
            message=f"Converted {metadata['affected_rows']} dates to format {request.target_format}",
            preview=preview
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/duplicates/detect", response_model=DuplicatesDetectResponse)
async def detect_duplicates_endpoint(request: DetectDuplicatesRequest):
    """
    Detect duplicate rows.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        _, metadata = find_duplicates.detect_duplicates(df, request.subset)

        return DuplicatesDetectResponse(
            session_id=request.session_id,
            duplicate_count=metadata["duplicate_count"],
            total_rows=metadata["total_rows"],
            duplicate_indices=metadata["duplicate_indices"],
            preview=metadata["preview"]
        )

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/duplicates/remove", response_model=TransformResponse)
async def remove_duplicates_endpoint(request: RemoveDuplicatesRequest):
    """
    Remove duplicate rows.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        result_df, metadata = find_duplicates.remove_duplicates(
            df,
            request.keep,
            request.subset
        )
        session_manager.update_dataframe(
            request.session_id,
            result_df,
            "remove_duplicates",
            metadata
        )

        preview = result_df.head(10).to_dict(orient="records")

        return TransformResponse(
            success=True,
            session_id=request.session_id,
            affected_rows=metadata["affected_rows"],
            message=f"Removed {metadata['removed_count']} duplicate rows",
            preview=preview
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/calculated-column", response_model=TransformResponse)
async def add_calculated_column_endpoint(request: CalculatedColumnRequest):
    """
    Add a calculated column using a formula.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        result_df, metadata = add_calculated_column.add_column(
            df,
            request.new_column_name,
            request.formula,
            request.formula_type
        )
        session_manager.update_dataframe(
            request.session_id,
            result_df,
            "add_calculated_column",
            metadata
        )

        preview = result_df.head(10).to_dict(orient="records")

        return TransformResponse(
            success=True,
            session_id=request.session_id,
            affected_rows=metadata["affected_rows"],
            message=f"Added column '{request.new_column_name}'",
            preview=preview
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/filter-sort", response_model=TransformResponse)
async def filter_sort_endpoint(request: FilterSortRequest):
    """
    Apply filters and sorting to data.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)

        # Convert Pydantic models to dicts
        filters_dict = [f.dict() for f in request.filters] if request.filters else None
        sort_dict = [s.dict() for s in request.sort_by] if request.sort_by else None

        result_df, metadata = filter_and_sort.apply_operations(
            df,
            filters_dict,
            sort_dict
        )
        session_manager.update_dataframe(
            request.session_id,
            result_df,
            "filter_sort",
            metadata
        )

        preview = result_df.head(10).to_dict(orient="records")

        return TransformResponse(
            success=True,
            session_id=request.session_id,
            affected_rows=metadata["affected_rows"],
            message=f"Filtered to {metadata['filtered_row_count']} rows",
            preview=preview
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
