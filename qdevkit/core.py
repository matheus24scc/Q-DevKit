import cmath, math, random

def ket(qubits):
    n = 1 << qubits
    v = [0+0j] * n
    v[0] = 1+0j
    return v

def apply_gate(state, gate, target):
    n = len(state)
    out = [0+0j] * n
    for i in range(n):
        if (i >> target) & 1:
            j = i & ~(1 << target)
            out[i] += gate[1][0]*state[j] + gate[1][1]*state[i]
        else:
            j = i | (1 << target)
            out[i] += gate[0][0]*state[i] + gate[0][1]*state[j]
    return out

GATES = {
    "X": [[0,1],[1,0]],
    "H": [[1/math.sqrt(2), 1/math.sqrt(2)], [1/math.sqrt(2), -1/math.sqrt(2)]],
}

def cnot(state, control, target):
    n = len(state); out = list(state)
    for i in range(n):
        if ((i >> control) & 1) and not ((i >> target) & 1):
            j = i | (1 << target)
            out[i], out[j] = state[j], state[i]
    return out

def measure(state):
    probs = [abs(a)**2 for a in state]
    r = random.random(); acc = 0.0
    for i, p in enumerate(probs):
        acc += p
        if r <= acc:
            return i
    return len(probs) - 1

def simulate(qubits, ops):
    s = ket(qubits)
    for op in ops:
        if op[0] == "gate":
            s = apply_gate(s, GATES[op[1]], op[2])
        elif op[0] == "cnot":
            s = cnot(s, op[1], op[2])
    return s
