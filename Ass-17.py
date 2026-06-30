import numpy as np

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [5,6],
    [7,8]
])

# Matrix Multiplication
result = np.matmul(A, B)

print("Matrix Multiplication")
print(result)

# Determinant
det = np.linalg.det(A)

print("Determinant:", det)