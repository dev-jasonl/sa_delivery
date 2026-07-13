from fastapi import FastAPI
import os

app = FastAPI()


@app.get("/")
def home():
    return {"hello": "this is home page"}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    port = int(os.getevt("PORT", 8080))
    import uvicorn

    uvicorn.run(host="0.0.0.0", port=port)
