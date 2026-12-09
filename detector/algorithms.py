import numpy as np


def detect_iqr(values: list[float]) -> list[int]:
    arr = np.array(values)
    q1 = np.quantile(arr, 0.25)
    q3 = np.quantile(arr, 0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    mask = (arr < lower) | (arr > upper)
    indeces = np.flatnonzero(mask)
    return indeces.tolist()
