"""Quick self-checks for the LFSR and delta-sigma models.
Run:  python test_models.py
"""
from lfsr_prn import PRN
from second_order_delta_sigma import DsGen

# --- LFSR: 10-bit maximal-length sequence should repeat every 2^10 - 1 = 1023 bits
seq = list(PRN(nsamp=3000))
period = next(k for k in range(1, 2000) if seq[k:k + 1023] == seq[:1023])
ones = sum(seq[:1023])
print(f"LFSR period = {period} (expect 1023), ones per period = {ones} (expect 512)")
assert period == 1023 and ones == 512

# --- Delta-sigma: density of 1s should equal (x + FS) / (2*FS), FS = 2^(bits-1)
for bits, x in [(24, 2_000_000), (16, 10_000), (8, 0), (8, -125)]:
    n = 20_000
    fs = 2 ** (bits - 1)
    density = sum(DsGen([x] * n, bits)) / n
    expected = (x + fs) / (2 * fs)
    print(f"DS bits={bits:2d} x={x:>9}: density={density:.4f} expected={expected:.4f}")
    assert abs(density - expected) < 0.005

print("All checks passed.")
