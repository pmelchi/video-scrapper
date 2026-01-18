# Requirements Specification

## Project Goals

### Primary Goal
Build a secure, containerized application that allows users to upload JSON files containing download specifications, analyze them, and automatically download videos and files through a managed queue system.

### Key Objectives
1. **JSON-Based Workflow**: Enable users to upload JSON files that specify videos and files to download
2. **Multi-Step Analysis**: Automatically analyze JSON files to identify variables, URLs, and attributes
3. **Queue Management**: Implement a persistent download queue that survives browser sessions
4. **Background Processing**: Allow downloads to continue running in the background
5. **User-Friendly Interface**: Provide clear progress indicators and error messages

## Functional Requirements

### FR1: JSON File Upload
- User can upload a JSON file through a web interface
- System validates JSON syntax and structure
- User-friendly error messages show line numbers and parsing issues

### FR2: JSON Analysis
- System analyzes uploaded JSON to identify:
  - Variables
  - URLs (video and file URLs)
  - Attributes and metadata
- Produces a compact structure with: Video Name, download type, and URL

### FR3: Download Selection
- Display list of identified downloadable files
- Show checkboxes pre-selected by default
- Allow user to deselect files before downloading
- "Start downloading" button to initiate queue

### FR4: Download Queue System
- Persistent queue using JSON files with file locking
- Two JSON files: `queue.json` (pending) and `completed.json` (finished)
- Queue entry structure:
  ```json
  {
    "name": "string",
    "folder": "string",
    "type": "file|video",
    "status": "new|in-progress|completed|failed",
    "added": "ISO8601 timestamp",
    "last-update": "ISO8601 timestamp"
  }
  ```

### FR5: Download Processing
- Background process checks queue for new files
- Downloads one file at a time
- Updates status in real-time
- Moves completed/failed items to completed queue
- Uses yt-dlp for videos, requests library for files

### FR6: Progress Tracking
- Multi-step progress indicator showing current step and remaining steps
- Queue status display showing download progress
- Link to view previously downloaded files

## Non-Functional Requirements

### NFR1: Security
- Use distroless Docker images for minimal attack surface
- Security scanning for packages (e.g., safety, npm audit)
- Static code analysis (e.g., bandit, ESLint security plugins)
- Input validation on all endpoints
- Secure file handling

### NFR2: Reliability
- File locking for concurrent access to queue files
- Error handling and recovery
- Queue persistence across application restarts
- Graceful handling of download failures

### NFR3: Performance
- Efficient queue processing
- Non-blocking download operations
- Optimized Docker images

### NFR4: Maintainability
- Fixed package versions for reproducibility
- Clear code structure and documentation
- Comprehensive test coverage

## Software Baseline

### Backend
- **Python**: 3.11.7 (fixed version)
- **Framework**: FastAPI 0.104.1
- **Video Download**: yt-dlp 2023.11.16
- **HTTP Client**: requests 2.31.0
- **Validation**: pydantic 2.5.0
- **File Locking**: filelock 3.13.1

### Frontend
- **React**: 18.2.0
- **TypeScript**: 5.3.3
- **Build Tool**: Vite 5.0.8
- **HTTP Client**: axios 1.6.2
- **Router**: react-router-dom 6.20.0

### Infrastructure
- **Docker**: Multi-stage builds with distroless images
- **Base Images**: 
  - Backend: gcr.io/distroless/python3-debian12 (or python:3.11-slim for build stage)
  - Frontend: distroless/static (for production)
- **Volume**: Named volume for downloaded files

### Security Tools
- **Python**: safety, bandit
- **Node**: npm audit, eslint-plugin-security
- **CI/CD**: Integration in build process

## Data Structures

### Queue Entry
```typescript
interface QueueEntry {
  name: string;           // File name for storage
  folder: string;         // Main folder name
  type: 'file' | 'video'; // File type
  status: 'new' | 'in-progress' | 'completed' | 'failed';
  added: string;          // ISO8601 timestamp
  last-update: string;    // ISO8601 timestamp
  url: string;            // Download URL
  error?: string;         // Error message if failed
}
```

### Analysis Result
```typescript
interface AnalysisResult {
  videoName: string;
  downloadType: 'file' | 'video';
  url: string;
  metadata?: Record<string, any>;
}
```

## Constraints

1. Queue files must use file locking for thread-safe access
2. Downloads must be processed sequentially (one at a time)
3. All file paths must be configurable via environment variables
4. Maximum file size limits should be configurable
5. Queue files location must be static and persistent
