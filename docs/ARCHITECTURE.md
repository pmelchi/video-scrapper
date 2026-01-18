# Application Architecture

## Overview
This is a secure video and file downloading application with a Python backend and React frontend, containerized with Docker using distroless images. The application allows users to upload JSON files containing download specifications, analyzes them to identify downloadable content, and manages downloads through a persistent queue system.

## Project Goals

1. **JSON-Based Workflow**: Enable users to upload JSON files that specify videos and files to download
2. **Intelligent Analysis**: Automatically analyze JSON to identify variables, URLs, and attributes
3. **Queue Management**: Implement a persistent download queue using JSON files with file locking
4. **Background Processing**: Allow downloads to continue running independently of browser sessions
5. **Security**: Use distroless Docker images, security scanning, and static code analysis

## Project Structure

```
video-scrapper/
├── backend/                 # Python backend application
│   ├── app/                # Main application code
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI/Flask entry point
│   │   ├── api/            # API routes
│   │   ├── core/           # Core business logic
│   │   ├── models/         # Data models
│   │   ├── services/       # Business services
│   │   └── utils/          # Utility functions
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile          # Backend Docker image
│
├── frontend/               # React frontend application
│   ├── src/                # Source code
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── hooks/          # Custom React hooks
│   │   ├── services/       # API services
│   │   ├── utils/          # Utility functions
│   │   └── App.tsx         # Main App component
│   ├── public/             # Static assets
│   ├── package.json        # Node dependencies
│   └── Dockerfile            # Frontend Docker image
│
├── tests/                  # Test suite
│   ├── backend/           # Backend unit tests
│   ├── frontend/          # Frontend unit tests
│   └── integration/       # Integration tests
│
├── docs/                   # Documentation
│   ├── ARCHITECTURE.md    # This file
│   ├── API.md             # API documentation
│   ├── SETUP.md           # Setup instructions
│   └── DEPLOYMENT.md      # Deployment guide
│
├── docker-compose.yml      # Docker orchestration
├── .dockerignore          # Docker ignore patterns
├── .cursorrules           # Cursor AI instructions
├── requirements.txt       # Root requirements (if needed)
└── README.md              # Main project documentation
```

## Technology Stack

### Backend
- **Language**: Python 3.11.7 (fixed version)
- **Framework**: FastAPI 0.104.1
- **Video Download**: yt-dlp 2023.11.16
- **HTTP Client**: requests 2.31.0
- **File Locking**: filelock 3.13.1
- **Container**: Docker with distroless base image

### Frontend
- **Framework**: React 18.2.0
- **Language**: TypeScript 5.3.3
- **Build Tool**: Vite 5.0.8
- **HTTP Client**: axios 1.6.2
- **Container**: Docker with distroless/static for production

### Infrastructure
- **Containerization**: Docker & Docker Compose with distroless images
- **Development**: Hot reload for both frontend and backend
- **Storage**: Named Docker volume for downloaded files
- **Security**: Safety (Python), Bandit (Python), npm audit (Node), ESLint security plugins

## Data Flow

### Main Workflow
1. User uploads JSON file through React frontend
2. Frontend sends JSON to backend for validation
3. Backend validates JSON and returns parsing errors if any
4. Backend analyzes JSON to identify downloadable content (variables, URLs, attributes)
5. Frontend displays identified files with checkboxes
6. User selects files and clicks "Start downloading"
7. Backend adds selected files to download queue (queue.json with file locking)
8. Background downloader process monitors queue and downloads files
9. Downloader updates status and moves completed items to completed.json
10. Frontend displays queue status and download progress

### Queue Processing Flow
1. Downloader service checks queue.json for entries with status "new"
2. Acquires file lock on queue.json
3. Updates entry status to "in-progress"
4. Downloads file (yt-dlp for videos, requests for files)
5. Updates status to "completed" or "failed"
6. Moves entry to completed.json
7. Releases file lock

## API Design
- RESTful API design
- JSON request/response format
- Error handling with appropriate HTTP status codes

## Security Considerations
- Input validation on all endpoints
- Rate limiting for API calls
- Secure handling of video URLs
- Environment variables for sensitive data

## Security Architecture

### Docker Security
- **Distroless Images**: Minimal base images with no shell or package manager
- **Multi-stage Builds**: Separate build and runtime stages
- **Non-root User**: Run containers as non-privileged user

### Code Security
- **Package Scanning**: Safety for Python, npm audit for Node.js
- **Static Analysis**: Bandit for Python, ESLint security plugins for TypeScript
- **Input Validation**: Pydantic models for all API inputs
- **File Locking**: Thread-safe queue file access

### Data Security
- **Environment Variables**: Sensitive configuration via env vars
- **Secure File Handling**: Validated file paths and permissions
- **Error Handling**: No sensitive data in error messages

## Future Enhancements
- [ ] Authentication/Authorization
- [ ] Database for storing download history (replace JSON files)
- [ ] WebSocket support for real-time queue updates
- [ ] Rate limiting for downloads
- [ ] Download retry mechanism with exponential backoff
