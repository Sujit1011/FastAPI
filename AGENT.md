# AGENT.md - AI Agent Development Guide

## Overview

This document provides guidance for AI agents and developers on understanding, extending, and maintaining the FastAPI + React full-stack application.

---

## 🤖 AI Agent Instructions

### Context Understanding

When working on this project, AI agents should understand:

1. **Architecture**: Monorepo with separate backend (FastAPI) and frontend (React) folders
2. **Technology Stack**:
   - Backend: FastAPI, SQLAlchemy, Pydantic
   - Frontend: React 18, TypeScript, Vite, Axios
3. **Database**: SQLite by default (easily switchable to PostgreSQL)
4. **Development Pattern**: RESTful API with real-time frontend communication

### Project Structure Navigation

```
FastAPI/
├── backend/                 # Python FastAPI server
│   ├── main.py             # Application entry point
│   ├── database.py         # Database setup & session management
│   ├── models.py           # Data models (SQLAlchemy + Pydantic)
│   ├── routes/             # API route handlers
│   │   ├── health.py       # Health check endpoint
│   │   └── items.py        # CRUD operations for items
│   ├── requirements.txt     # Python dependencies
│   └── .env                # Environment configuration
│
├── frontend/               # React TypeScript application
│   ├── src/
│   │   ├── main.tsx        # React DOM render
│   │   ├── App.tsx         # Main application component
│   │   ├── App.css         # Component styles
│   │   └── index.css       # Global styles
│   ├── index.html          # HTML entry point
│   ├── package.json        # Node dependencies
│   ├── vite.config.ts      # Vite bundler config
│   └── tsconfig.json       # TypeScript configuration
│
├── start.py                # Python script to run both servers
├── start.bat               # Windows batch script
├── start.sh                # Mac/Linux shell script
├── stop.bat                # Windows stop script
├── stop.sh                 # Mac/Linux stop script
├── README.md               # Project documentation
└── STARTUP.md              # Startup guide
```

---

## 🔄 Common AI Tasks

### Task 1: Adding a New API Endpoint

**Scenario**: Need to add a new endpoint (e.g., /api/users)

**Steps**:
1. Create model in `backend/models.py`:
   ```python
   class User(Base):
       __tablename__ = "users"
       id = Column(Integer, primary_key=True)
       name = Column(String(255), nullable=False)
   
   class UserResponse(BaseModel):
       id: int
       name: str
   ```

2. Create routes in `backend/routes/users.py`:
   ```python
   from fastapi import APIRouter, Depends
   
   router = APIRouter()
   
   @router.get("", response_model=List[UserResponse])
   def get_users(db: Session = Depends(get_db)):
       return db.query(User).all()
   ```

3. Include in `backend/main.py`:
   ```python
   from routes import users
   app.include_router(users.router, prefix="/api/users", tags=["users"])
   ```

4. Update frontend `App.tsx` to call the new endpoint with axios

### Task 2: Modifying Database Models

**Key Points**:
- Models are defined in `backend/models.py`
- Changes require database migration
- For SQLite, delete `test.db` to regenerate
- For PostgreSQL, use Alembic for migrations

**Process**:
1. Update SQLAlchemy model in `models.py`
2. Update Pydantic schema if response changes
3. For production, use: `pip install alembic && alembic init alembic`
4. Create migration: `alembic revision --autogenerate -m "description"`
5. Apply migration: `alembic upgrade head`

### Task 3: Adding Frontend Components

**Pattern**:
1. Create component in `frontend/src/components/MyComponent.tsx`
2. Import and use in `App.tsx`
3. Use axios to call backend API:
   ```typescript
   const response = await axios.get('/api/items');
   ```

**Example Component**:
```typescript
import { useState, useEffect } from 'react'
import axios from 'axios'

interface Item {
  id: number
  title: string
}

export function ItemList() {
  const [items, setItems] = useState<Item[]>([])
  
  useEffect(() => {
    axios.get('/api/items').then(res => setItems(res.data))
  }, [])
  
  return <div>{items.map(item => <div key={item.id}>{item.title}</div>)}</div>
}
```

### Task 4: Debugging Issues

**Backend Debugging**:
```python
# Add logging
import logging
logger = logging.getLogger(__name__)
logger.debug(f"Item created: {item_id}")

# Check API docs
# Visit http://localhost:8000/docs
# Try endpoints directly in Swagger UI
```

**Frontend Debugging**:
```typescript
// Use browser console
console.log('Response:', response.data)

// Check network tab in DevTools
// Call API directly: fetch('/api/items')
```

**Common Issues**:
- CORS errors: Check backend CORS configuration in `main.py`
- 500 errors: Check backend terminal for stack traces
- Cannot connect to backend: Ensure backend is running on port 8000
- Port conflicts: See STARTUP.md troubleshooting section

