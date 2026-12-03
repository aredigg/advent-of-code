from sympy import symbols, Eq, solve

def find_scalars(vector_a, vector_b, result_vector):
    # Define symbols for the scalars we want to find
    x, y = symbols('x y')

    # Unpack vector components
    a1, a2 = vector_a
    b1, b2 = vector_b
    r1, r2 = result_vector

    # Set up the equations based on both vector components
    eq1 = Eq(a1 * x + b1 * y, r1)
    eq2 = Eq(a2 * x + b2 * y, r2)

    # Solve the system of equations
    solution = solve((eq1, eq2), (x, y))

    # Return the scalars found
    x_value = solution[x]
    y_value = solution[y]

    return x_value, y_value

# Example vectors and result
vector_a = (94, 34)
vector_b = (22, 67)
result_vector = (8400, 5400)

# Find scalars
x, y = find_scalars(vector_a, vector_b, result_vector)
print(f"Scalar for vector a: {x}")
print(f"Scalar for vector b: {y}")
