from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import math

app = FastAPI(title="Calculator API", description="A calculator service with history support")

# Add CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for calculation history (in production, use a database)
calculation_history = []

class CalculationRequest(BaseModel):
    operation: str
    num1: float
    num2: float

class FibonacciRequest(BaseModel):
    n: int

class AdvancedCalculationRequest(BaseModel):
    operation: str
    num1: float
    num2: Optional[float] = None

class HistoryEntry(BaseModel):
    id: str
    operation: str
    operands: List[float]
    result: float
    timestamp: datetime
    expression: str

class HistoryResponse(BaseModel):
    history: List[HistoryEntry]

def fibonacci(n: int) -> int:
    """
    Calculate the nth Fibonacci number using iterative approach.
    Returns 0 for n=0, 1 for n=1, and the nth Fibonacci number for n>=2.
    """
    if n < 0:
        raise ValueError("Fibonacci number is not defined for negative numbers")
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

def add_to_history(operation: str, operands: List[float], result: float, expression: str):
    """Add a calculation to the history"""
    entry = HistoryEntry(
        id=str(len(calculation_history) + 1),
        operation=operation,
        operands=operands,
        result=result,
        timestamp=datetime.now(),
        expression=expression
    )
    calculation_history.append(entry)
    # Keep only the last 50 calculations
    if len(calculation_history) > 50:
        calculation_history.pop(0)

@app.get("/")
def root():
    return {"message": "Calculator API is running", "docs": "/docs"}

@app.post("/calculate")
def calculate(request: CalculationRequest):
    try:
        if request.operation == "add":
            result = request.num1 + request.num2
            expression = f"{request.num1} + {request.num2}"
        elif request.operation == "subtract":
            result = request.num1 - request.num2
            expression = f"{request.num1} - {request.num2}"
        elif request.operation == "multiply":
            result = request.num1 * request.num2
            expression = f"{request.num1} × {request.num2}"
        elif request.operation == "divide":
            if request.num2 == 0:
                return {"error": "Division by zero is not allowed."}
            result = request.num1 / request.num2
            expression = f"{request.num1} ÷ {request.num2}"
        else:
            return {"error": "Invalid operation."}

        # Add to history
        add_to_history(request.operation, [request.num1, request.num2], result, expression)

        return {"result": result, "expression": expression}
    except Exception as e:
        return {"error": f"Calculation error: {str(e)}"}

@app.post("/calculate/advanced")
def calculate_advanced(request: AdvancedCalculationRequest):
    try:
        operation = request.operation.lower()
        num1 = request.num1
        num2 = request.num2

        if operation == "sqrt":
            if num1 < 0:
                return {"error": "Cannot calculate square root of negative number"}
            result = math.sqrt(num1)
            expression = f"√{num1}"
            operands = [num1]
        elif operation == "square":
            result = num1 ** 2
            expression = f"{num1}²"
            operands = [num1]
        elif operation == "power":
            if num2 is None:
                return {"error": "Power operation requires two numbers"}
            result = num1 ** num2
            expression = f"{num1}^{num2}"
            operands = [num1, num2]
        elif operation == "sin":
            result = math.sin(math.radians(num1))
            expression = f"sin({num1}°)"
            operands = [num1]
        elif operation == "cos":
            result = math.cos(math.radians(num1))
            expression = f"cos({num1}°)"
            operands = [num1]
        elif operation == "tan":
            result = math.tan(math.radians(num1))
            expression = f"tan({num1}°)"
            operands = [num1]
        elif operation == "log":
            if num1 <= 0:
                return {"error": "Cannot calculate logarithm of non-positive number"}
            result = math.log10(num1)
            expression = f"log({num1})"
            operands = [num1]
        elif operation == "ln":
            if num1 <= 0:
                return {"error": "Cannot calculate natural logarithm of non-positive number"}
            result = math.log(num1)
            expression = f"ln({num1})"
            operands = [num1]
        elif operation == "inverse":
            if num1 == 0:
                return {"error": "Cannot calculate inverse of zero"}
            result = 1 / num1
            expression = f"1/{num1}"
            operands = [num1]
        elif operation == "percent":
            result = num1 / 100
            expression = f"{num1}%"
            operands = [num1]
        else:
            return {"error": f"Invalid advanced operation: {operation}"}

        # Add to history
        add_to_history(operation, operands, result, expression)

        return {"result": result, "expression": expression}
    except Exception as e:
        return {"error": f"Calculation error: {str(e)}"}

@app.get("/history")
def get_history():
    return {"history": calculation_history}

@app.delete("/history")
def clear_history():
    calculation_history.clear()
    return {"message": "History cleared successfully"}

@app.post("/fibonacci")
def calculate_fibonacci(request: FibonacciRequest):
    try:
        result = fibonacci(request.n)
        expression = f"F({request.n})"
        add_to_history("fibonacci", [float(request.n)], float(result), expression)
        return {"result": result, "n": request.n, "expression": expression}
    except ValueError as e:
        return {"error": str(e)}