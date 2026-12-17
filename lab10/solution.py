import numpy as np

def make_table(rows: int, columns: int) -> np.ndarray:
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix

result = make_table(3, 4)
#print(result)


def rectangle(matrix, row_start, row_stop, column_start, column_stop) -> np.ndarray:
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new

result_2 = rectangle(result, 1, 3, 2, 4)
#print(result_2)


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value) -> np.ndarray:
    matrix_new2 = matrix.copy()
    matrix_new2[row_start:row_stop, column_start:column_stop] = value
    return matrix_new2

result_3 = replace_rectangle(result, 1, 3, 2, 4, 99)
#print(result_3)


def matrix_vector_product(matrix, vector) -> np.ndarray:
    return matrix @ vector

vector = np.array([1, 2, 3, 4])
result_4 = matrix_vector_product(result, vector)
#print(result_4)


def matrix_multiply(left, right) -> np.ndarray:
    return left @ right

a = make_table(2, 3)
b = make_table(3, 4)
print(matrix_multiply(a, b))



def 
