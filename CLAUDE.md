# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple Python FastAPI calculator service project, likely used for learning or testing purposes. The project consists of a basic web API that performs arithmetic operations and a simple date printing utility.

## Setup and Dependencies

### Virtual Environment
The project uses a Python 3.9 virtual environment located in the `env/` directory:

```bash
# Activate the virtual environment
source env/bin/activate
```

### Dependencies Issue
**Important**: The project has a dependency mismatch. The `src/requirements.txt` file is incomplete and missing FastAPI and related dependencies that are actually used in the code.

To install the actual dependencies needed:

```bash
pip install fastapi pydantic uvicorn
```

Current requirements.txt only lists:
- `python-dateutil==2.8.2`
- `six==1.16.0`

## Development Commands

### Running the FastAPI Application
```bash
# First activate the virtual environment and install dependencies
source env/bin/activate
pip install fastapi pydantic uvicorn

# Run the FastAPI server with auto-reload
uvicorn src.app:app --reload

# Alternative: Run without auto-reload
uvicorn src.app:app
```

### Running the Date Utility
```bash
python src/hello.py
```

## Architecture

### Code Structure
```
src/
├── app.py          # FastAPI calculator application
├── hello.py        # Simple date printing utility
└── requirements.txt # Incomplete dependency list
```

### FastAPI Application (`src/app.py`)
- Single POST endpoint: `/calculate`
- Accepts JSON requests with: `operation`, `num1`, `num2`
- Supported operations: "add", "subtract", "multiply", "divide"
- Uses Pydantic `CalculationRequest` model for request validation
- Returns JSON responses with either `{"result": value}` or `{"error": message}`
- Includes basic error handling for division by zero and invalid operations

### API Usage Example
```bash
curl -X POST "http://localhost:8000/calculate" \
     -H "Content-Type: application/json" \
     -d '{"operation": "add", "num1": 5, "num2": 3}'
```

## Key Development Notes

1. **Dependency Management**: Before working on the FastAPI application, ensure FastAPI, Pydantic, and Uvicorn are installed in the virtual environment.

2. **Project Status**: This is an incomplete project missing proper dependency management and development infrastructure (no tests, linting, or CI/CD).

3. **Entry Points**: The main application entry point is `src/app.py` using the FastAPI framework.