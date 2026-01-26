def crisis_handler(file):
    try:
        with open(file, "r") as f:
            content = f.read()
            print(f"ROUTINE ACCESS: Attempting access to '{file}'...")
            print(f"SUCCESS: Archive recovered - ``{content}''")
        print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{file}'...")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{file}'...")
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception:
        print(f"CRISIS ALERT: Attempting access to '{file}'...")
        print("RESPONSE: Unexpected system anomaly detected")
        print("STATUS: Crisis handled, system stable")


print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
crisis_handler("lost_archive.txt")
print()
crisis_handler("classified_vault.txt")
print()
crisis_handler("standard_archive.txt")
print("\nAll crisis scenarios handled successfully. Archives secure.")
