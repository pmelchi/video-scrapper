# Video Scraper

A Docker-based application for scraping and downloading videos from various sources using YouTube downloader (yt-dlp) or similar tools.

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
- [API Documentation](docs/API.md) - Backend API endpoints
- [Setup Guide](docs/SETUP.md) - Development setup instructions
- [Deployment Guide](docs/DEPLOYMENT.md) - Production deployment
- [AI Instructions](docs/AI_INSTRUCTIONS.md) - Guidelines for AI-assisted development

## Technology Stack

- **Backend**: Python 3.11+, FastAPI/Flask
- **Frontend**: React 18+, TypeScript, Vite
- **Containerization**: Docker, Docker Compose
- **Video Processing**: yt-dlp

## Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Update documentation
5. Submit a pull request

## License

See [LICENSE](LICENSE) file for details.
