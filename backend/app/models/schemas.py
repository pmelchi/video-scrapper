"""
Pydantic schemas for request/response validation
"""
from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, HttpUrl, Field


class QueueEntry(BaseModel):
    """Queue entry schema"""
    name: str = Field(..., description="File name for storage")
    folder: str = Field(..., description="Main folder name")
    type: Literal["file", "video"] = Field(..., description="File type")
    status: Literal["new", "in-progress", "completed", "failed"] = Field(
        default="new", description="Download status"
    )
    added: str = Field(..., description="ISO8601 timestamp when added")
    last_update: str = Field(..., description="ISO8601 timestamp of last update")
    url: str = Field(..., description="Download URL")
    error: Optional[str] = Field(None, description="Error message if failed")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "example_video.mp4",
                "folder": "videos",
                "type": "video",
                "status": "new",
                "added": "2024-01-01T00:00:00Z",
                "last_update": "2024-01-01T00:00:00Z",
                "url": "https://example.com/video.mp4"
            }
        }


class AnalysisResult(BaseModel):
    """Analysis result schema"""
    video_name: str = Field(..., description="Name of the video/file")
    download_type: Literal["file", "video"] = Field(..., description="Type of download")
    url: str = Field(..., description="Download URL")
    metadata: Optional[dict] = Field(None, description="Additional metadata")

    class Config:
        json_schema_extra = {
            "example": {
                "video_name": "Example Video",
                "download_type": "video",
                "url": "https://example.com/video.mp4",
                "metadata": {}
            }
        }


class JSONUploadResponse(BaseModel):
    """Response for JSON upload"""
    success: bool
    message: str
    errors: Optional[list] = Field(None, description="Parsing errors with line numbers")
    analysis_results: Optional[list[AnalysisResult]] = None


class QueueStatusResponse(BaseModel):
    """Response for queue status"""
    queue: list[QueueEntry]
    completed: list[QueueEntry]
    total_pending: int
    total_completed: int
    total_failed: int
