# API Documentation

## Overview
API documentation for the video scraper backend.

## Base URL
```
http://localhost:8000/api/v1
```

## Endpoints

### Health Check
- **GET** `/health`
- **Description**: Check if the API is running
- **Response**:
  ```json
  {
    "status": "ok",
    "service": "video-scraper"
  }
  ```

### JSON Upload and Analysis
- **POST** `/upload`
- **Description**: Upload and validate JSON file, then analyze for downloadable content
- **Request**: Multipart form data with `file` field containing JSON file
- **Response**:
  ```json
  {
    "success": true,
    "message": "JSON uploaded and analyzed successfully",
    "errors": null,
    "analysis_results": [
      {
        "video_name": "Example Video",
        "download_type": "video",
        "url": "https://example.com/video.mp4",
        "metadata": {
          "path": "videos[0].url",
          "key": "url"
        }
      }
    ]
  }
  ```
- **Error Response** (JSON parsing errors):
  ```json
  {
    "success": false,
    "message": "JSON parsing failed",
    "errors": [
      {
        "message": "Expecting ',' delimiter: line 5 column 10",
        "line": 5,
        "column": 10,
        "position": 123
      }
    ],
    "analysis_results": null
  }
  ```

### Add to Queue
- **POST** `/queue/add`
- **Description**: Add entries to download queue
- **Request Body**:
  ```json
  [
    {
      "name": "example_video.mp4",
      "folder": "videos",
      "type": "video",
      "status": "new",
      "added": "2024-01-01T00:00:00Z",
      "last_update": "2024-01-01T00:00:00Z",
      "url": "https://example.com/video.mp4"
    }
  ]
  ```
- **Response**:
  ```json
  {
    "success": true,
    "message": "Added 1 entries to queue"
  }
  ```

### Get Queue Status
- **GET** `/queue/status`
- **Description**: Get current queue status with statistics
- **Response**:
  ```json
  {
    "queue": [
      {
        "name": "example_video.mp4",
        "folder": "videos",
        "type": "video",
        "status": "in-progress",
        "added": "2024-01-01T00:00:00Z",
        "last_update": "2024-01-01T00:05:00Z",
        "url": "https://example.com/video.mp4"
      }
    ],
    "completed": [
      {
        "name": "completed_file.pdf",
        "folder": "files",
        "type": "file",
        "status": "completed",
        "added": "2024-01-01T00:00:00Z",
        "last_update": "2024-01-01T00:10:00Z",
        "url": "https://example.com/file.pdf"
      }
    ],
    "total_pending": 2,
    "total_completed": 1,
    "total_failed": 0
  }
  ```

### Get Completed Downloads
- **GET** `/queue/completed`
- **Description**: Get all completed downloads sorted by last-update (newest first)
- **Response**:
  ```json
  {
    "completed": [
      {
        "name": "recent_file.pdf",
        "folder": "files",
        "type": "file",
        "status": "completed",
        "added": "2024-01-01T12:00:00Z",
        "last_update": "2024-01-01T12:05:00Z",
        "url": "https://example.com/file.pdf"
      }
    ]
  }
  ```

## Data Models

### QueueEntry
- `name` (string): File name for storage
- `folder` (string): Main folder name
- `type` (string): "file" or "video"
- `status` (string): "new", "in-progress", "completed", or "failed"
- `added` (string): ISO8601 timestamp when added
- `last_update` (string): ISO8601 timestamp of last update
- `url` (string): Download URL
- `error` (string, optional): Error message if failed

### AnalysisResult
- `video_name` (string): Name of the video/file
- `download_type` (string): "file" or "video"
- `url` (string): Download URL
- `metadata` (object, optional): Additional metadata including JSON path

## Error Responses

All errors follow this format:
```json
{
  "detail": "Human readable error message"
}
```

## Status Codes
- `200` - Success
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error
