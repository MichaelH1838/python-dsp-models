# Homework 2 --- 10/21/2026
"""
Created on Wed Oct 21 19:08:07 2026
2nd Order Delta Sigma DAC
@author: Michael Harrington
"""

def DsGen(input_values, input_width):
    bits = input_width

    # Intialize internal state
    sum1 = 0
    sum2 = 0

    ds_gen = []

    full_scale = 2**(bits - 1)

    for i in input_values:

        sum1d = sum1
        sum2d = sum2

        min_sum1 = -2**(bits + 1)
        max_sum1 = 2**(bits + 1) - 1

        min_sum2 = -2**(bits + 3)
        max_sum2 = 2**(bits + 3) - 1

        if sum2d >= 0:
            fb = full_scale - 1
            ds_gen = 1
        else:
            fb = -full_scale
            ds_gen = 0

        delta1 = i - fb
        sum1 = delta1 + sum1d

        if sum1 > max_sum1:
            sum1 = max_sum1
        elif sum1 < min_sum1:
            sum1 = min_sum1

        delta2 = sum1d - (fb * 2)
        sum2 = delta2 + sum2d

        if sum2 > max_sum2:
            sum2 = max_sum2
        elif sum2 < min_sum2:
            sum2 = min_sum2

        yield ds_gen

if __name__ == "__main__":
    # Test vector: 100 samples of a positive DC level
    input_bits = 24
    dc_level = 2000000
    test_input = [dc_level] * 100

    print("Running 2nd Order Delta Sigma DAC simulation...")
    output_bits = list(DsGen(test_input, input_bits))

    print(f"Generated {len(output_bits)} PDM bits:")
    print("".join(str(b) for b in output_bits))

    # Verify pulse density matches scaled input
    density = sum(output_bits) / len(output_bits)
    print(f"Average '1' bit density: {density:.4f}")