#!/usr/bin/env python3
"""
Comprehensive test script for the calculator API.
Tests all simple arithmetic and advanced mathematical operations.
"""

import requests
import json
import sys
from typing import Dict, Any, Optional

BASE_URL = "http://localhost:8000"

class CalculatorTester:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.errors = []

    def test_basic_operation(self, operation: str, num1: float, num2: float, expected: float, tolerance: float = 1e-10) -> bool:
        """Test a basic arithmetic operation."""
        try:
            response = requests.post(f"{BASE_URL}/calculate", json={
                "operation": operation,
                "num1": num1,
                "num2": num2
            })

            if response.status_code != 200:
                self.errors.append(f"HTTP {response.status_code} for {operation}({num1}, {num2})")
                return False

            result = response.json()

            if "error" in result:
                self.errors.append(f"API error for {operation}({num1}, {num2}): {result['error']}")
                return False

            actual = result["result"]
            if abs(actual - expected) > tolerance:
                self.errors.append(f"{operation}({num1}, {num2}): expected {expected}, got {actual}")
                return False

            print(f"✓ {operation}({num1}, {num2}) = {actual}")
            return True

        except Exception as e:
            self.errors.append(f"Exception for {operation}({num1}, {num2}): {str(e)}")
            return False

    def test_advanced_operation(self, operation: str, num: float, expected: float, tolerance: float = 1e-6) -> bool:
        """Test an advanced mathematical operation."""
        try:
            response = requests.post(f"{BASE_URL}/calculate/advanced", json={
                "operation": operation,
                "num1": num
            })

            if response.status_code != 200:
                self.errors.append(f"HTTP {response.status_code} for {operation}({num})")
                return False

            result = response.json()

            if "error" in result:
                self.errors.append(f"API error for {operation}({num}): {result['error']}")
                return False

            actual = result["result"]
            if abs(actual - expected) > tolerance:
                self.errors.append(f"{operation}({num}): expected {expected}, got {actual}")
                return False

            print(f"✓ {operation}({num}) = {actual}")
            return True

        except Exception as e:
            self.errors.append(f"Exception for {operation}({num}): {str(e)}")
            return False

    def test_error_case(self, operation: str, num1: float, num2: Optional[float] = None, expected_error: str = None) -> bool:
        """Test that an operation properly returns an error."""
        try:
            if num2 is not None:
                # Basic operation
                response = requests.post(f"{BASE_URL}/calculate", json={
                    "operation": operation,
                    "num1": num1,
                    "num2": num2
                })
            else:
                # Advanced operation
                response = requests.post(f"{BASE_URL}/calculate/advanced", json={
                    "operation": operation,
                    "num1": num1
                })

            if response.status_code != 200:
                self.errors.append(f"HTTP {response.status_code} for error case {operation}")
                return False

            result = response.json()

            if "error" not in result:
                self.errors.append(f"Expected error for {operation}, but got result: {result}")
                return False

            print(f"✓ {operation} properly returned error: {result['error']}")
            return True

        except Exception as e:
            self.errors.append(f"Exception for error case {operation}: {str(e)}")
            return False

    def run_test(self, test_func, *args, **kwargs):
        """Run a single test and update counters."""
        if test_func(*args, **kwargs):
            self.passed += 1
        else:
            self.failed += 1

    def run_all_tests(self):
        """Run comprehensive test suite."""
        print("🧮 Starting Calculator API Test Suite")
        print("=" * 50)

        # Test basic arithmetic operations
        print("\n📊 Testing Basic Arithmetic Operations:")
        print("-" * 40)

        # Addition tests
        self.run_test(self.test_basic_operation, "add", 5, 3, 8)
        self.run_test(self.test_basic_operation, "add", -5, 3, -2)
        self.run_test(self.test_basic_operation, "add", 0, 0, 0)
        self.run_test(self.test_basic_operation, "add", 44, 11, 55)

        # Subtraction tests
        self.run_test(self.test_basic_operation, "subtract", 10, 3, 7)
        self.run_test(self.test_basic_operation, "subtract", 3, 10, -7)
        self.run_test(self.test_basic_operation, "subtract", 0, 5, -5)

        # Multiplication tests
        self.run_test(self.test_basic_operation, "multiply", 6, 7, 42)
        self.run_test(self.test_basic_operation, "multiply", -3, 4, -12)
        self.run_test(self.test_basic_operation, "multiply", 0, 100, 0)

        # Division tests
        self.run_test(self.test_basic_operation, "divide", 44, 11, 4.0)
        self.run_test(self.test_basic_operation, "divide", 15, 3, 5.0)
        self.run_test(self.test_basic_operation, "divide", 7, 2, 3.5)
        self.run_test(self.test_basic_operation, "divide", -10, 2, -5.0)

        # Test advanced mathematical functions
        print("\n🔬 Testing Advanced Mathematical Operations:")
        print("-" * 45)

        import math

        # Square root tests
        self.run_test(self.test_advanced_operation, "sqrt", 16, 4.0)
        self.run_test(self.test_advanced_operation, "sqrt", 25, 5.0)
        self.run_test(self.test_advanced_operation, "sqrt", 2, math.sqrt(2))

        # Square tests
        self.run_test(self.test_advanced_operation, "square", 5, 25.0)
        self.run_test(self.test_advanced_operation, "square", -3, 9.0)
        self.run_test(self.test_advanced_operation, "square", 0, 0.0)

        # Trigonometric tests (using degrees)
        self.run_test(self.test_advanced_operation, "sin", 0, 0.0)
        self.run_test(self.test_advanced_operation, "sin", 90, 1.0)
        self.run_test(self.test_advanced_operation, "cos", 0, 1.0)
        self.run_test(self.test_advanced_operation, "cos", 180, -1.0)
        self.run_test(self.test_advanced_operation, "tan", 0, 0.0)
        self.run_test(self.test_advanced_operation, "tan", 45, 1.0)

        # Logarithm tests
        self.run_test(self.test_advanced_operation, "ln", math.e, 1.0)
        self.run_test(self.test_advanced_operation, "ln", 1, 0.0)
        self.run_test(self.test_advanced_operation, "log", 10, 1.0)
        self.run_test(self.test_advanced_operation, "log", 100, 2.0)

        # Inverse tests
        self.run_test(self.test_advanced_operation, "inverse", 4, 0.25)
        self.run_test(self.test_advanced_operation, "inverse", -2, -0.5)

        # Percentage tests
        self.run_test(self.test_advanced_operation, "percent", 50, 0.5)
        self.run_test(self.test_advanced_operation, "percent", 100, 1.0)

        # Test error cases
        print("\n⚠️  Testing Error Cases:")
        print("-" * 25)

        # Division by zero
        self.run_test(self.test_error_case, "divide", 5, 0)

        # Square root of negative number
        self.run_test(self.test_error_case, "sqrt", -4)

        # Logarithm of zero or negative
        self.run_test(self.test_error_case, "ln", 0)
        self.run_test(self.test_error_case, "ln", -1)
        self.run_test(self.test_error_case, "log", 0)

        # Inverse of zero
        self.run_test(self.test_error_case, "inverse", 0)

        # Test decimal operations
        print("\n🔢 Testing Decimal Operations:")
        print("-" * 30)

        self.run_test(self.test_basic_operation, "add", 0.1, 0.2, 0.3, 1e-10)
        self.run_test(self.test_basic_operation, "multiply", 0.1, 0.1, 0.01)
        self.run_test(self.test_basic_operation, "divide", 1, 3, 0.3333333333333333)

        # Print summary
        print("\n" + "=" * 50)
        print(f"📈 Test Results Summary:")
        print(f"✅ Passed: {self.passed}")
        print(f"❌ Failed: {self.failed}")
        print(f"📊 Total: {self.passed + self.failed}")

        if self.failed > 0:
            print(f"\n❌ Errors found:")
            for i, error in enumerate(self.errors, 1):
                print(f"   {i}. {error}")
            return False
        else:
            print("\n🎉 All tests passed!")
            return True

def main():
    """Main test runner."""
    try:
        # Test if API is accessible
        response = requests.get(f"{BASE_URL}/history", timeout=5)
        if response.status_code != 200:
            print(f"❌ Calculator API is not accessible at {BASE_URL}")
            print("Please make sure the backend server is running on port 8000")
            sys.exit(1)

    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to calculator API at {BASE_URL}")
        print("Please make sure the backend server is running on port 8000")
        sys.exit(1)

    tester = CalculatorTester()
    success = tester.run_all_tests()

    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()