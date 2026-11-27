# Homework 1 --- 10/14/2026

N = 512
bits = 8

# Create input sequence
input_values = [-125] * N

# Intialize internal state
sum_1 = 0

output_values = []
test_point = []

full_scale = 2**(bits - 1)

for sample in input_values:
    # Sequential operations first
    sum1_d = sum_1

    # Combinational operations
    if sum1_d >= 0:
        out = 1
        fb = full_scale - 1

    else:
        out = 0
        fb = -full_scale

    delta = sample - fb
    sum_1 = sum1_d + delta

    output_values.append(out)
    test_point.append(sum_1)

print("First 50 output bits:", "".join(str(b) for b in output_values[:50]))
print(f"Density of 1s: {sum(output_values)/N:.4f}  (expected {(-125 + full_scale)/(2*full_scale):.4f})")