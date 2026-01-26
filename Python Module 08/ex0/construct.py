import sys
import os
import site


def main():
    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!\n\
The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("\nThen run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        chemin_venv = sys.prefix
        nom = os.path.basename(chemin_venv)
        print(f"Virtual Environment: {nom}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in an isolated environment!\n\
Safe to install packages without affecting\n\
the global system.")
        print("\nPackage installation path:")
        link = site.getsitepackages()[0]
        print(f"{link}")


main()
