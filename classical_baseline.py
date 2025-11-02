# classical_baseline.py
def classical_exhaustive_search(states, targets):
    checks = 0
    for s in states:
        checks += 1
        if s in targets:
            break
    return checks
