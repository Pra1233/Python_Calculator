from fastapi import FastAPI, HTTPException,status
from enum import Enum
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from calculate import Calculator
from calculate import configuration as config

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Operator(str, Enum):
    add = config.OPERATOR_ADD
    subtract = config.OPERATOR_SUBTRACT
    multiply = config.OPERATOR_MULTIPLY
    divide = config.OPERATOR_DIVIDE


class CalcRequest(BaseModel):
    num1: int
    num2: int
    operator: Operator  

@app.post("/calculate")
def calculate(req: CalcRequest):
    try:
        operator = req.operator 
        if operator == config.OPERATOR_ADD:
            result = Calculator.add(req.num1, req.num2)
        elif operator == config.OPERATOR_SUBTRACT:
            result = Calculator.subtract(req.num1, req.num2)
        elif operator == config.OPERATOR_MULTIPLY:
            result = Calculator.multiplication(req.num1, req.num2)
        elif operator == config.OPERATOR_DIVIDE:
            result = Calculator.divide(req.num1, req.num2)
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid operator"
            )

        return {"result": result, "status": "success","message":"Fetched successfully"}
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve)
        )
    except Exception as e:
        print(e,"Error==")
        raise HTTPException(status_code=404,detail=str(e))
