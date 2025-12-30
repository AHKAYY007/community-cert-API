import uvicorn
from fastapi import FastAPI
from app.router import router as certificate_router


app = FastAPI(
    title="Certificate API for the Postman Student Community",
    description="An API to generate certificates based on user data.",
    version="1.0.0",
)

app.include_router(certificate_router)


@app.get("/")
async def read_root():
    return {
        "message": "Welcome to the Certificate Generation API"
    }



if __name__ == "__main__":
    uvicorn.run(
        app,
        host='0.0.0.0',
        port=8000,
    )
