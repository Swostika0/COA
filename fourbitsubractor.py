def full_adder(a, b, c):
    sum_bit = (a ^ b) ^ c
    carry_out = (a & b) | (b & c) | (a & c)
    return sum_bit, carry_out

def adder_4bit(binary1, binary2):
    carry = 0
    result = ''
    
    for i in range(3, -1, -1):
        a = int(binary1[i])
        b = int(binary2[i])
        
        sum_bit, carry = full_adder(a, b, carry)
        result = str(sum_bit) + result
    
    return result, str(carry)

def twos_complement(binary):
    """Calculate 2's complement of a binary number"""
    # 1's complement
    ones_comp = ''.join('1' if bit == '0' else '0' for bit in binary)
    # Add 1 to get 2's complement
    result, _ = adder_4bit(ones_comp, '0001')
    return result

# Main program
print("4-BIT BINARY SUBTRACTION USING 2'S COMPLEMENT METHOD")
print("*" * 55)

# Get input from user
A = input("Enter 4-bit binary Minuend (e.g. 1010): ")
B = input("Enter 4-bit binary Subtrahend (e.g. 1001): ")
print(f"\nMinuend (A): {A} ({int(A, 2)})")
print(f"Subtrahend (B): {B} ({int(B, 2)})")

# 2's complement of B
B_2s = twos_complement(B)
print(f"2's Complement of B(B'+1): {B_2s}")

# Add A and 2's complement of B
result_sum, carry = adder_4bit(A, B_2s)
print(f"Sum (A + B' + 1): {result_sum}, Carry-out: {carry}")

# Determine if result is positive or negative
if carry == '1':
    # Positive result (carry-out = 1)
    print(f"\nResult (A - B): {result_sum} ({int(result_sum, 2)}) (Positive)")
else:
    # Negative result (carry-out = 0), find magnitude using 2's complement
    magnitude = twos_complement(result_sum)
    print(f"\nResult (A - B): {magnitude} (-{int(magnitude, 2)}) (Negative)")