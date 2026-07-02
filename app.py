from router import upload
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine



app = FastAPI(title= "Invoice Parsing Agent")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router)