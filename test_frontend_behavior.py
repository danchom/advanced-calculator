#!/usr/bin/env python3
"""
Frontend behavior test script to simulate user interactions.
Tests the calculator UI flow and state management.
"""

import requests
import time
import json
from typing import List, Dict

class CalculatorUITester:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.history = []

    def simulate_calculation_sequence(self, sequence: List[Dict]) -> bool:
        """
        Simulate a sequence of calculator button presses and verify the results.
        Each item in sequence should have: {'operation': str, 'num1': float, 'num2': float, 'expected': float}
        """
        print(f"🧪 Testing calculation sequence...")

        for i, calc in enumerate(sequence, 1):
            try:
                print(f"   {i}. Testing {calc['num1']} {calc['operation']} {calc['num2']} = {calc['expected']}")

                # Map operation names to API format
                op_map = {
                    '+': 'add',
                    '-': 'subtract',
                    '*': 'multiply',
                    '×': 'multiply',
                    '/': 'divide',
                    '÷': 'divide'
                }

                api_op = op_map.get(calc['operation'], calc['operation'])

                response = requests.post(f"{self.base_url}/calculate", json={
                    "operation": api_op,
                    "num1": calc['num1'],
                    "num2": calc['num2']
                })

                if response.status_code != 200:
                    print(f"      ❌ HTTP error: {response.status_code}")
                    return False

                result = response.json()

                if "error" in result:
                    print(f"      ❌ API error: {result['error']}")
                    return False

                actual = result["result"]
                tolerance = 1e-10

                if abs(actual - calc['expected']) > tolerance:
                    print(f"      ❌ Expected {calc['expected']}, got {actual}")
                    return False

                print(f"      ✓ Result: {actual}")

            except Exception as e:
                print(f"      ❌ Exception: {e}")
                return False

        print("   ✅ All calculations in sequence passed!")
        return True

    def test_calculator_state_management(self):
        """Test scenarios that would stress the calculator's state management."""

        print("🔄 Testing Calculator State Management")
        print("-" * 40)

        # Test 1: Basic calculation sequence
        basic_sequence = [
            {'operation': '+', 'num1': 44, 'num2': 11, 'expected': 55},
            {'operation': '-', 'num1': 55, 'num2': 11, 'expected': 44},
            {'operation': '*', 'num1': 44, 'num2': 2, 'expected': 88},
            {'operation': '/', 'num1': 88, 'num2': 4, 'expected': 22},
        ]

        if not self.simulate_calculation_sequence(basic_sequence):
            return False

        # Test 2: Decimal calculations
        print(f"\n🔢 Testing decimal precision...")
        decimal_sequence = [
            {'operation': '+', 'num1': 0.1, 'num2': 0.2, 'expected': 0.3},
            {'operation': '*', 'num1': 0.1, 'num2': 3, 'expected': 0.3},
            {'operation': '/', 'num1': 1, 'num2': 8, 'expected': 0.125},
        ]

        if not self.simulate_calculation_sequence(decimal_sequence):
            return False

        # Test 3: Large numbers
        print(f"\n📏 Testing large numbers...")
        large_sequence = [
            {'operation': '*', 'num1': 999999, 'num2': 999999, 'expected': 999998000001},
            {'operation': '+', 'num1': 1000000, 'num2': 2000000, 'expected': 3000000},
        ]

        if not self.simulate_calculation_sequence(large_sequence):
            return False

        # Test 4: Negative numbers
        print(f"\n➖ Testing negative numbers...")
        negative_sequence = [
            {'operation': '+', 'num1': -5, 'num2': 3, 'expected': -2},
            {'operation': '-', 'num1': -5, 'num2': -3, 'expected': -2},
            {'operation': '*', 'num1': -4, 'num2': -5, 'expected': 20},
            {'operation': '/', 'num1': -10, 'num2': 2, 'expected': -5},
        ]

        if not self.simulate_calculation_sequence(negative_sequence):
            return False

        print("\n✅ All state management tests passed!")
        return True

    def test_advanced_functions(self):
        """Test advanced mathematical functions."""

        print("\n🔬 Testing Advanced Functions")
        print("-" * 30)

        advanced_tests = [
            ('sqrt', 144, 12.0),
            ('square', 12, 144.0),
            ('sin', 90, 1.0),
            ('cos', 0, 1.0),
            ('tan', 45, 1.0),
            ('ln', 2.718281828459045, 1.0),
            ('log', 1000, 3.0),
            ('inverse', 0.25, 4.0),
            ('percent', 75, 0.75),
        ]

        for operation, input_val, expected in advanced_tests:
            try:
                print(f"   Testing {operation}({input_val}) = {expected}")

                response = requests.post(f"{self.base_url}/calculate/advanced", json={
                    "operation": operation,
                    "num1": input_val
                })

                if response.status_code != 200:
                    print(f"      ❌ HTTP error: {response.status_code}")
                    return False

                result = response.json()

                if "error" in result:
                    print(f"      ❌ API error: {result['error']}")
                    return False

                actual = result["result"]
                tolerance = 1e-6  # More tolerance for advanced functions

                if abs(actual - expected) > tolerance:
                    print(f"      ❌ Expected {expected}, got {actual}")
                    return False

                print(f"      ✓ Result: {actual}")

            except Exception as e:
                print(f"      ❌ Exception: {e}")
                return False

        print("   ✅ All advanced functions passed!")
        return True

    def test_error_scenarios(self):
        """Test error handling scenarios."""

        print("\n⚠️  Testing Error Scenarios")
        print("-" * 30)

        error_tests = [
            ('basic', 'divide', 10, 0, "Division by zero"),
            ('advanced', 'sqrt', -4, None, "square root of negative"),
            ('advanced', 'ln', 0, None, "logarithm of non-positive"),
            ('advanced', 'inverse', 0, None, "inverse of zero"),
        ]

        for test_type, operation, num1, num2, expected_error_text in error_tests:
            try:
                if test_type == 'basic':
                    print(f"   Testing error: {num1} {operation} {num2}")
                    response = requests.post(f"{self.base_url}/calculate", json={
                        "operation": operation,
                        "num1": num1,
                        "num2": num2
                    })
                else:
                    print(f"   Testing error: {operation}({num1})")
                    response = requests.post(f"{self.base_url}/calculate/advanced", json={
                        "operation": operation,
                        "num1": num1
                    })

                if response.status_code != 200:
                    print(f"      ❌ Unexpected HTTP error: {response.status_code}")
                    return False

                result = response.json()

                if "error" not in result:
                    print(f"      ❌ Expected error but got result: {result}")
                    return False

                error_msg = result["error"].lower()
                if expected_error_text.lower() not in error_msg:
                    print(f"      ❌ Error message doesn't contain '{expected_error_text}': {result['error']}")
                    return False

                print(f"      ✓ Correctly returned error: {result['error']}")

            except Exception as e:
                print(f"      ❌ Exception: {e}")
                return False

        print("   ✅ All error scenarios handled correctly!")
        return True

    def run_all_tests(self):
        """Run all frontend behavior tests."""
        print("🎯 Frontend Calculator Behavior Test Suite")
        print("=" * 50)

        tests = [
            self.test_calculator_state_management,
            self.test_advanced_functions,
            self.test_error_scenarios,
        ]

        passed = 0
        total = len(tests)

        for test in tests:
            try:
                if test():
                    passed += 1
                else:
                    print("❌ Test failed!")
            except Exception as e:
                print(f"❌ Test exception: {e}")

        print("\n" + "=" * 50)
        print(f"📊 Frontend Test Results:")
        print(f"✅ Passed: {passed}/{total}")
        print(f"❌ Failed: {total - passed}/{total}")

        if passed == total:
            print("🎉 All frontend behavior tests passed!")
            return True
        else:
            print("⚠️  Some frontend tests failed!")
            return False

def main():
    """Main test runner."""
    try:
        # Test if API is accessible
        response = requests.get("http://localhost:8000/history", timeout=5)
        if response.status_code != 200:
            print("❌ Calculator API is not accessible at http://localhost:8000")
            print("Please make sure the backend server is running on port 8000")
            return False

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to calculator API at http://localhost:8000")
        print("Please make sure the backend server is running on port 8000")
        return False

    tester = CalculatorUITester()
    return tester.run_all_tests()

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)