### Task 5: Environment Configuration

**Backend (.env)**:
```env
DATABASE_URL=sqlite:///./test.db
DEBUG=True

# For PostgreSQL:
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
```

**Frontend**:
- Proxy configured in `vite.config.ts`
- API requests to `/api/*` automatically proxied to backend

---

## 🔧 Development Workflows

### Starting Development

```bash
# Option 1: Python script (all platforms)
python start.py

# Option 2: Windows batch
start.bat

# Option 3: Mac/Linux shell
chmod +x start.sh && ./start.sh

# Option 4: Manual (separate terminals)
# Terminal 1:
cd backend && python main.py

# Terminal 2:
cd frontend && npm run dev
```

### Testing API Endpoints

```bash
# Test health check
curl http://localhost:8000/health

# Create item
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","description":"Test","completed":false}'

# Get items
curl http://localhost:8000/api/items

# Update item
curl -X PUT http://localhost:8000/api/items/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'

# Delete item
curl -X DELETE http://localhost:8000/api/items/1
```

### Building for Production

```bash
# Backend
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app

# Frontend
cd frontend
npm run build
# Deploy dist/ folder to static hosting
```

---

## 📊 Data Models

### Item Model

**Database Schema** (SQLAlchemy):
```python
id: Integer (Primary Key)
title: String(255) - Required, indexed
description: Text - Optional
completed: Boolean - Default False
created_at: DateTime - Auto-generated on creation
updated_at: DateTime - Auto-updated on modification
```

**API Schema** (Pydantic):
- `ItemCreate`: Used when creating items
- `ItemUpdate`: Used when updating items (all fields optional)
- `ItemResponse`: Returned by API with all fields including timestamps

### API Response Example

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a REST API",
  "completed": false,
  "created_at": "2024-01-18T10:30:00",
  "updated_at": "2024-01-18T10:30:00"
}
```

---

## 🚀 Performance Optimization

### Backend Optimization

1. **Database Queries**:
   ```python
   # Bad: N+1 queries
   items = db.query(Item).all()
   
   # Good: Use relationships/joins if needed
   items = db.query(Item).filter(Item.completed == False).all()
   ```

2. **Caching**:
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=128)
   def get_cached_items():
       return db.query(Item).all()
   ```

3. **Pagination**:
   ```python
   @router.get("", response_model=List[ItemResponse])
   def get_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
       return db.query(Item).offset(skip).limit(limit).all()
   ```

### Frontend Optimization

1. **Memoization**:
   ```typescript
   import { useMemo } from 'react'
   
   const memoizedItems = useMemo(() => 
     items.filter(i => !i.completed), 
     [items]
   )
   ```

2. **Code Splitting**:
   ```typescript
   // Vite automatically code-splits components
   // Use dynamic imports for large components
   ```

3. **API Caching**:
   ```typescript
   const [cache, setCache] = useState({})
   
   const fetchItems = async () => {
     if (cache.items) return cache.items
     const res = await axios.get('/api/items')
     setCache({...cache, items: res.data})
   }
   ```

---

## 🐛 Error Handling

### Backend Error Handling

```python
from fastapi import HTTPException

@router.get("/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
```

### Frontend Error Handling

```typescript
try {
  const response = await axios.post('/api/items', data)
  setItems([...items, response.data])
} catch (error) {
  if (error.response?.status === 400) {
    setError("Invalid item data")
  } else if (error.response?.status === 500) {
    setError("Server error")
  } else {
    setError("Network error")
  }
}
```

---

## 📚 API Documentation

### Interactive Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### API Endpoints Reference

| Method | Endpoint | Description | Body |
|--------|----------|-------------|------|
| GET | `/health` | Health check | - |
| GET | `/api/items` | Get all items | - |
| GET | `/api/items/{id}` | Get specific item | - |
| POST | `/api/items` | Create item | `{title, description?, completed?}` |
| PUT | `/api/items/{id}` | Update item | `{title?, description?, completed?}` |
| DELETE | `/api/items/{id}` | Delete item | - |

---

## 🔐 Security Considerations

### Current Implementation

- CORS enabled for localhost only
- Input validation with Pydantic
- SQL injection protection via SQLAlchemy ORM

### Production Recommendations

1. **Add Authentication**:
   ```python
   from fastapi.security import HTTPBearer
   
   security = HTTPBearer()
   
   @router.get("/items", dependencies=[Depends(security)])
   def get_items():
       pass
   ```

2. **Enable HTTPS**:
   ```python
   # Use HTTPS in production
   # Configure SSL certificates
   ```

