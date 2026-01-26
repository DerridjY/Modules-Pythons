print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
f = None
try:
    print("Accessing Storage Vault: ancient_fragment.txt")
    print("Connection established...\n")
    print("RECOVERDED DATA:")
    f = open("ancient_fragment.txt")
    print(f.read())
    print("\nData recovery complete. Storage unit disconnected.")
except FileNotFoundError:
    print("ERROR: Storage vault not found. Run data generator first.")
finally:
    if f is not None:
        f.close()
