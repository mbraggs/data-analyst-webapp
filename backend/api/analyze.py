"""
Analyze API Router - Analysis endpoints
"""

from fastapi import APIRouter, HTTPException

from module import statistical_analysis, data_visualization
from storage.session_manager import session_manager
from models.requests import StatisticsRequest, CorrelationRequest, VisualizeRequest
from models.responses import StatisticsResponse, CorrelationResponse, VisualizeResponse


router = APIRouter()


@router.post("/statistics", response_model=StatisticsResponse)
async def compute_statistics_endpoint(request: StatisticsRequest):
    """
    Compute statistics for numeric columns.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        stats = statistical_analysis.compute_stats(df, request.columns)

        return StatisticsResponse(
            session_id=request.session_id,
            stats=stats
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/correlations", response_model=CorrelationResponse)
async def compute_correlations_endpoint(request: CorrelationRequest):
    """
    Compute correlation matrix.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        correlation_matrix = statistical_analysis.compute_correlations(
            df,
            request.columns,
            request.method
        )

        return CorrelationResponse(
            session_id=request.session_id,
            correlation_matrix=correlation_matrix
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/visualize", response_model=VisualizeResponse)
async def visualize_endpoint(request: VisualizeRequest):
    """
    Generate a chart visualization.
    """
    try:
        df = session_manager.get_dataframe(request.session_id)
        plotly_json = data_visualization.generate_chart(
            df,
            request.chart_type,
            request.x_column,
            request.y_column,
            request.config
        )

        return VisualizeResponse(
            session_id=request.session_id,
            plotly_json=plotly_json,
            chart_type=request.chart_type
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
