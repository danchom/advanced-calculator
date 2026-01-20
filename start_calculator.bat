@echo off
REM Calculator App Startup Script for Windows
REM This script starts both the backend FastAPI server and frontend React development server

echo 🧮 Starting Calculator Application...
echo ==================================

REM Check if we're in the right directory
if not exist "backend\src\app.py" (
    echo ❌ Error: backend\src\app.py not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

if not exist "frontend\package.json" (
    echo ❌ Error: frontend\package.json not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "env" (
    echo ❌ Error: Virtual environment 'env' not found
    echo Please create a virtual environment first:
    echo   python -m venv env
    echo   env\Scripts\activate
    echo   pip install fastapi pydantic uvicorn
    pause
    exit /b 1
)

REM Check if node_modules exists
if not exist "frontend\node_modules" (
    echo 📦 Installing frontend dependencies...
    cd frontend
    npm install
    cd ..
    echo ✓ Frontend dependencies installed
)

echo 🔧 Starting servers...

REM Start backend in a new window
echo Starting backend server...
start "Calculator Backend" cmd /k "env\Scripts\activate && uvicorn backend.src.app:app --reload --host 127.0.0.1 --port 8000"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in a new window
echo Starting frontend server...
start "Calculator Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo 🎉 Calculator Application is starting!
echo ==================================
echo 📱 Frontend: http://localhost:5173
echo 🔌 Backend API: http://localhost:8000
echo 📚 API Documentation: http://localhost:8000/docs
echo.
echo 💡 Usage:
echo   • Open http://localhost:5173 in your browser
echo   • Use mouse clicks or keyboard shortcuts
echo   • View calculation history on the right side
echo.
echo 🎹 Keyboard Shortcuts:
echo   • 0-9: Number input
echo   • +, -, *, /: Basic operations
echo   • Enter or =: Calculate
echo   • Backspace: Delete last digit
echo   • Esc or Delete: Clear all
echo.
echo 📊 Test the application:
echo   • Run tests: env\Scripts\activate ^&^& python test_calculator.py
echo.
echo 🛑 To stop: Close the backend and frontend command windows
echo.
pause