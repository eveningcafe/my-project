import sys

def add(a, b):
    """Returns the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Returns the difference of two numbers (a - b)."""
    return a - b

# The main execution function
def main():
    # 1. Check for the correct number of arguments
    # Expected: [script_name, num1, operation, num2] -> total length of 4
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <number1> <operation> <number2>")
        print("Example: python calculator.py 10 add 5")
        print("Supported operations: 'add', 'sub'")
        sys.exit(1)

    # 2. Extract arguments
    # sys.argv[0] is the script name ('calculator.py')
    op1_str = sys.argv[1]
    operation = sys.argv[2].lower() # Convert to lowercase for flexible input
    op2_str = sys.argv[3]

    # 3. Convert operands to float and handle errors
    try:
        operand1 = float(op1_str)
        operand2 = float(op2_str)
    except ValueError:
        print("Error: Operands must be valid numbers (integers or floats).")
        sys.exit(1)
        
    # 4. Perform the calculation
    result = None
    if operation == 'add':
        result = add(operand1, operand2)
    elif operation == 'sub':
        result = subtract(operand1, operand2)
    else:
        print(f"Error: Unsupported operation '{operation}'. Use 'add' or 'sub'.")
        sys.exit(1)

    # 5. Output the result
    print(f"Result of {operand1} {operation} {operand2}: {result}")

if __name__ == "__main__":
    main()
