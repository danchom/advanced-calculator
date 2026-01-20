#!/bin/bash

# Calculator App Startup Script
# This script starts both the backend FastAPI server and frontend React development server

set -e  # Exit on any error

echo "🧮 Starting Calculator Application..."
echo "=================================="

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if we're in the right directory
if [ ! -f "backend/src/app.py" ]; then
    echo -e "${RED}❌ Error: backend/src/app.py not found${NC}"
    echo "Please run this script from the project root directory"
    exit 1
fi

if [ ! -f "frontend/package.json" ]; then
    echo -e "${RED}❌ Error: frontend/package.json not found${NC}"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Function to cleanup processes on exit
cleanup() {
    echo -e "\n${YELLOW}🛑 Shutting down servers...${NC}"
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
        echo -e "${BLUE}✓ Backend server stopped${NC}"
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
        echo -e "${BLUE}✓ Frontend server stopped${NC}"
    fi
    exit
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Check if virtual environment exists
if [ ! -d "env" ]; then
    echo -e "${RED}❌ Error: Virtual environment 'env' not found${NC}"
    echo "Please create a virtual environment first:"
    echo "  python3 -m venv env"
    echo "  source env/bin/activate"
    echo "  pip install fastapi pydantic uvicorn"
    exit 1
fi

# Check if node_modules exists
if [ ! -d "frontend/node_modules" ]; then
    echo -e "${YELLOW}📦 Installing frontend dependencies...${NC}"
    cd frontend
    npm install
    cd ..
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
fi

echo -e "${BLUE}🔧 Starting backend server...${NC}"

# Activate virtual environment and start backend
source env/bin/activate

# Start backend server in background using virtual environment's Python
env/bin/python -m uvicorn backend.src.app:app --reload --host 127.0.0.1 --port 8000 > backend.log 2>&1 &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Check if backend is running
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Failed to start backend server${NC}"
    echo "Backend log:"
    cat backend.log
    exit 1
fi

# Test backend connectivity
if curl -s http://localhost:8000/history >/dev/null 2>&1; then
    echo -e "${GREEN}✓ Backend server started successfully on http://localhost:8000${NC}"
else
    echo -e "${YELLOW}⚠️  Backend server started but not responding yet (may take a moment)${NC}"
fi

echo -e "${BLUE}🔧 Starting frontend server...${NC}"

# Start frontend server in background
cd frontend
npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

# Wait a moment for frontend to start
sleep 5

# Check if frontend is running
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Failed to start frontend server${NC}"
    echo "Frontend log:"
    tail -20 frontend.log
    cleanup
    exit 1
fi

echo -e "${GREEN}✓ Frontend server started successfully${NC}"

echo ""
echo -e "${GREEN}🎉 Calculator Application is now running!${NC}"
echo "=================================="
echo -e "${BLUE}📱 Frontend:${NC} http://localhost:5173"
echo -e "${BLUE}🔌 Backend API:${NC} http://localhost:8000"
echo -e "${BLUE}📚 API Documentation:${NC} http://localhost:8000/docs"
echo ""
echo -e "${YELLOW}💡 Usage:${NC}"
echo "  • Open http://localhost:5173 in your browser"
echo "  • Use mouse clicks or keyboard shortcuts"
echo "  • View calculation history on the right side"
echo ""
echo -e "${YELLOW}🎹 Keyboard Shortcuts:${NC}"
echo "  • 0-9: Number input"
echo "  • +, -, *, /: Basic operations"
echo "  • Enter or =: Calculate"
echo "  • Backspace: Delete last digit"
echo "  • Esc or Delete: Clear all"
echo ""
echo -e "${YELLOW}📊 Test the application:${NC}"
echo "  • Run tests: source env/bin/activate && python test_calculator.py"
echo ""
echo -e "${RED}🛑 To stop: Press Ctrl+C${NC}"
echo ""

# Keep the script running and monitor processes
while true; do
    # Check if backend is still running
    if ! kill -0 $BACKEND_PID 2>/dev/null; then
        echo -e "${RED}❌ Backend server stopped unexpectedly${NC}"
        echo "Backend log:"
        tail -10 backend.log
        cleanup
        exit 1
    fi

    # Check if frontend is still running
    if ! kill -0 $FRONTEND_PID 2>/dev/null; then
        echo -e "${RED}❌ Frontend server stopped unexpectedly${NC}"
        echo "Frontend log:"
        tail -10 frontend.log
        cleanup
        exit 1
    fi

    sleep 5
done