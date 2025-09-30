from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.analysis_service import AnalysisService
from app.utils.logs_utils import app_logger
import tempfile
import os

router = APIRouter()
analysis_service = AnalysisService()

@router.post("/analyze-feedback/")
async def analyze_feedback_csv(file: UploadFile = File(...)):
    app_logger.info(f"CSV analysis requested for file: {file.filename}")
    if not file.filename.endswith('.csv'):
        app_logger.warning(f"Invalid file type uploaded: {file.filename}")
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")
    
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix='.csv') as temp_file:
        content = await file.read()
        temp_file.write(content)
        temp_file_path = temp_file.name
    
    try:
        # Analyze the CSV file
        analysis_result = analysis_service.analyze_feedback_csv(temp_file_path)
        app_logger.info(f"CSV analysis completed for {file.filename}")
        return analysis_result
    except Exception as e:
        app_logger.error(f"CSV analysis failed for {file.filename}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
    finally:
        # Clean up temporary file
        os.unlink(temp_file_path)