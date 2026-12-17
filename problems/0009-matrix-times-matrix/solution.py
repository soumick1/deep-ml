import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    try:
        c = np.array(a).dot(np.array(b))
    except:
        c = -1
    return c