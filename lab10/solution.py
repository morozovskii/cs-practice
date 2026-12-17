
import numpy as np



def make_table(rows: int, columns: int) -> list:
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix.tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop) -> list:
    matrix = np.asarray(matrix)

    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new.tolist()




def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value) -> list:
    matrix_new2 = np.asarray(matrix).copy()

    matrix_new2[row_start:row_stop, column_start:column_stop] = value
    return matrix_new2.tolist()




def matrix_vector_product(matrix, vector) -> list:
    matrix = np.asarray(matrix)
    vector = np.asarray(vector)

    result = matrix @ vector
    return result.tolist()




def matrix_multiply(left, right) -> list:
    left = np.asarray(left)
    right = np.asarray(right)

    result = left @ right
    return result.tolist()




def transpose_matrix(matrix) -> list:
    matrix = np.asarray(matrix)

    matrix_new = matrix.T
    return matrix_new.tolist()




def solve_system(matrix, vector) -> list:
    matrix = np.asarray(matrix)
    vector = np.asarray(vector)

    result = np.linalg.solve(matrix, vector)
    result = np.round(result, 6)

    return result.tolist()




def tensor_channel_mean(tensor) -> list:
    tensor_new = np.asarray(tensor)

    result = tensor_new.mean(axis=-1)
    return result.tolist()




def point_distance(first, second) -> float:
    point1 = np.asarray(first)
    point2 = np.asarray(second)

    result = np.linalg.norm(point1 - point2)
    return round(float(result), 6)
