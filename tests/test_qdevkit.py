from qdevkit import core

def test_hadamard():
    s = core.simulate(1, [("gate", "H", 0)])
    assert abs(abs(s[0])**2 - 0.5) < 1e-9

def test_measure_deterministic():
    s = core.simulate(1, [("gate", "X", 0)])
    assert core.measure(s) == 1

def test_cnot_entangle():
    s = core.simulate(2, [("gate", "H", 0), ("cnot", 0, 1)])
    assert abs(abs(s[0])**2 - 0.5) < 1e-9 and abs(abs(s[3])**2 - 0.5) < 1e-9
