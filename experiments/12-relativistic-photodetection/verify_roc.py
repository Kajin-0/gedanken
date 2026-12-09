"""Regulated tail-sum check, not continuum QFT."""
def check():
    errors = []
    for q in (0.1, 0.3, 0.5, 0.8, 0.95):
        for m in (1, 2, 3, 5, 10, 20, 40):
            direct = sum(n * (1-q)**2 * q**(n-1) for n in range(m, 20000))
            exact = q**m * (1 + m*(1-q)/q)
            errors.append(abs(direct/exact-1))
    assert max(errors) < 1e-12
    print(len(errors), max(errors))
if __name__ == "__main__":
    check()
