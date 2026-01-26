import sys
print("=== Command Quest ===")
program_name = sys.argv[0]
if len(sys.argv) == 1:
    print("No arguments provided!")
    print(f"Programe name: {program_name}")
    print(f"Total arguments: {len(sys.argv)}")
else:
    print(f"Programe name: {program_name}")
    print(f"Arguments received: {len(sys.argv) - 1}")
    for i in range(1, len(sys.argv)):
        print(f"Argument {i}: {sys.argv[i]}")
    print(f"Total arguments: {len(sys.argv)}")