3. **Rate Limiting**:
   ```python
   from slowapi import Limiter
   from slowapi.util import get_remote_address
   
   limiter = Limiter(key_func=get_remote_address)
   app.state.limiter = limiter
   ```

4. **Environment Variables**:
   - Never commit `.env` files
   - Use secrets management in production
   - Store sensitive data securely

---

## 🧪 Testing

### Backend Testing

```python
# tests/test_items.py
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_create_item():
    response = client.post("/api/items", json={
        "title": "Test",
        "description": "Test",
        "completed": False
    })
    assert response.status_code == 200
    assert response.json()["title"] == "Test"
```

### Frontend Testing

```typescript
// src/__tests__/App.test.tsx
import { render, screen } from '@testing-library/react'
import App from '../App'

test('renders item list', () => {
  render(<App />)
  expect(screen.getByText(/FastAPI \+ React App/i)).toBeInTheDocument()
})
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

```yaml
name: CI/CD

on: [push, pull_request]

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - run: pip install -r backend/requirements.txt
      - run: pytest backend/tests/

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-node@v2
      - run: cd frontend && npm install
      - run: npm run build
```

---

## 📦 Dependency Management

### Backend Dependencies

```
fastapi==0.109.0           # Web framework
uvicorn[standard]==0.27.0  # ASGI server
sqlalchemy==2.0.25         # ORM
pydantic==2.6.0            # Data validation
python-dotenv==1.0.0       # Environment variables
```

### Frontend Dependencies

```
react==18.2.0              # UI library
react-dom==18.2.0          # DOM rendering
axios==1.6.2               # HTTP client
vite==5.0.8                # Bundler
typescript==5.2.2          # Type safety
```

---

## 🆘 Troubleshooting Guide

### Backend Won't Start

1. Check Python version: `python --version` (need 3.8+)
2. Check virtual environment: `env\Scripts\activate.bat` (Windows)
3. Check dependencies: `pip install -r backend/requirements.txt`
4. Check port: `netstat -ano | findstr :8000`

### Frontend Won't Start

1. Check Node version: `node --version` (need 16+)
2. Clear cache: `rm -rf node_modules/.vite`
3. Reinstall: `npm install`
4. Check port: `netstat -ano | findstr :5173`

### API Calls Fail

1. Verify backend is running
2. Check CORS settings in `backend/main.py`
3. Use browser DevTools to inspect network requests
4. Check request headers and body format

### Database Issues

1. For SQLite: Delete `test.db` and restart
2. For PostgreSQL: Verify connection string in `.env`
3. Check model definitions match schema
4. Run migrations if applicable

---

## 📖 Learning Resources

### FastAPI
- Official Docs: https://fastapi.tiangolo.com/
- Tutorial: https://fastapi.tiangolo.com/tutorial/
- Best Practices: https://github.com/zhanymkanov/fastapi_best_practices

### React & TypeScript
- React Docs: https://react.dev/
- TypeScript Handbook: https://www.typescriptlang.org/docs/
- React Patterns: https://reactpatterns.com/

### SQLAlchemy
- Official Docs: https://docs.sqlalchemy.org/
- Tutorial: https://docs.sqlalchemy.org/en/20/tutorial/

### Vite
- Official Docs: https://vitejs.dev/
- Guide: https://vitejs.dev/guide/

---

## 🤝 Contributing

When contributing to this project:

1. **Code Style**:
   - Backend: Follow PEP 8
   - Frontend: Use TypeScript strict mode
   - Use meaningful variable names

2. **Commits**:
   - Use clear commit messages
   - Reference issues when applicable
   - Keep commits atomic

3. **Pull Requests**:
   - Describe changes clearly
   - Test before submitting
   - Update documentation

4. **Testing**:
   - Add tests for new features
   - Ensure all tests pass
   - Maintain code coverage

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🎯 Future Enhancements

Potential improvements for this project:

- [ ] User authentication with JWT tokens
- [ ] Database migrations with Alembic
- [ ] Unit and integration tests
- [ ] Docker containerization
- [ ] WebSocket support for real-time updates
- [ ] GraphQL API option
- [ ] Advanced search and filtering
- [ ] File upload support
- [ ] Email notifications
- [ ] Rate limiting and throttling
- [ ] API versioning
- [ ] Swagger UI customization
- [ ] Dark mode for frontend
- [ ] Mobile responsive design improvements
- [ ] Analytics and monitoring

---

## 📞 Support

For issues, questions, or suggestions:

1. Check existing documentation (README.md, STARTUP.md)
2. Review AGENT.md for common tasks
3. Check troubleshooting section
4. Review code comments and examples
5. Consult external documentation links

---

**Last Updated**: January 18, 2026
**Version**: 1.0.0
**Maintainers**: AI Agent & Development Team
