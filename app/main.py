from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
# from fastapi.responses import RedirectResponse  # pyright: ignore[reportMissingImports]

app = FastAPI(
    title="Northwind Enterprise RAG",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "service": "Northwind Enterprise RAG",
        "status": "ok",
        "health": "/health",
    }


# @app.get("//docs", include_in_schema=False)
# def double_slash_docs():
#     return RedirectResponse(url="/docs", status_code=307)


@app.get("/health")
def health():
    return {"status": "ok"}
