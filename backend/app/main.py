"""
Main application entry point
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes
from app.core.config import settings
from app.services.downloader import Downloader
from app.services.queue_manager import QueueManager
import threading

app = FastAPI(
    title="Video Scraper API",
    version="0.1.0",
    description="API for JSON-based video and file downloading"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://frontend:80",
        "http://video-scrapper-frontend:80"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(routes.router, prefix="/api/v1")


# Global downloader instance
downloader_instance = None

@app.on_event("startup")
async def startup_event():
    """Start background downloader process"""
    global downloader_instance
    
    queue_manager = QueueManager(
        queue_file=settings.queue_file,
        completed_file=settings.completed_file
    )
    downloader_instance = Downloader(
        download_dir=settings.download_dir,
        queue_manager=queue_manager
    )
    
    # Start downloader in background thread
    downloader_thread = threading.Thread(
        target=downloader_instance.process_queue,
        daemon=True
    )
    downloader_thread.start()
    print("Downloader process started")


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )
