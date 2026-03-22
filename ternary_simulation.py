def balanced_ternary_adder(a, b, c_in=0):
    """
    Implements a full adder for Balanced Ternary logic (-1, 0, 1).
    This logic is used for high-efficiency, non-binary computation.
    """
    total = a + b + c_in
    
    if total > 1:
        # Carry is 1, Sum is total - 3
        return (total - 3, 1)
    elif total < -1:
        # Carry is -1, Sum is total + 3
        return (total + 3, -1)
    else:
        # No carry
        return (total, 0)

def test_adder():
    print("--- Balanced Ternary Adder Simulation ---")
    test_cases = [
        (1, 1, 0),   # 1 + 1 = 2 (in decimal). Ternary: Sum -1, Carry 1 (1*3 - 1 = 2)
        (1, 0, 0),   # 1 + 0 = 1. Ternary: Sum 1, Carry 0
        (-1, -1, 0), # -1 + -1 = -2. Ternary: Sum 1, Carry -1 (-1*3 + 1 = -2)
        (1, 1, 1)    # 1 + 1 + 1 = 3. Ternary: Sum 0, Carry 1 (1*3 + 0 = 3)
    ]
    
    for a, b, cin in test_cases:
        s, c = balanced_ternary_adder(a, b, cin)
        print(f"Input: ({a}, {b}, Cin: {cin}) -> Sum: {s}, Carry: {c}")

if __name__ == "__main__":
    test_adder()
