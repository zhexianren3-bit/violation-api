from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "违章查询API"}
@app.get("/query")
def query(car: str = ""):
    return {"success": True, "violations": 0}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
