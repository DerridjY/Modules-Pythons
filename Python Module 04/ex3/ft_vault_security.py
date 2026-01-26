print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
print("Initiating secure vault access...")
print("Vault connection established with failsafe protocols\n")
try:
    print("SECURE EXTRACTION:")
    with open("classified_data.txt", "r") as f:
        content = f.read()
        print(content)
    print("\nSECURE PRESERVATION:")
    with open("security_protocols.txt", "a") as g:
        g.write("[CLASSIFIED] adding new data" + "\n")
    print("{[}CLASSIFIED{]} New security protocols archived")
    print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")
except FileNotFoundError:
    print("ERROR: Storage vault not found. Run data generator first.")
