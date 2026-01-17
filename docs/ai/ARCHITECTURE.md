# Architecture Overview

Deep dive into the application architecture.

---

## System Architecture

### High-Level Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER BROWSER                              │
│                  (localhost:5173)                            │
│  ┌────────────────────────────────────────────────────────┐ │
│  │          React Frontend (React 18.2.0)                 │ │
│  │  ┌──────────────────────────────────────────────────┐  │ │
│  │  │  App Component                                   │  │ │
│  │  │  - State management (useState)                  │  │ │
│  │  │  - Effect hooks (useEffect)                     │  │ │
│  │  │  - Event handlers                               │  │ │
│  │  │  - Form rendering                               │  │ │
│  │  └──────────────────────────────────────────────────┘  │ │
│  │                      ↕ Axios HTTP                      │ │
│  │  ┌──────────────────────────────────────────────────┐  │ │
│  │  │  Vite Dev Server (Port 5173)                     │  │ │
│  │  │  - Hot Module Replacement (HMR)                 │  │ │
│  │  │  - CORS proxy to backend:8000                   │  │ │
│  │  │  - TypeScript compilation                       │  │ │
│  │  └──────────────────────────────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTP Requests/Responses
                           │ (JSON over HTTP)
                           ↓
         ┌──────────────────────────────────────┐
         │  CORS Middleware                     │
         │  (FastAPI CORSMiddleware)            │
         │  Allows localhost:5173 → 8000        │
         └────────────┬─────────────────────────┘
                      │
         ┌────────────↓──────────────────────┐
         │    FastAPI Backend (Port 8000)    │
         │    (FastAPI 0.109.0)              │
         │  ┌──────────────────────────────┐ │
         │  │ Routing Layer                │ │
         │  │ - main.py: Entry point       │ │
         │  │ - routes/items.py: CRUD      │ │
         │  │ - routes/health.py: Health   │ │
         │  │ - Uvicorn ASGI server        │ │
         │  └──────────────────────────────┘ │
         │                ↕                   │
         │  ┌──────────────────────────────┐ │
         │  │ ORM Layer (SQLAlchemy 2.0)   │ │
         │  │ - models.py: Item model      │ │
         │  │ - database.py: Session mgmt  │ │
         │  │ - Dependency injection       │ │
         │  └──────────────────────────────┘ │
         │                ↕                   │
         │  ┌──────────────────────────────┐ │
         │  │ Schema Validation (Pydantic) │ │
         │  │ - ItemCreate                 │ │
         │  │ - ItemUpdate                 │ │
         │  │ - ItemResponse               │ │
         │  └──────────────────────────────┘ │
         └────────────┬──────────────────────┘
                      │ SQL Queries
                      ↓
         ┌──────────────────────────────────┐
         │    SQLite Database               │
         │    (test.db)                     │
         │  ┌──────────────────────────────┐│
         │  │ Items Table                  ││
         │  │ - id (PK)                    ││
         │  │ - title (indexed)            ││
         │  │ - description                ││
         │  │ - completed                  ││
         │  │ - created_at                 ││
         │  │ - updated_at                 ││
         │  └──────────────────────────────┘│
         └──────────────────────────────────┘
