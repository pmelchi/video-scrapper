"""
API route definitions
"""
import json
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import List
from app.models.schemas import (
    JSONUploadResponse,
    AnalysisResult,
    QueueEntry,
    QueueStatusResponse
)
from app.services.json_analyzer import JSONAnalyzer
from app.services.queue_manager import QueueManager
from app.core.config import settings

router = APIRouter()

# Initialize services
json_analyzer = JSONAnalyzer()
queue_manager = QueueManager(
    queue_file=settings.queue_file,
    completed_file=settings.completed_file
)


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "video-scraper"}


@router.post("/upload", response_model=JSONUploadResponse)
async def upload_json(file: UploadFile = File(...)):
    """
    Upload and validate JSON file
    
    Returns:
        Validation result and parsing errors if any
    """
    try:
        # Read file content
        content = await file.read()
        content_str = content.decode('utf-8')
        
        # Parse JSON
        try:
            json_data = json.loads(content_str)
        except json.JSONDecodeError as e:
            # Format error with line numbers
            error_details = {
                "message": str(e),
                "line": getattr(e, 'lineno', None),
                "column": getattr(e, 'colno', None),
                "position": getattr(e, 'pos', None)
            }
            
            return JSONUploadResponse(
                success=False,
                message="JSON parsing failed",
                errors=[error_details]
            )
        
        # Analyze JSON
        analysis_results = json_analyzer.analyze(json_data)
        
        return JSONUploadResponse(
            success=True,
            message="JSON uploaded and analyzed successfully",
            errors=None,
            analysis_results=analysis_results
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing file: {str(e)}"
        )


@router.post("/queue/add")
async def add_to_queue(entries: List[QueueEntry]):
    """
    Add entries to download queue
    
    Args:
        entries: List of QueueEntry objects
        
    Returns:
        Success status
    """
    success = queue_manager.add_to_queue(entries)
    
    if not success:
        raise HTTPException(
            status_code=500,
            detail="Failed to add entries to queue"
        )
    
    return {"success": True, "message": f"Added {len(entries)} entries to queue"}


@router.get("/queue/status", response_model=QueueStatusResponse)
async def get_queue_status():
    """
    Get current queue status
    
    Returns:
        Queue and completed entries with statistics
    """
    queue = queue_manager.get_queue()
    completed = queue_manager.get_completed()
    
    total_pending = len([e for e in queue if e.status in ['new', 'in-progress']])
    total_completed = len([e for e in completed if e.status == 'completed'])
    total_failed = len([e for e in completed if e.status == 'failed'])
    
    return QueueStatusResponse(
        queue=queue,
        completed=completed,
        total_pending=total_pending,
        total_completed=total_completed,
        total_failed=total_failed
    )


@router.get("/queue/completed")
async def get_completed():
    """
    Get completed downloads sorted by last-update
    
    Returns:
        List of completed entries
    """
    completed = queue_manager.get_completed()
    
    # Sort by last_update (newest first)
    completed_sorted = sorted(
        completed,
        key=lambda x: x.last_update,
        reverse=True
    )
    
    return {"completed": completed_sorted}
