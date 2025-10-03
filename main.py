# main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
<<<<<<< HEAD
from fastapi.responses import FileResponse, Response
=======
from fastapi.responses import FileResponse
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
from app.controllers import feedback_controller, user_controller, analysis_controller
from fastapi.middleware.cors import CORSMiddleware
from app.config.database import db_config
from app.utils.logs_utils import app_logger

# Create the FastAPI app instance
app = FastAPI(
    title="Feedback Application API",
    description="A simple API to collect and display user feedback.",
    version="1.0.0"
)

@app.on_event("startup")
async def startup_event():
    """Initialize database tables on startup."""
    try:
        db_config.create_tables()
        app_logger.info("Database tables initialized successfully")
    except Exception as e:
        app_logger.error(f"Failed to initialize database: {e}")

# Configure CORS (Cross-Origin Resource Sharing)
# This allows the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Mount the static directory to serve the index.html file
app.mount("/static", StaticFiles(directory="static"), name="static")


# Include the router from the controller layer
app.include_router(feedback_controller.router, prefix="/api")
app.include_router(user_controller.router, prefix="/api")
app.include_router(analysis_controller.router, prefix="/api")

@app.get("/", include_in_schema=False)
async def read_root():
    """Serves the main HTML page for the feedback application."""
    return FileResponse('static/index.html')

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "Feedback API is running"}
<<<<<<< HEAD

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    """Return 204 for favicon requests to avoid 404 errors."""
    return Response(status_code=204)
=======
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
