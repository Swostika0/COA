def full_adder(a,b,c_in):
    sum_bit = (a ^ b ^ c_in)
    carry_out = (a & b) | (c_in & (a ^ b))
    return sum_bit,carry_out

a = int(input("enter bit a (0 or 1): "))
b = int(input("enter bit b (0 or 1): "))
c_in = int(input("enter bit c_in (0 or 1): "))

sum_bit,carry_out = full_adder(a,b,c_in)
print("Sum =", sum_bit)
print("Carry Out =", carry_out)