from fastapi import FastAPI, HTTPException
from routes.email_route import router as email_router

app = FastAPI(title="API Emails")

app.include_router(email_router)