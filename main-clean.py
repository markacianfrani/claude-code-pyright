# Clean version (no errors)
from typing import List, Dict

def add(a: int, b: int) -> int:
    return a + b

def process(data: str) -> str:
    return data.upper()

def get_name() -> str:
    return "Alice"

def get_age() -> int:
    return 25

def greet(name: str) -> str:
    return f"Hello {name}"

result = greet("Bob")

def example() -> str:
    return "done"

def calculate(x: int, y: int, z: int) -> int:
    return x * y + z

def safe_access(obj: Dict[str, str]) -> str:
    return obj.get("name", "Unknown")
