import argparse
from qdevkit import core

def main(argv=None):
    p = argparse.ArgumentParser(prog="Q-DevKit", description="Simulador de circuitos quanticos puro Python.")
    p.add_argument("--qubits", type=int, default=1)
    p.add_argument("--ops", default="", help='ex: "H 0 X 1 CNOT 0 1"')
    args = p.parse_args(argv)
    ops = []
    toks = args.ops.split()
    i = 0
    while i < len(toks):
        name = toks[i].upper(); i += 1
        if name == "CNOT":
            ops.append(("cnot", int(toks[i]), int(toks[i+1]))); i += 2
        else:
            ops.append(("gate", name, int(toks[i]))); i += 1
    s = core.simulate(args.qubits, ops)
    probs = {i: round(abs(a)**2, 4) for i, a in enumerate(s) if abs(a) > 1e-9}
    print("estado (probs):", probs)
    print("medicao (base decimal):", core.measure(s))
    return 0
