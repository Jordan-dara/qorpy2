from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Demo API", description="A simple API", version="1.0.0", docs_url="/docs", redoc_url="/redoc")    

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/api")
def main():
    import random
    num = random.random()*10
    return {"statusCode":200, "message":f"This is a random number {num}"}


class rectangle(BaseModel):
    length:int
    width:int

@app.post("/calculateArea")
def calculateArea(request:rectangle):
    # num = random.random()*10
    area = request.length * request.width
    return {"statusCode":200, "message":f"The area of the shape is {area}"}


@app.get("/api/company-list")
async def getCompanyList():
    from db import connect_db
    db_conn = connect_db()
    cursor = db_conn.cursor()
    result = await cursor.execute("SELECT * FROM QCS_USER")
    return result
