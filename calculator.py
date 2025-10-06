
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero")
    return a / b

if __name__ == "__main__":
    # Simple CLI
    import sys
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <add|sub|mul|div> a b")
        sys.exit(1)
    op, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    ops = {"add": add, "sub": sub, "mul": mul, "div": div}
    if op not in ops:
        print("Unknown operation")
        sys.exit(2)
    print(ops[op](a, b))