```

---

## Monorepo Structure

```
FastAPI/
│
├── backend/                       # Backend directory
│   ├── main.py                   # FastAPI app entry point
│   ├── database.py               # Database configuration
│   ├── models.py                 # SQLAlchemy + Pydantic models
│   ├── requirements.txt           # Python dependencies
│   ├── .env                      # Environment variables
│   ├── .gitignore                # Git ignore rules
│   ├── test.db                   # SQLite database (auto-created)
│   └── routes/                   # API route handlers
│       ├── __init__.py
│       ├── items.py              # CRUD endpoints
│       └── health.py             # Health check
│
├── frontend/                      # Frontend directory
│   ├── src/                      # Source code
│   │   ├── main.tsx              # React entry point
│   │   ├── App.tsx               # Main component
│   │   ├── App.css               # Component styles
│   │   └── index.css             # Global styles
│   ├── public/                   # Static assets
│   ├── package.json              # npm dependencies
│   ├── vite.config.ts            # Vite configuration
│   ├── tsconfig.json             # TypeScript config
│   ├── index.html                # HTML template
│   └── node_modules/             # npm packages (auto-created)
│
├── docs/                         # Documentation
│   ├── user/                     # User documentation
│   ├── ai/                       # Developer documentation
│   └── shared/                   # Shared references
│
├── env/                          # Python venv (auto-created)
│
├── .gitignore                    # Git ignore (root)
├── README.md                     # Project README
├── start.bat                     # Windows startup script
├── start.sh                      # Mac/Linux startup script
├── start.py                      # Cross-platform startup
├── stop.bat                      # Windows stop script
└── stop.sh                       # Mac/Linux stop script
```

---

## Component Architecture

### Backend Components

#### 1. **main.py** - Entry Point
```python
# Responsibilities:
- Create FastAPI app instance
- Configure CORS middleware
- Include route handlers
- Set up lifespan context
- Start Uvicorn server
```

**Key Pattern:**
```python
app = FastAPI()
app.add_middleware(CORSMiddleware, ...)
app.include_router(items_router)
app.include_router(health_router)
```

#### 2. **database.py** - Database Configuration
```python
# Responsibilities:
- Define database URL
- Create SQLAlchemy engine
- Create session factory
- Provide dependency for sessions
```

**Key Pattern:**
```python
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

#### 3. **models.py** - Data Models
```python
# Responsibilities:
- Define Item SQLAlchemy model
- Define Pydantic request/response schemas
- Handle relationships and constraints
```

**Key Pattern:**
```python
class Item(Base):  # SQLAlchemy ORM model
    __tablename__ = "items"
    id: int
    title: str
    # ... fields ...

class ItemCreate(BaseModel):  # Request schema
    title: str
    description: Optional[str]

class ItemResponse(BaseModel):  # Response schema
    id: int
    title: str
    # ... fields ...
```

#### 4. **routes/** - API Handlers
```python
# Responsibilities:
- Define HTTP endpoints
- Handle request/response
- Call database operations
- Return appropriate status codes
```

**Key Pattern:**
```python
@router.get("/items")
async def list_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

@router.post("/items")
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
```

### Frontend Components

#### 1. **main.tsx** - Entry Point
```typescript
// Responsibilities:
- Mount React app to DOM
- Initialize React router (if using)
- Set up global providers
```

#### 2. **App.tsx** - Main Component
```typescript
// Responsibilities:
- Manage application state (items list)
- Handle API communication
- Render UI components
- Handle user events
```

**Key Pattern:**
```typescript
export default function App() {
    const [items, setItems] = useState<Item[]>([]);
    
    useEffect(() => {
        // Fetch items on mount
    }, []);
    
    // Event handlers
    const handleAdd = async (title) => { ... }
    const handleToggle = async (id) => { ... }
    const handleDelete = async (id) => { ... }
    
    // Render items...
}
```

#### 3. **Styling** - CSS
```css
/* Responsibilities:
   - Component styling (App.css)
   - Global styles (index.css)
   - Responsive design
*/
```

---

## Data Flow Patterns

### Create Item Flow

```
1. User enters title in form
   └─→ 2. onClick handler triggers
       └─→ 3. handleAdd() function called
           └─→ 4. axios.post() to /api/items
               └─→ 5. Backend receives request
                   └─→ 6. Pydantic validates (ItemCreate)
                       └─→ 7. Create Item instance
                           └─→ 8. db.add() + db.commit()
                               └─→ 9. Return ItemResponse
                                   └─→ 10. Frontend receives response
                                       └─→ 11. setItems() updates state
                                           └─→ 12. Component re-renders
                                               └─→ 13. New item visible
```

### List Items Flow

```
1. Component mounts (useEffect)
   └─→ 2. axios.get() to /api/items
       └─→ 3. Backend queries database
           └─→ 4. Return list of ItemResponse
               └─→ 5. Frontend receives response
                   └─→ 6. setItems() updates state
                       └─→ 7. Component re-renders
                           └─→ 8. Items displayed in list
```

### Update Item Flow

```
1. User clicks checkbox
   └─→ 2. onChange handler triggers
       └─→ 3. handleToggle(id) called
           └─→ 4. axios.put() to /api/items/{id}
               └─→ 5. Backend receives ItemUpdate
                   └─→ 6. Query item by ID
                       └─→ 7. Update fields + db.commit()
                           └─→ 8. Return updated ItemResponse
                               └─→ 9. Frontend updates state
                                   └─→ 10. Component re-renders
```

