# main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.controllers import feedback_controller, user_controller, analysis_controller
from fastapi.middleware.cors import CORSMiddleware

# Create the FastAPI app instance
app = FastAPI(
    title="Feedback Application API",
    description="A simple API to collect and display user feedback.",
    version="1.0.0"
)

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
