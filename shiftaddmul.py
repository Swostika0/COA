def unsigned_multiplication(multiplier, multiplicand):
    n = 4
    A = 0
    Q = multiplier
    M = multiplicand

    print("\n--- UNSIGNED MULTIPLICATION (Shift-and-Add) ---")
    print("Step\tA\tQ\tOperation")

    for i in range(1, n+1):
        if Q & 1:  # Check LSB of Q //1010 & 0001
            A = A + M
            op = f"A = A + M ({A})"
        else:
            op = "No operation"

        # Right shift (A,Q) together
        combined = (A << n) | Q    # Combine A and Q (8 bits) A= 1010 4times ls, A = 1010 0000 Q = 0011 AQ = 10100011
        combined >>= 1 #combined = combined>>1             # Logical right shift
        A = (combined >> n) & 0b1111  # Extract upper 4 bits
        Q = combined & 0b1111          # Extract lower 4 bits

        print(f"{i}\t{A:04b}\t{Q:04b}\t{op}")

    product = (A << n) | Q
    return product


# --- MAIN PROGRAM ---
try:
    multiplier = int(input("Enter 4-bit unsigned multiplier (0-15): "))
    multiplicand = int(input("Enter 4-bit unsigned multiplicand (0-15): "))

    if not (0 <= multiplier <= 15 and 0 <= multiplicand <= 15):
        raise ValueError("Inputs must be 0-15 (4-bit unsigned)")

    product = unsigned_multiplication(multiplier, multiplicand)
    print(f"\nUnsigned Multiplication Result: {multiplier} × {multiplicand} = {product} (Decimal)")
    print(f"Binary: {product:08b}")

except ValueError as e:
    print("Error:", e)