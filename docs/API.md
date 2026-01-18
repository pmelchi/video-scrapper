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
- **Response**: `{"status": "ok"}`

### Video Scraping
- **POST** `/scrape`
- **Description**: Scrape video information from URL
- **Request Body**:
  ```json
  {
    "url": "https://example.com/video"
  }
  ```
- **Response**:
  ```json
  {
    "success": true,
    "data": {
      "title": "Video Title",
      "url": "https://example.com/video",
      "duration": 120,
      "thumbnail": "https://example.com/thumb.jpg"
    }
  }
  ```

### Video Download
- **POST** `/download`
- **Description**: Download video from URL
- **Request Body**:
  ```json
  {
    "url": "https://example.com/video",
    "quality": "best"
  }
  ```
- **Response**:
  ```json
  {
    "success": true,
    "download_url": "/downloads/video.mp4",
    "filename": "video.mp4"
  }
  ```

## Error Responses

All errors follow this format:
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message"
  }
}
```

## Status Codes
- `200` - Success
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error
