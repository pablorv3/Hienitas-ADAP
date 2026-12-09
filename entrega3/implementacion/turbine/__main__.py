"""python -m turbine  ->  arranca el servidor en http://127.0.0.1:8000"""
import uvicorn

from .api import crear_app

if __name__ == "__main__":
    uvicorn.run(crear_app(), host="127.0.0.1", port=8000)
