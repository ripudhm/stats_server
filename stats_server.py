from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import random
import pandas as pd

app = FastAPI()

# 🔥 Allow browser to fetch from index.html
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return FileResponse("index.html")  # make sure index.html is in the same folder

@app.get("/data")
def get_data():
    df = pd.read_csv("ribbon_data.csv")      # CSV must be in same folder as server.py
    data = df.to_dict(orient="records")
    return JSONResponse(data)

if __name__ == "__main__":
    import uvicorn
    import os

    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)



