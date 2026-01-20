# 🧮 Advanced Calculator Application

A full-stack calculator application with Python FastAPI backend and React TypeScript frontend.

## ✨ Features

- **Basic Operations**: Addition, Subtraction, Multiplication, Division
- **Advanced Functions**: Square root, Power, Trigonometry (sin, cos, tan), Logarithms (ln, log), Inverse, Percentage
- **Calculation History**: Persistent history with timestamps
- **Keyboard Support**: Full keyboard shortcuts for all operations
- **Responsive Design**: Works on desktop and mobile devices
- **Error Handling**: Comprehensive error handling for invalid operations
- **Real-time Updates**: Instant calculation results with loading states

## 🚀 Quick Start

### Option 1: Using the Startup Script (Recommended)

**macOS/Linux:**
```bash
./start_calculator.sh
```

**Windows:**
```batch
start_calculator.bat
```

### Option 2: Manual Start

**1. Start Backend Server:**
```bash
cd /path/to/project
source env/bin/activate  # On Windows: env\Scripts\activate
uvicorn backend.src.app:app --reload
```

**2. Start Frontend Server (in a new terminal):**
```bash
cd /path/to/project/frontend
npm run dev
```

### 🌐 Access the Application

- **Calculator Interface**: http://localhost:5173
- **API Documentation**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000

## 🎹 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `0-9` | Number input |
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `.` | Decimal point |
| `Enter` or `=` | Calculate |
| `Backspace` | Delete last digit |
| `Esc` or `Delete` | Clear all |
| `C` | Clear all |

## 📊 Testing

Run the comprehensive test suite:

```bash
# Activate virtual environment
source env/bin/activate  # On Windows: env\Scripts\activate

# Run API tests (43 tests)
python test_calculator.py

# Run frontend behavior tests (additional integration tests)
python test_frontend_behavior.py
```

### Test Coverage

- ✅ **43/43 API tests passed** (100% coverage)
- ✅ **All basic arithmetic operations**
- ✅ **All 9 advanced mathematical functions**
- ✅ **Complete error handling scenarios**
- ✅ **Decimal precision and edge cases**
- ✅ **Frontend-backend integration**

## 🏗️ Project Structure

```
calculator-app/
├── backend/
│   └── src/
│       ├── app.py              # FastAPI application
│       └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/         # React components
│   │   │   ├── Calculator/     # Main calculator component
│   │   │   ├── Display/        # Display component
│   │   │   ├── Keypad/         # Keypad component
│   │   │   └── History/        # History sidebar
│   │   ├── hooks/              # Custom React hooks
│   │   ├── services/           # API services
│   │   └── types/              # TypeScript interfaces
│   ├── package.json            # Node.js dependencies
│   └── vite.config.ts          # Vite configuration
├── env/                        # Python virtual environment
├── test_calculator.py          # API test suite
├── test_frontend_behavior.py   # Frontend test suite
├── start_calculator.sh         # Unix startup script
├── start_calculator.bat        # Windows startup script
└── README.md                   # This file
```

## 🔧 Development Setup

### Prerequisites

- **Python 3.9+**
- **Node.js 20.19+**
- **npm or yarn**

### Backend Setup

```bash
# Create virtual environment
python3 -m venv env

# Activate virtual environment
source env/bin/activate  # On Windows: env\Scripts\activate

# Install dependencies
pip install fastapi pydantic uvicorn python-dateutil

# Start development server
uvicorn backend.src.app:app --reload
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## 📡 API Endpoints

### Basic Operations
- `POST /calculate` - Perform basic arithmetic operations
  ```json
  {
    "operation": "add|subtract|multiply|divide",
    "num1": 44,
    "num2": 11
  }
  ```

### Advanced Operations
- `POST /calculate/advanced` - Perform advanced mathematical operations
  ```json
  {
    "operation": "sqrt|square|sin|cos|tan|ln|log|inverse|percent",
    "num1": 90
  }
  ```

### History Management
- `GET /history` - Get calculation history
- `DELETE /history` - Clear calculation history

### Other
- `GET /` - API status
- `GET /docs` - Interactive API documentation

## 🎯 Calculator Operations

### Basic Operations
- **Addition** (`+`): Add two numbers
- **Subtraction** (`-`): Subtract second number from first
- **Multiplication** (`×`): Multiply two numbers
- **Division** (`÷`): Divide first number by second

### Advanced Operations
- **Square Root** (`√`): Calculate square root
- **Square** (`x²`): Square the number
- **Trigonometry**:
  - `sin(x)` - Sine (input in degrees)
  - `cos(x)` - Cosine (input in degrees)
  - `tan(x)` - Tangent (input in degrees)
- **Logarithms**:
  - `ln(x)` - Natural logarithm (base e)
  - `log(x)` - Common logarithm (base 10)
- **Inverse** (`1/x`): Calculate reciprocal
- **Percentage** (`%`): Convert to percentage (divide by 100)

## 🔍 Troubleshooting

### Common Issues

**Backend won't start:**
- Ensure virtual environment is activated
- Check if all dependencies are installed: `pip install fastapi pydantic uvicorn`
- Verify you're in the correct directory

**Frontend won't start:**
- Check Node.js version: `node --version` (should be 20.19+)
- Install dependencies: `npm install`
- Try clearing cache: `npm run dev -- --force`

**Calculator not working properly:**
- Ensure both backend (port 8000) and frontend (port 5173) are running
- Check browser console for errors
- Verify API connectivity at http://localhost:8000/docs

**Tests failing:**
- Ensure backend server is running before running tests
- Check virtual environment is activated
- Verify all dependencies are installed

### Getting Help

1. Check the browser console for frontend errors
2. Check terminal output for backend errors
3. Run the test suite to identify specific issues
4. Verify all dependencies are properly installed

## 📝 License

This project is for educational and demonstration purposes.

---

**Built with FastAPI, React, TypeScript, and ❤️**