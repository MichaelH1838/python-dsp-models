from collections import deque
import itertools as it

def PRN(taps=[0, 1, 1, 0, 0, 1, 0, 1, 1, 1],
        seed=[1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        nsamp=None, debug=False):
    state = deque(seed, len(seed))
    iterator = range(nsamp) if nsamp is not None else it.count()
    for item in iterator:

        out = state[-1]

        if (debug == True):
            yield list(state)
        else:
            yield out

        fb = sum(t & s for t,s in zip(taps, state)) % 2
        state.rotate(1) # Right shift by 1
        state[0] = fb

if __name__=="__main__":
    test = PRN(nsamp = 1000)
    print(list(test))