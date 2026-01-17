# Developer Guide - AI Agent & Developer Documentation

Complete technical guide for developers and AI agents.

---

## 📚 Quick Navigation

- **Architecture Overview** → [ARCHITECTURE.md](ARCHITECTURE.md)
- **API Reference** → [API.md](API.md)
- **Code Examples** → [EXAMPLES.md](EXAMPLES.md)
- **Development Setup** → [DEVELOPMENT.md](DEVELOPMENT.md)
- **Troubleshooting** → [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 🎯 For AI Agents

This section is specifically for AI agents analyzing, modifying, or debugging this codebase.

### Quick Context

**Project Type:** Full-stack FastAPI + React web application
**Architecture:** Monorepo with separate backend/frontend
**Purpose:** Task/item management with CRUD operations
**Stack:** 
- Backend: FastAPI 0.109.0, SQLAlchemy 2.0.25, Python 3.8+
- Frontend: React 18.2.0, TypeScript 5.2.2, Vite 5.0.8
- Database: SQLite with PostgreSQL support

### Key Directories

```
FastAPI/
├── backend/                    # FastAPI backend
│   ├── main.py                # Entry point, CORS, routes
│   ├── models.py              # SQLAlchemy ORM + Pydantic schemas
│   ├── database.py            # Database session & connection
│   ├── routes/                # API endpoints
│   │   ├── items.py           # CRUD for items
│   │   └── health.py          # Health check
│   ├── requirements.txt        # Python dependencies
│   └── .env                   # Configuration
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── main.tsx           # React entry point
│   │   ├── App.tsx            # Main component
│   │   ├── App.css            # Component styles
│   │   └── index.css          # Global styles
│   ├── package.json           # npm dependencies
│   ├── vite.config.ts         # Vite configuration
│   └── tsconfig.json          # TypeScript config
├── docs/
│   ├── user/                  # User-facing documentation
│   ├── ai/                    # AI agent documentation
│   └── shared/                # Shared reference
└── env/                       # Python virtual environment
```

---

## 🔧 Core Concepts

### Request Flow

```
Client Browser
    ↓
React Component (App.tsx)
    ↓
Axios HTTP Request
    ↓
Vite Dev Server (Port 5173)
    ↓
CORS Proxy Configuration
    ↓
FastAPI Backend (Port 8000)
    ↓
Route Handler
    ↓
SQLAlchemy ORM
    ↓
SQLite Database (test.db)
```

### Data Models

**Item Model (SQLAlchemy):**
```python
class Item(Base):
    __tablename__ = "items"
    id: int (PK)
    title: str (indexed, unique constraint possible)
    description: str (optional)
    completed: bool (default: False)
    created_at: datetime (default: now)
    updated_at: datetime (default: now, auto-update)
```

**Request/Response Schemas (Pydantic):**
```python
ItemCreate(BaseModel): title, description
ItemUpdate(BaseModel): title, description, completed
ItemResponse(BaseModel): id, title, description, completed, created_at, updated_at
```

---

## 📡 API Endpoints

### Health Check
```
GET /health
Response: {"status": "healthy"}
```

### Items - List All
```
GET /api/items
Response: [ItemResponse, ...]
```

### Items - Create
```
POST /api/items
Request: ItemCreate
Response: ItemResponse
```

### Items - Update
```
PUT /api/items/{item_id}
Request: ItemUpdate
Response: ItemResponse
```

### Items - Delete
```
DELETE /api/items/{item_id}
Response: {"message": "Item deleted successfully"}
```

---

## 🐛 Known Issues & Fixes

### Issue 1: ResponseValidationError on Item Creation (FIXED)

**Symptom:** 500 error when creating items
```
Input should be a valid datetime [type=datetime_type, input_value=None, input_type=str]
```

**Root Cause:** `updated_at` field had no default value in SQLAlchemy; only `onupdate` was set

**Fix Applied:**
```python
# Before
updated_at = Column(DateTime, onupdate=func.now())

# After
updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
```

Also made Pydantic response fields Optional:
```python
created_at: Optional[datetime] = None
updated_at: Optional[datetime] = None
```

**Database Reset:** Delete `test.db` to force schema recreation with correct defaults

---

## 🔐 Important Implementation Notes

### CORS Configuration
```python
# Allows frontend on 5173 to call backend on 8000
CORSMiddleware(
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Database Session Management
```python
# Using Depends for dependency injection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Usage in endpoints
async def get_items(db: Session = Depends(get_db)):
```

### Pydantic Model Validation
```python
# Response validation can fail if fields don't match
# All database columns must exist in response schema
# Use Optional[] for nullable fields
```

---

## 📊 Architecture Patterns

### FastAPI Route Pattern
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter(prefix="/api/items", tags=["items"])

@router.get("/")
async def list_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

@router.post("/")
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
```

### React Component Pattern
```typescript
import { useState, useEffect } from 'react';
import axios from 'axios';

export default function App() {
    const [items, setItems] = useState([]);
    
    useEffect(() => {
        // Fetch data on mount
        const fetchItems = async () => {
            const { data } = await axios.get('http://localhost:8000/api/items');
            setItems(data);
        };
        fetchItems();
    }, []);
    
    // Render items...
}
```

---

## 🚀 Common Development Tasks

### Adding a New Endpoint

1. **Define Pydantic model** in `backend/models.py`
2. **Create route function** in `backend/routes/`
3. **Register in main.py**: `app.include_router(router)`
4. **Test with** `/docs` endpoint

### Adding a New Database Field

1. **Update SQLAlchemy model** in `backend/models.py`
2. **Update Pydantic schemas** in `backend/models.py`
3. **Delete `test.db`** (Alembic migrations not set up)
4. **Restart backend** (creates new schema)

### Adding Frontend Feature

1. **Update `App.tsx`** with new state/handlers
2. **Add API call** using axios
3. **Update styling** in `App.css`
4. **Test in browser** at `http://localhost:5173`

---

## 🧪 Testing Endpoints

### Using curl
```bash
# GET
curl http://localhost:8000/api/items

# POST
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","description":"Test item"}'

# PUT
curl -X PUT http://localhost:8000/api/items/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'

# DELETE
curl -X DELETE http://localhost:8000/api/items/1
```

### Using FastAPI /docs
1. Go to `http://localhost:8000/docs` (Swagger UI)
2. Try out endpoints interactively
3. See request/response details

### Using Browser DevTools
1. Open Developer Tools (F12)
2. Network tab to monitor requests
3. Console tab to see errors

---

## 📝 Configuration & Environment

### Backend .env
```env
DATABASE_URL=sqlite:///./test.db
DEBUG=True
CORS_ORIGINS=["http://localhost:5173", "http://localhost:3000"]
```

### Frontend .env
```env
VITE_API_URL=http://localhost:8000
```

### Database URLs
```
SQLite (development):    sqlite:///./test.db
PostgreSQL (production): postgresql://user:password@host:5432/dbname
MySQL (production):      mysql+pymysql://user:password@host:3306/dbname
```

---

## 🔄 Development Workflow

1. **Edit code** in backend/ or frontend/
2. **Backend auto-reloads** (Uvicorn reload=True)
3. **Frontend hot-updates** (Vite HMR)
4. **Test changes** in browser (http://localhost:5173)
5. **Check errors** in terminal or browser console

### Running Without Start Scripts
```bash
# Terminal 1 - Backend
cd backend
python -m venv env
source env/bin/activate  # or env\Scripts\activate.bat on Windows
pip install -r requirements.txt
python main.py

# Terminal 2 - Frontend
cd frontend
npm install
npm run dev
```

---

## 🛠️ Debugging Tips

### Backend Debugging
```python
# Add to routes
import logging
logger = logging.getLogger(__name__)

@router.get("/")
async def get_items(db: Session = Depends(get_db)):
    logger.info("Getting items")
    items = db.query(Item).all()
    logger.debug(f"Found {len(items)} items")
    return items
```

### Frontend Debugging
```typescript
// In App.tsx
console.log('Items:', items);
console.error('API Error:', error);

// React DevTools browser extension
// Available in Chrome/Firefox
```

### Database Debugging
```bash
# Query SQLite directly
sqlite3 backend/test.db
SELECT * FROM items;
.tables
.schema items
```

---

## 📚 Additional Resources

- [ARCHITECTURE.md](ARCHITECTURE.md) - Detailed architecture
- [API.md](API.md) - Complete API reference
- [EXAMPLES.md](EXAMPLES.md) - Code examples
- [DEVELOPMENT.md](DEVELOPMENT.md) - Dev setup
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Common dev issues

---

## 🤖 For AI Agents Specifically

When analyzing or modifying this codebase:

1. **Database schema changes** require deleting test.db (no migrations)
2. **Pydantic models** must include all database fields
3. **Optional fields** can be None but must be marked Optional[]
4. **CORS** must be configured for frontend port
5. **Static files** aren't configured (only API)
6. **Authentication** isn't implemented (consider adding)
7. **Error handling** uses HTTPException with status codes
8. **Dependency injection** uses FastAPI Depends()

### Common Code Patterns to Follow

**Database queries:**
```python
# Use with Depends(get_db) in endpoint signature
db.query(Item).filter(Item.id == item_id).first()
db.add(item); db.commit()
```

**API responses:**
```python
return item  # Automatic Pydantic serialization
raise HTTPException(status_code=404, detail="Not found")
```

**Frontend state:**
```typescript
const [state, setState] = useState<Type>(initial);
useEffect(() => { /* setup */ }, []);
```

---

**Last Updated:** January 18, 2026
**Target Audience:** Developers, AI agents, technical reviewers
