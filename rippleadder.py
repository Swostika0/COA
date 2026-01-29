def full_adder(a,b,c_in):
    sum_bit = (a ^ b ^ c_in)
    carry_out = (a & b) | (c_in & (a ^ b))
    return sum_bit,carry_out

def ripple_adder(a_bin, b_bin):
    carry = 0
    result = ""

    for i in range(3, -1, -1):
        a_bit = int(a_bin[i])
        b_bit = int(b_bin[i])
        sum_bit, carry = full_adder(a_bit,b_bit, carry)
        result = str(sum_bit) + result

    overflow = carry

    if overflow:
            result = '1' + result

    return result, overflow


a_input = input("enter first 4-bit binary number(e.g. 0101)")
b_input = input("enter second 4-bit binary number(e.g. 0111)")

sum_result, overflow = ripple_adder(a_input, b_input)
print(f"Sum (in Binary): {sum_result}")
print(f"Sum (in Decimal): {int(sum_result, 2)}")
print("oerflow occured" if  overflow else "no overflow")