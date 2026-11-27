# Python DSP Models

Bit- and cycle-accurate Python models of four common digital design blocks. I wrote them for the IEEE Boston course *Python Applications for Digital Design & Signal Processing*.

Each model separates the **sequential** part (registers, saved as the `_d` values) from the **combinational** part (the math done each clock). That way it behaves clock-for-clock like the hardware would, and it can be used as a golden reference when verifying RTL.

## Files

| File | Block | What it does |
|---|---|---|
| `first_order_delta_sigma.py` | 1st-order delta-sigma DAC | Turns an 8-bit input into a 1-bit pulse-density stream using one accumulator. |
| `second_order_delta_sigma.py` | 2nd-order delta-sigma DAC | Two cascaded accumulators with saturation, written as a Python generator. |
| `nco.py` | Numerically controlled oscillator | 28-bit phase accumulator, 12-bit sine LUT address, 14-bit output, with phase offset control. |
| `lfsr_prn.py` | 10-bit LFSR | Generates a maximal-length pseudo-random sequence. |
| `test_models.py` | Tests | Checks the models against what the theory says they should do. |

## Delta-sigma DACs

- The 1st-order version uses one accumulator. The 2nd-order version uses two, which pushes more of the quantization noise up to high frequency.
- In the 2nd-order model, each accumulator **saturates** at its own width, like real fixed-point hardware.
- In both, the average density of 1s in the output tracks the input: `density = (x + FS) / (2·FS)`, where `FS = 2^(bits-1)`.

## NCO

- Each clock, the frequency control word (`fcw`) is added to a 28-bit phase accumulator that wraps around.
- The top 12 bits (plus a phase offset, `pcw`) address a sine lookup table with 14-bit unsigned output.
- Output frequency: `f_out = fcw × fs / 2^28`. For example, `fcw = 2,684,355` gives 1 MHz from a 100 MHz clock.
- The phase address is registered, so the output lags the accumulator by a clock. A hardware testbench needs to expect the same delay.
- `debug=True` yields every internal signal each clock, which is useful for lining it up against a simulation waveform.

## LFSR PRN generator

- The shift register is a `deque`. The feedback bit is the XOR of the tapped bits.
- The default taps give a **maximal-length sequence** that repeats every 2^10 − 1 = 1023 bits.
- `debug=True` yields the full register state each clock.

## Results

| Test | Result |
|---|---|
| LFSR period | 1023 bits, 512 ones per period (matches an m-sequence) |
| 2nd-order DS, 24-bit, x = 2,000,000 | density 0.6192 (expected 0.6192) |
| 2nd-order DS, 8-bit, x = −125 | density 0.0118 (expected 0.0117) |
| NCO output range | 0 to 16383 (full 14-bit range) |
| NCO frequency | fcw = 2,684,355 gives 1.000000 MHz at 100 MHz |
| NCO 90° phase offset | starts at the peak (16383), sine becomes cosine |
| NCO error vs ideal sine | 11.9 LSB max, inside the 12.6 LSB limit from 12-bit phase truncation |

## How to run

```
python test_models.py
python nco.py
```

Python 3.8+. Only the standard library is needed. `nco.py` also plots the output if matplotlib is installed.

## Author

Michael Harrington · [Portfolio](https://michaelh1838.github.io) · [LinkedIn](https://www.linkedin.com/in/michaelharrington-ee/)
