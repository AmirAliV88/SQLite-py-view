import sqlite3, numpy as np

Array = lambda A,dtype=np.float32: np.array(A, dtype=dtype)
Rint = lambda x,dec=3: np.round(x, decimals=dec) if type(x)==np.ndarray else float(np.round(x, decimals=dec))
Mean = lambda x: Rint(np.mean(x))
npra = np.random


