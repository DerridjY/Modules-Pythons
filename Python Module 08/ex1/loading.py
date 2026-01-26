import importlib
from importlib import metadata
import sys


def main():
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    if importlib.util.find_spec("pandas") is None:
        print("Depency missing, please install \
with pip install -r requirements.txt or poetry install")
        sys.exit()
    if importlib.util.find_spec("requests") is None:
        print("Depency missing, please install \
with pip install -r requirements.txt or poetry install")
        sys.exit()
    if importlib.util.find_spec("matplotlib") is None:
        print("Depency missing, please install \
with pip install -r requirements.txt or poetry install")
        sys.exit()
    if importlib.util.find_spec("numpy") is None:
        print("Depency missing, please install \
with pip install -r requirements.txt or poetry install")
        sys.exit()
    else:
        import pandas as pa
        import requests as req
        import matplotlib.pyplot as plt
        import numpy as np
        print(f"[OK] pandas ({metadata.version('pandas')}) \
- Data manipulation ready")
        print(f"[OK] requests ({metadata.version('requests')}) \
- Data manipulation ready")
        print(f"[OK] matplotlib ({metadata.version('matplotlib')}) \
- Data manipulation ready")
        print(f"[OK] numpy ({metadata.version('numpy')}) \
- Data manipulation ready")
        print("\nAnalyzing Matrix data...")
        print("Processing data\
Generating visualization...")
        ar = np.array([1, 2, 3])
        df = pa.DataFrame(ar, index=['a1', 'a2', 'a3'])
        print(f"Dataframe:\n{df}")
        plt.plot(df)
        plt.savefig("matrix_analysis.png")
        plt.show()
        url = "https://jsonplaceholder.typicode.com/todos/1"
        response = req.get(url)
        data = response.json()
        print(f"Data: {data}")
        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
