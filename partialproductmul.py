# Function to generate partial product
def partial_product(A, bit, shift):
    if bit == '1':
        return A + '0' * shift
    else:
        return '0' * (len(A) + shift)

# Function to add two binary numbers
def binary_add(a, b):
    max_len = max(len(a), len(b))
    a = a.zfill(max_len)
    b = b.zfill(max_len)

    result = ''
    carry = 0

    for i in range(max_len - 1, -1, -1):
        total = carry + int(a[i]) + int(b[i])
        result = str(total % 2) + result
        carry = total // 2

    if carry:
        result = '1' + result

    return result

# -------- MAIN PROGRAM --------

A = input("Enter 4-bit Multiplicand (A): ")
B = input("Enter 4-bit Multiplier (B): ")

print("\nMultiplicand (A):", A, "(", int(A, 2), ")")
print("Multiplier   (B):", B, "(", int(B, 2), ")")

# Generate partial products
pp0 = partial_product(A, B[3], 0)
pp1 = partial_product(A, B[2], 1)
pp2 = partial_product(A, B[1], 2)
pp3 = partial_product(A, B[0], 3)

print("\nPartial Products:")
print("PP0 (A × b0):", pp0)
print("PP1 (A × b1):", pp1)
print("PP2 (A × b2):", pp2)
print("PP3 (A × b3):", pp3)

# Add partial products
sum1 = binary_add(pp0, pp1)
sum2 = binary_add(sum1, pp2)
final_result = binary_add(sum2, pp3)

print("\nFinal Binary Result:", final_result)
print("Final Decimal Result:", int(final_result, 2))
