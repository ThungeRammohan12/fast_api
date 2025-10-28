from fastapi import FastAPI
import models
from database import engine
from routes import router

app = FastAPI(title="AI Campus Assistant Chatbot - FastAPI Version")

# Create DB tables
models.Base.metadata.create_all(bind=engine)

# Include routes
app.include_router(router)
