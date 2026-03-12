from fastapi import FastAPI
from routes.hello import router as hello_router

app = FastAPI(
    title="Hello FastAPI Service",
    version="1.0.0"
)

# include routes
app.include_router(hello_router)


@app.get("/")
def root():
    return {"message": "API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "hello-gtech.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )