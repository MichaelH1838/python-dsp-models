# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 20:50:07 2026

@author: Michael Harrington

Homework 3 from session 6: Bit and Cycle Accurate NCO
"""

import math
from collections.abc import Iterable
from itertools import repeat

def NCO(fcw, pcw = 0, acc_size = 28, lut_addr = 12,
        lut_out = 14, nsamp = 1, debug = False):

    sum1 = 0
    sum2 = 0

    sum1_max = 2**acc_size
    sum2_max = 2**lut_addr
    data_max = 2**lut_out

    if isinstance(fcw, Iterable):
        fcw_iter = iter(fcw)
    else:
        fcw_iter = repeat(fcw, nsamp)

    if isinstance(pcw, Iterable):
        pcw_iter =  iter(pcw)
    else:
        pcw_iter = repeat(pcw)

    pcw_val = 0

    for item in fcw_iter:
        sum1_d = sum1
        addr = sum2

        sum1 = (item + sum1_d) % sum1_max

        shift = acc_size - lut_addr
        try:
            pcw_val = next(pcw_iter)
        except StopIteration:
            pass
        sum2 = ((sum1_d + pcw_val) >> shift) % sum2_max

        data = round((math.sin((2 * math.pi * addr) / (2**lut_addr)) + 1) * (2**(lut_out - 1) - 0.5))

        if (debug):
            yield(item, sum1, sum1_d, pcw_val, sum2, addr, data)
        else:
            yield data

if __name__ == "__main__":

    acc_size, lut_addr, lut_out = 28, 12, 14
    fs = 100e6                                  # pretend clock: 100 MHz
    f_out = 1e6                                 # target output: 1 MHz
    fcw = round(f_out / fs * 2**acc_size)       # frequency control word
    print(f"fcw = {fcw}  ->  actual f_out = {fcw * fs / 2**acc_size / 1e6:.6f} MHz")

    # ---- Test 1: watch the first few clocks (pipeline / latency check)
    print("\nTest 1: first 5 clocks (debug)")
    print(" fcw        sum1     sum1_d  pcw  sum2  addr  data")
    for row in NCO(fcw, nsamp=5, debug=True):
        print(" {:<9} {:<9} {:<7} {:<4} {:<5} {:<5} {}".format(*row))

    # ---- Test 2: output stays inside the unsigned lut_out-bit range
    n = 1000                                    # 10 full cycles at 1 MHz
    out = list(NCO(fcw, nsamp=n))
    print(f"\nTest 2: min = {min(out)}, max = {max(out)}  (must be 0 to {2**lut_out - 1})")
    assert 0 <= min(out) and max(out) <= 2**lut_out - 1

    # ---- Test 3: count cycles by rising crossings of the midpoint
    mid = 2**(lut_out - 1)
    rises = sum(1 for a, b in zip(out, out[1:]) if a < mid <= b)
    # the wave starts right at mid, so the very first rise isn't counted
    print(f"Test 3: {rises} rising crossings in {n} samples  (expect {n * f_out / fs - 1:.0f})")

    # ---- Test 4: phase offset. pcw = 2^acc_size / 4 is a 90 deg shift (sin -> cos),
    #              so it should start near the top of the wave instead of the middle
    cos_out = list(NCO(fcw, pcw=2**acc_size // 4, nsamp=5))
    print(f"Test 4: 90 deg offset first samples = {cos_out}  (2nd sample should be ~{2**lut_out - 1})")

    # ---- Test 5: compare to an ideal sine. Output data[k] uses the phase from
    #              clock k-1 (registered sum2 -> addr), so compare against fcw*(k-1)
    err = 0
    for k, d in enumerate(out[1:], start=1):
        ideal = (math.sin(2 * math.pi * fcw * (k - 1) / 2**acc_size) + 1) * (2**(lut_out - 1) - 0.5)
        err = max(err, abs(d - ideal))
    limit = 2**(lut_out - 1) * 2 * math.pi / 2**lut_addr   # worst-case phase truncation error
    print(f"Test 5: max error vs ideal sine = {err:.1f} LSB  (limit from 12-bit phase truncation ~{limit:.1f})")
    assert err <= limit + 1

    print("\nAll tests passed.")

    # ---- Optional: plot it if matplotlib is installed
    try:
        import matplotlib.pyplot as plt
        plt.plot(out[:300], ".-")
        plt.title(f"NCO output, fcw = {fcw}")
        plt.xlabel("sample"); plt.ylabel("LUT output (code)")
        plt.grid(True); plt.show()
    except ImportError:
        pass    