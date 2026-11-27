# Homework 1 --- 10/14/2026

import fpbinary as fp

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