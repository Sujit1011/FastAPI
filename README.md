# FastAPI + React Full-Stack Application

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688?style=flat-square&logo=fastapi)
![React](https://img.shields.io/badge/React-18.2.0-61DAFB?style=flat-square&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5.2.2-3178C6?style=flat-square&logo=typescript)
![Vite](https://img.shields.io/badge/Vite-5.0.8-646CFF?style=flat-square&logo=vite)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**A modern, production-ready full-stack web application** built with FastAPI backend and React TypeScript frontend with Vite bundler.

[Features](#features) • [Quick Start](#quick-start) • [API Documentation](#api-documentation) • [Development](#development) • [Deployment](#deployment-guide)

</div>

---

## 📋 Overview

A modern full-stack web application built with **FastAPI** (Python backend) and **React** (TypeScript frontend) featuring:
- Complete CRUD operations for items management
- Real-time state synchronization
- Type-safe development with TypeScript
- Hot module reloading during development
- Interactive API documentation
- Production-ready architecture

## Project Structure

```
FastAPI/
├── backend/                  # FastAPI backend
│   ├── main.py             # Main FastAPI application
│   ├── database.py         # Database configuration
│   ├── models.py           # SQLAlchemy & Pydantic models
│   ├── requirements.txt     # Python dependencies
│   ├── routes/             # API route modules
│   │   ├── __init__.py
│   │   ├── health.py       # Health check endpoint
│   │   └── items.py        # Items CRUD endpoints
│   └── .env.example        # Environment variables template
│
├── frontend/               # React + Vite frontend
│   ├── src/
│   │   ├── main.tsx        # React entry point
│   │   ├── App.tsx         # Main React component
│   │   ├── App.css         # Application styles
│   │   ├── index.css       # Global styles
│   │   └── vite-env.d.ts   # Vite environment types
│   ├── index.html          # HTML template
│   ├── package.json        # Node dependencies
│   ├── vite.config.ts      # Vite configuration
│   ├── tsconfig.json       # TypeScript configuration
│   └── .gitignore
│
├── .gitignore              # Git ignore file
├── .env.example            # Root environment template
└── README.md               # This file
```

## Features

- **FastAPI Backend**
  - RESTful API with CRUD operations for items
  - SQLAlchemy ORM with SQLite database
  - CORS enabled for frontend communication
  - Input validation with Pydantic
  - Health check endpoint

- **React Frontend**
  - Modern React with TypeScript
  - Vite for fast development and building
  - Axios for API communication
  - Task management UI (create, read, update, delete items)
  - Real-time state management with React hooks

## Prerequisites

- Python 3.8+ (for backend)
- Node.js 16+ and npm (for frontend)
- Virtual environment (recommended for Python)

## Installation & Setup

### 1. Backend Setup

Navigate to the backend directory and activate the virtual environment:

```bash
cd backend
# On Windows
..\env\Scripts\activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file from the template:

```bash
copy .env.example .env
# Edit .env if needed (defaults are fine for local development)
```

### 2. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install Node dependencies:

```bash
npm install
```

## Running the Application

### Start Backend Server

From the `backend/` directory (with virtual environment activated):

```bash
python main.py
```

The FastAPI backend will run at:
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)

### Start Frontend Dev Server

From the `frontend/` directory:

```bash
npm run dev
```

The React frontend will run at:
- **App**: http://localhost:5173

## API Endpoints

### Health Check
- `GET /health` - Check API health status

### Items Management
- `GET /api/items` - Get all items
- `GET /api/items/{id}` - Get a specific item
- `POST /api/items` - Create a new item
- `PUT /api/items/{id}` - Update an item
- `DELETE /api/items/{id}` - Delete an item

### Request/Response Examples

**Create Item:**
```json
POST /api/items
{
  "title": "Learn FastAPI",
  "description": "Build a REST API with FastAPI",
  "completed": false
}
```

**Update Item:**
```json
PUT /api/items/1
{
  "title": "Learn FastAPI",
  "description": "Build a REST API with FastAPI",
  "completed": true
}
```

## Building for Production

### Backend
No additional build step needed for FastAPI. Deploy the backend with:
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### Frontend
Build the React app:
```bash
npm run build
```

This creates an optimized `dist/` folder. Deploy this folder to a static hosting service or serve it with a web server.

## Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./test.db
DEBUG=True
```

For PostgreSQL:
```
DATABASE_URL=postgresql://user:password@localhost/dbname
```

## Customization

### Add New API Endpoints

1. Create a new route file in `backend/routes/`
2. Define your route handler
3. Include the router in `backend/main.py`:

```python
from routes import my_routes
app.include_router(my_routes.router, prefix="/api/my-routes", tags=["my-routes"])
```

### Modify Frontend Components

All React components are in `frontend/src/`. Modify `App.tsx` to change the main UI.

## Database

By default, SQLite is used for development. To use PostgreSQL:

1. Update `DATABASE_URL` in `.env`:
   ```
   DATABASE_URL=postgresql://user:password@localhost/dbname
   ```

2. Install psycopg2:
   ```bash
   pip install psycopg2
   ```

## Development Tips

- **Hot Reload**: Both backend and frontend support hot reload during development
- **API Documentation**: Visit http://localhost:8000/docs to test API endpoints directly
- **CORS**: The backend allows requests from localhost:3000 and localhost:5173
- **Database**: SQLite database file is created at `backend/test.db`

## Troubleshooting

### CORS Errors
If you get CORS errors, ensure:
1. Backend is running on http://localhost:8000
2. Frontend is configured in backend's allowed origins
3. Check `backend/main.py` CORS settings

### Port Already in Use
- Backend (8000): `lsof -i :8000` and kill the process
- Frontend (5173): `lsof -i :5173` and kill the process

### Module Not Found
Ensure all dependencies are installed:
```bash
# Backend
pip install -r backend/requirements.txt

# Frontend
cd frontend && npm install
```

## License

MIT License - Feel free to use this template for your projects

## Support

For issues or questions, check the FastAPI and React documentation:
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [Vite Docs](https://vitejs.dev/)
