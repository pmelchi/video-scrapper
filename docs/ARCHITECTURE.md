# Application Architecture

## Overview
This is a video scraping application with a Python backend and React frontend, containerized with Docker.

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
- **Language**: Python 3.11+
- **Framework**: FastAPI or Flask (TBD)
- **Video Scraping**: yt-dlp or similar
- **Container**: Docker

### Frontend
- **Framework**: React 18+
- **Language**: TypeScript
- **Build Tool**: Vite or Create React App
- **Container**: Docker

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Development**: Hot reload for both frontend and backend

## Data Flow

1. User interacts with React frontend
2. Frontend makes API calls to Python backend
3. Backend processes video scraping requests
4. Backend returns results to frontend
5. Frontend displays results to user

## API Design
- RESTful API design
- JSON request/response format
- Error handling with appropriate HTTP status codes

## Security Considerations
- Input validation on all endpoints
- Rate limiting for API calls
- Secure handling of video URLs
- Environment variables for sensitive data

## Future Enhancements
- [ ] Authentication/Authorization
- [ ] Database for storing download history
- [ ] Background job processing (Celery)
- [ ] WebSocket support for real-time updates
- [ ] Caching layer (Redis)
