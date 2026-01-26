print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
f = open("new_discovery.txt", "w")
print("Initializing new storage unit: new_discovery.txt")
print("Storage unit created successfully...\n")
print("Inscribing preservation data...")
content = ["{[}ENTRY 001{]} New quantum algorithm discovered",
           "{[}ENTRY 002{]} Efficiency increased by 347%",
           "{[}ENTRY 003{]} Archived by Data Archivist trainee"]
for line in content:
    f.write(line + "\n")
    print(line)
f.close()
print("\nData inscription complete. Storage unit sealed.")
print("Archive 'new_discovery.txt' ready for long-term preservation.")
