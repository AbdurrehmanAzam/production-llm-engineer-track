from pathlib import Path

import numpy as np

DATA_FILE = Path(__file__).resolve().parent / "data" / "random_numbers.txt"

a = np.genfromtxt(DATA_FILE, delimiter=",")
a = a.astype("int8")
print(a)
