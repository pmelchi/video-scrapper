# Video Scraper

A secure, containerized application for analyzing JSON files and automatically downloading videos and files through a managed queue system. Users can upload JSON specifications, review identified downloads, and manage a persistent background download queue.

## Project Goals

- **JSON-Based Workflow**: Upload and analyze JSON files containing download specifications
- **Intelligent Analysis**: Automatically identify variables, URLs, and attributes from JSON
- **Queue Management**: Persistent download queue that survives browser sessions
- **Background Processing**: Downloads continue running even when browser is closed
- **Security First**: Distroless Docker images, security scanning, and static code analysis

## Project Structure

```
video-scrapper/
├── backend/          # Python backend application
├── frontend/         # React frontend application
├── tests/            # Test suite (backend, frontend, integration)
├── docs/             # Documentation
├── docker-compose.yml # Docker orchestration
└── README.md         # This file
```

## Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Git installed

### Running the Application

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd video-scrapper
   ```

2. **Start with Docker Compose**
   ```bash
   docker-compose up
   ```

3. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## Development

See [docs/SETUP.md](docs/SETUP.md) for detailed setup instructions.

## Documentation

- [Architecture](docs/ARCHITECTURE.md) - Application architecture overview
- [Requirements](docs/REQUIREMENTS.md) - Detailed requirements specification
- [API Documentation](docs/API.md) - Backend API endpoints
- [Setup Guide](docs/SETUP.md) - Development setup instructions
- [Deployment Guide](docs/DEPLOYMENT.md) - Production deployment
- [AI Instructions](docs/AI_INSTRUCTIONS.md) - Guidelines for AI-assisted development

## Technology Stack

- **Backend**: Python 3.11.7, FastAPI 0.104.1
- **Frontend**: React 18.2.0, TypeScript 5.3.3, Vite 5.0.8
- **Containerization**: Docker with distroless images
- **Video Processing**: yt-dlp 2023.11.16
- **Security**: Safety, Bandit, npm audit, ESLint security plugins

## Features

- ✅ JSON file upload with validation and error reporting
- ✅ Multi-step analysis to identify downloadable content
- ✅ Download queue with persistent storage
- ✅ Background download processing (yt-dlp for videos, requests for files)
- ✅ Progress tracking and status monitoring
- ✅ Secure distroless Docker images
- ✅ Automated security scanning

## Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Update documentation
5. Submit a pull request

## License

See [LICENSE](LICENSE) file for details.
