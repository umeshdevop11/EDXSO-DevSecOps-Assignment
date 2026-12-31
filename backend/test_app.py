import os
os.environ.setdefault("DATABASE_URL","postgresql://demo:demo@localhost:5432/demo")
os.environ.setdefault("REDIS_URL","redis://localhost:6379/0")
os.environ.setdefault("APP_SECRET_KEY","test-secret-only")
from app import app
def test_health():
    c=app.test_client()
    r=c.get("/health")
    assert r.status_code==200 and r.json["status"]=="ok"
def test_generate_requires_identity():
    c=app.test_client()
    assert c.post("/api/generate",json={"duration_seconds":30}).status_code==401
