import numpy as np

def generate_secret(matrix_size=8, seed=None):
    if seed is not None:
        np.random.seed(seed)
    # Генерация случайного оператора
    A = np.random.randn(matrix_size, matrix_size)
    # Вычисление собственных значений
    eigenvalues = np.linalg.eigvals(A)
    # Генерация пользовательского вектора
    v = np.random.randn(matrix_size)
    # Секрет: скалярное произведение спектра и вектора
    secret = np.dot(eigenvalues, v)
    return secret
