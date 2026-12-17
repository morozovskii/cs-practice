
import numpy as np



def make_table(rows: int, columns: int) -> np.ndarray:
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix


result = make_table(3, 4)
print(result)



def rectangle(matrix, row_start, row_stop, column_start, column_stop) -> np.ndarray:
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new


result_2 = rectangle(result, 1, 3, 2, 4)
print(result_2)


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value) -> np.ndarray:
    matrix_new2 = matrix.copy()
    matrix_new2[row_start:row_stop, column_start:column_stop] = value
    return matrix_new2


result_3 = replace_rectangle(result, 1, 3, 2, 4, 99)
print(result_3)



def matrix_vector_product(matrix, vector) -> np.ndarray:
    return matrix @ vector


vector = np.array([1, 2, 3, 4])
result_4 = matrix_vector_product(result, vector)
print(result_4)



def matrix_multiply(left, right) -> np.ndarray:
    return left @ right


a = make_table(2, 3)
b = make_table(3, 4)
print(matrix_multiply(a, b))



def transpose_matrix(matrix) -> np.ndarray:
    matrix_new = matrix.T
    return matrix_new


result_5 = transpose_matrix(result)
print(result_5)



def solve_system(matrix, vector) -> np.ndarray:
    result = np.linalg.solve(matrix, vector)
    result = np.round(result, 6)
    return result


A = np.array([[2, 1], [1, -1]])
b = np.array([7, 1])
result_6 = solve_system(A, b)
print(result_6)



def tensor_channel_mean(tensor) -> np.ndarray:
    tensor_new = np.asarray(tensor)
    result = tensor_new.mean(axis=-1)
    return result


tensor = np.array([
    [[10, 20, 30], [40, 50, 60]],
    [[70, 80, 90], [100, 110, 120]]
])

result_7 = tensor_channel_mean(tensor)
print(result_7)



def point_distance(first, second) -> float:
    point1 = np.asarray(first)
    point2 = np.asarray(second)

    result = np.linalg.norm(point1 - point2)
    return round(float(result), 6)


result_8 = point_distance([0, 0], [3, 4])
print(result_8)
