#!/usr/bin/env python3
"""
My First Python Project
A simple Hello World program with basic functions
"""

def greet(name="World"):
    """
    Greet someone by name
    
    Args:
        name (str): The name to greet (default: "World")
    
    Returns:
        str: A greeting message
    """
    return f"Hello, {name}!"

def add(a, b):
    """
    Add two numbers
    
    Args:
        a (int/float): First number
        b (int/float): Second number
    
    Returns:
        int/float: Sum of a and b
    """
    return a + b

def main():
    """Main function to run the program"""
    print(greet())
    print(greet("GitHub"))
    print(f"2 + 3 = {add(2, 3)}")
    print(f"5.5 + 4.5 = {add(5.5, 4.5)}")

if __name__ == "__main__":
    main()
