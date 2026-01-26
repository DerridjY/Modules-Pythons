import sys
print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
in1 = input("Input Stream active. Enter archivist ID: ")
in2 = input("Input Stream active. Enter status report: ")
print(f"\n{{[}}STANDARD{{]}} Archive status from {in1}: {in2}")
print("{[}ALERT{]} System diagnostic: Communication channels verified",
      file=sys.stderr)
print("{[}STANDARD{]} Data transmission complete\n")
print("Three-channel communication test successful.")
