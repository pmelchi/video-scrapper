# Setup Instructions

## Prerequisites
- Docker and Docker Compose installed
- Git installed

## Local Development Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd video-scrapper
```

### 2. Backend Setup

#### Using Docker (Recommended)
```bash
docker-compose up backend
```

#### Manual Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

### 3. Frontend Setup

#### Using Docker (Recommended)
```bash
docker-compose up frontend
```

#### Manual Setup
```bash
cd frontend
npm install
npm start
```

### 4. Run Full Stack
```bash
docker-compose up
```

## Environment Variables

Create a `.env` file in the root directory:
```env
# Backend
BACKEND_PORT=8000
BACKEND_HOST=0.0.0.0

# Frontend
FRONTEND_PORT=3000
REACT_APP_API_URL=http://localhost:8000/api/v1
```

## Development Workflow

1. Make changes to code
2. Tests run automatically (if configured)
3. Hot reload updates running containers
4. Check logs: `docker-compose logs -f`

## Troubleshooting

### Port Already in Use
- Change ports in `docker-compose.yml` or `.env`

### Docker Issues
- Ensure Docker is running
- Try: `docker-compose down && docker-compose up --build`

### Dependencies Issues
- Backend: `pip install -r backend/requirements.txt --upgrade`
- Frontend: `cd frontend && rm -rf node_modules && npm install`
