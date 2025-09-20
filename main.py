# Test file with many type errors and warnings for pyright testing
import os
import sys
import json
import typing
from typing import Dict, List, Optional, Union, Any
from unittest.mock import Mock, patch
import unused_import_1  # Unused import warning
import unused_import_2  # Unused import warning
import unused_import_3  # Unused import warning

# Missing type annotations (errors)
def function_no_types(param1, param2, param3):
    return param1 + param2

def another_function(a, b, c, d, e):
    return a * b + c - d / e

# Type mismatches (errors)
def string_function() -> str:
    return 42  # Type mismatch

def number_function() -> int:
    return "hello"  # Type mismatch

def list_function() -> List[str]:
    return [1, 2, 3, 4]  # Type mismatch

def dict_function() -> Dict[str, int]:
    return {"a": "string", "b": "another"}  # Type mismatch

# Unknown parameter types (errors)
def test_function_1(unknown_param):
    return unknown_param.some_method()

def test_function_2(another_unknown, yet_another):
    return another_unknown + yet_another

def test_function_3(param_a, param_b, param_c):
    return param_a.method() + param_b.attribute

# Unused variables (warnings/errors depending on config)
def function_with_unused():
    unused_var_1 = "test"
    unused_var_2 = 42
    unused_var_3 = [1, 2, 3]
    unused_var_4 = {"key": "value"}
    return "done"

# More type errors
class TestClass:
    def __init__(self, param):  # Missing type annotation
        self.value = param

    def method_1(self, arg):  # Missing type annotation
        return arg + self.value

    def method_2(self, first, second, third):  # Missing type annotations
        return first * second + third

# Argument type mismatches
def expects_string(text: str) -> str:
    return text.upper()

def expects_int(num: int) -> int:
    return num * 2

def expects_list(items: List[str]) -> str:
    return ", ".join(items)

# Function calls with wrong types
result1 = expects_string(123)  # Wrong type
result2 = expects_int("hello")  # Wrong type
result3 = expects_list({"a": 1, "b": 2})  # Wrong type

# More missing annotations
def process_data(data):
    processed = []
    for item in data:
        processed.append(item.transform())
    return processed

def calculate_metrics(values):
    total = 0
    for val in values:
        total += val.amount
    return total

def handle_response(response):
    if response.success:
        return response.data
    else:
        raise Exception(response.error)

# Complex nested structures without types
def complex_function(nested_data):
    results = {}
    for key, value in nested_data.items():
        if value.type == "special":
            results[key] = value.process()
        else:
            results[key] = value.default_process()
    return results

# More unused variables
def another_function_with_unused():
    temp_var = calculate_something()
    another_temp = process_something()
    final_temp = transform_something()
    return "finished"

# Functions that don't exist (will cause errors)
def calls_nonexistent():
    return nonexistent_function()

def more_nonexistent_calls():
    result = another_fake_function()
    return result.property_that_doesnt_exist

# Missing return type annotations
def returns_complex():
    return {"data": [1, 2, 3], "meta": {"count": 3}}

def returns_nested():
    return [{"id": i, "value": i * 2} for i in range(5)]

# Attribute access on unknown types
def attribute_errors(obj):
    return obj.unknown_attribute + obj.another_attribute

def method_errors(instance):
    return instance.unknown_method() + instance.another_method()

# More type mismatches
def numeric_operations() -> int:
    return "string" + 42  # Type error

def string_operations() -> str:
    return 123 + 456  # Type error

# Assignment type mismatches
number_var: int = "string"
string_var: str = 12345
list_var: List[str] = {"key": "value"}
dict_var: Dict[str, int] = ["item1", "item2"]

# Function with many parameters missing types
def big_function(a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p):
    return a + b + c + d + e + f + g + h + i + j + k + l + m + n + o + p

# Mock objects without proper typing
mock_obj = Mock()
result_from_mock = mock_obj.some_method()  # Unknown return type

# More unused imports would be at the top, but here are unused variables
def final_unused_variables():
    unused_a = "test"
    unused_b = 42
    unused_c = [1, 2, 3]
    unused_d = {"x": "y"}
    unused_e = Mock()
    return None