---

## Request/Response Cycle

### HTTP Request Structure
```
POST /api/items HTTP/1.1
Host: localhost:8000
Content-Type: application/json
Origin: http://localhost:5173

{
    "title": "My Item",
    "description": "Details"
}
```

### HTTP Response Structure
```
HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 1,
    "title": "My Item",
    "description": "Details",
    "completed": false,
    "created_at": "2024-01-18T10:30:00",
    "updated_at": "2024-01-18T10:30:00"
}
```

---

## Error Handling Flow

### Error Scenarios

**Validation Error (400):**
```python
# Frontend sends invalid data
# Backend Pydantic raises ValidationError
# FastAPI returns 400 with details
```

**Not Found Error (404):**
```python
@router.get("/items/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item
```

**Server Error (500):**
```python
# Database connection fails
# Unhandled exception in route
# FastAPI returns 500
```

---

## Database Schema

### Items Table

```sql
CREATE TABLE items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX ix_items_title ON items(title);
```

### Indexes
- `ix_items_title` - On title field for faster searches

---

## Dependency Injection Pattern

FastAPI uses dependency injection for:

1. **Database sessions:**
   ```python
   async def get_items(db: Session = Depends(get_db)):
       return db.query(Item).all()
   ```

2. **Query parameters:**
   ```python
   async def search(q: str = Query(None)):
       # q is auto-parsed from query string
   ```

3. **Path parameters:**
   ```python
   async def get_item(item_id: int = Path(...)):
       # item_id is auto-parsed from path
   ```

---

## Scalability Considerations

### Current Limitations
- SQLite (single-user, local only)
- No authentication/authorization
- No caching layer
- No pagination implemented
- All data in memory briefly

### Scaling Path

**Phase 1: Authentication**
```python
# Add JWT tokens
# Protect routes with @app.get(dependencies=[Depends(verify_token)])
```

**Phase 2: Database**
```python
# Migrate to PostgreSQL
# DATABASE_URL = "postgresql://user:pass@localhost/dbname"
```

**Phase 3: Caching**
```python
# Add Redis
# Cache frequently accessed items
```

**Phase 4: Async**
```python
# Convert blocking operations to async
# Use asyncpg instead of psycopg2
```

**Phase 5: Deployment**
```python
# Production ASGI server (Gunicorn)
# Load balancer (Nginx)
# Database backups
# Monitoring (Prometheus, Grafana)
```

---

## Performance Characteristics

### Latency
- Database query: <1ms
- HTTP request roundtrip: 5-20ms
- React render: <100ms
- **Total end-to-end: 20-150ms**

### Throughput
- Current: ~100 requests/sec (SQLite, single process)
- With PostgreSQL: ~1000 requests/sec
- With multiple workers: ~10,000 requests/sec

### Memory
- Python process: ~50-100 MB
- Node.js dev server: ~150-200 MB
- Browser: Minimal overhead
- Database file: Grows with data (1000 items ≈ 50KB)

---

## Security Architecture

### Current Implementation
- CORS only allows localhost origins
- No authentication (not needed for demo)
- HTTPS not configured (local only)

### Production Recommendations
1. **HTTPS/TLS** - Use SSL certificates
2. **Authentication** - JWT or OAuth2
3. **Authorization** - Role-based access control
4. **Input validation** - Already done by Pydantic
5. **Rate limiting** - Prevent abuse
6. **SQL injection** - Prevented by SQLAlchemy ORM
7. **CORS** - Whitelist specific origins

---

## Extension Points

### Adding Features

**New Endpoint:**
1. Create handler in `routes/`
2. Include router in `main.py`
3. Test with `/docs`

**New Database Field:**
1. Update SQLAlchemy model
2. Update Pydantic schemas
3. Delete `test.db` (no migrations)
4. Restart backend

**New Frontend Component:**
1. Create component file
2. Import in `App.tsx`
3. Render in component
4. Add styling in CSS

---

**Last Updated:** January 18, 2026
**Target Audience:** Developers, AI agents, architects
