def full_subtractor(A, B, Bin):
    Diff = A ^ B ^ Bin
    Bout = ((~A & 1) & B) | (((~A & 1) ^ B) & Bin)
    return Diff, Bout


def ripple_subtractor(A_bin, B_bin):
    Bin = 0
    result = ""

    # Right to left (LSB → MSB)
    for i in range(3, -1, -1):
        A_bit = int(A_bin[i])
        B_bit = int(B_bin[i])
        Diff, Bin = full_subtractor(A_bit, B_bit, Bin)
        result = str(Diff) + result

    return result, Bin  # Bin final borrow (underflow)

# Inputs
A_input = input("Enter first 4-bit binary number (minuend): ")
B_input = input("Enter second 4-bit binary number (subtrahend): ")

diff_result, borrow_out = ripple_subtractor(A_input, B_input)

print("Difference (Binary):", diff_result)
print("Difference (Decimal):", int(diff_result, 2))
print("Underflow occurred" if borrow_out else "No underflow")
