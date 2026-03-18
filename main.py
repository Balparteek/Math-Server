from fastmcp import FastMCP

mcp = FastMCP("math-server")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers"""
    c = a + b
    return c

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract two numbers"""
    c = a - b
    return c

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    c = a * b
    return c

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    c = a / b
    return c

@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent"""
    return base ** exponent

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)