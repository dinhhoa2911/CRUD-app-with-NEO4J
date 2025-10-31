from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app import config
from app.routes import customer_route

app = FastAPI(title="FastAPI Neo4j ClassicModels")

# Cấu hình CORS (cho phép gọi từ frontend HTML/JS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # có thể thay bằng ["http://127.0.0.1:5500"] nếu dùng Live Server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Schema login
class LoginRequest(BaseModel):
    uri: str
    user: str
    password: str
    database: str = "neo4j"

# Endpoint login
@app.post("/login")
def login(body: LoginRequest):
    try:
        config.connect(body.uri, body.user, body.password, body.database)
        return {"message": "✅ Connected to Neo4j successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Middleware: chặn request nếu chưa login
@app.middleware("http")
async def check_connection(request: Request, call_next):
    if request.url.path.startswith("/login") or request.url.path.startswith("/docs") or request.url.path.startswith("/openapi.json"):
        return await call_next(request)

    if config.driver is None:
        return JSONResponse(
            status_code=401,
            content={"detail": "Please login first to connect to database"},
        )
    return await call_next(request)

# Đăng ký router CRUD
app.include_router(customer_route.router)

@app.on_event("startup")
def startup_event():
    print("🚀 FastAPI started, waiting for /login to connect Neo4j...")
