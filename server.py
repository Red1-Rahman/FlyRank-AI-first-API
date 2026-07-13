from fastapi import FastAPI

app = FastAPI()

@app.get("/api/hello")
def hello():
  return {"message": "Hello World, It's Redwan!!"}

@app.get("/api/status")
def status():
  return {"status": "OK"}
