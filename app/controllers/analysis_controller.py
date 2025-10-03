from fastapi import APIRouter, UploadFile, File, HTTPException
<<<<<<< HEAD
from fastapi.responses import HTMLResponse
=======
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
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
<<<<<<< HEAD
        os.unlink(temp_file_path)

@router.post("/analyze-feedback-html/", response_class=HTMLResponse)
async def analyze_feedback_csv_html(file: UploadFile = File(...)):
    """Return analysis with embedded charts as HTML page"""
    app_logger.info(f"CSV analysis (HTML) requested for file: {file.filename}")
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix='.csv') as temp_file:
        content = await file.read()
        temp_file.write(content)
        temp_file_path = temp_file.name
    
    try:
        analysis_result = analysis_service.analyze_feedback_csv(temp_file_path)
        
        # Create HTML page with embedded charts
        charts_html = ""
        for chart_key, chart_html in analysis_result.get('charts', {}).items():
            title = chart_key.replace('_', ' ').title()
            charts_html += f'<div class="chart-container"><h3>{title}</h3>{chart_html}</div>'
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Feedback Analysis Results</title>
            <style>
                body {{ 
                    font-family: Arial, sans-serif; 
                    margin: 0; 
                    padding: 20px;
                    background-color: #f8f9fa;
                }}
                .container {{ 
                    max-width: 1400px; 
                    margin: 0 auto; 
                    background: white;
                    border-radius: 10px;
                    padding: 30px;
                }}
                .stats {{ 
                    background: #007bff;
                    color: white;
                    padding: 20px; 
                    border-radius: 10px; 
                    margin: 20px 0;
                }}
                .analysis {{
                    background: #f8f9fa;
                    padding: 25px;
                    border-radius: 10px;
                    margin: 20px 0;
                    border-left: 5px solid #28a745;
                }}
                .charts-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(600px, 1fr));
                    gap: 20px;
                    margin: 20px 0;
                }}
                .chart-container {{
                    background: white;
                    border-radius: 10px;
                    padding: 15px;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                    border: 1px solid #e9ecef;
                }}
                .chart-container h3 {{
                    color: #2c3e50;
                    margin-top: 0;
                    padding-bottom: 10px;
                    border-bottom: 2px solid #ecf0f1;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Comprehensive Feedback Analysis Report</h1>
                
                <div class="stats">
                    <h2>Summary Statistics</h2>
                    <p><strong>Total Records:</strong> {analysis_result['total_records']}</p>
                    <p><strong>Columns:</strong> {', '.join(analysis_result['columns'])}</p>
                </div>
                
                <div class="analysis">
                    <h2>AI Analysis</h2>
                    {analysis_result['analysis']}
                </div>
                
                <h2>Interactive Data Visualizations</h2>
                <div class="charts-grid">
                    {charts_html}
                </div>
            </div>
        </body>
        </html>
        """
        
        return HTMLResponse(content=html_content)
        
    except Exception as e:
        app_logger.error(f"CSV analysis failed for {file.filename}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
    finally:
=======
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
        os.unlink(temp_file_path)