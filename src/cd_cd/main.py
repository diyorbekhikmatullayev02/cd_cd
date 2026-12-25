from fastapi import FastAPI


app = FastAPI()


@app.get("/", tags=["health"])
def read_root() -> dict[str, str]:
    return {"message": "Hello World"}


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
