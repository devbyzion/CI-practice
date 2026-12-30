from fastapi import FastAPI, HTTPException

from calc import add, divide, multiply, subtract

calc_app = FastAPI()


@calc_app.get("/add")
def add_t(a: int, b: int):
    return {"adding": add(a, b)}


@calc_app.get("/divide")
def divide_t(a: float, b: float):
    try:
        return {"dividing": divide(a, b)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@calc_app.get("/multiply")
def multi(a: int, b: int):
    return {"multiplying": multiply(a, b)}


@calc_app.get("/subtract")
def sub(a: int, b: int):
    return {"subtracting": subtract(a, b)}
