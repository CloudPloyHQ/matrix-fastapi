from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def index():
    return "<h1>cloudploy-matrix-fastapi</h1>"


@app.get("/health", response_class=PlainTextResponse)
def health():
    return "ok"
