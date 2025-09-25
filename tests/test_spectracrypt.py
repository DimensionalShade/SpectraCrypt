import sys
sys.path.append('../src')

from spectracrypt import generate_secret

def test_consistency():
    s1 = generate_secret(matrix_size=8, seed=42)
    s2 = generate_secret(matrix_size=8, seed=42)
    assert abs(s1 - s2) < 1e-6, "SpectraCrypt output is not consistent for same seed"

def test_variability():
    s1 = generate_secret(matrix_size=8, seed=42)
    s2 = generate_secret(matrix_size=8, seed=43)
    assert abs(s1 - s2) > 1e-3, "SpectraCrypt output is not variable for different seeds"

if __name__ == "__main__":
    test_consistency()
    test_variability()
    print("All SpectraCrypt tests passed.")
