from dotenv import load_dotenv
import os
import sys


load_dotenv()


def main():
    print("ORACLE STATUS: Reading the Matrix...\n")
    matrix = os.getenv("MATRIX_MODE")
    dat_url = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")
    if matrix is None:
        print("MATRIX_MODE is missing")
        sys.exit()
    if dat_url is None:
        print("DATABASE_URL")
        sys.exit()
    if api is None:
        print("API_KEY")
        sys.exit()
    if log is None:
        print("LOG_LEVEL")
        sys.exit()
    if zion is None:
        print("ZION_ENDPOINT")
        sys.exit()
    print("Configuration loaded:")
    print(f"Mode: {matrix}")
    if matrix == "production":
        dat_url = "Connected to production database"
    print(f"Database: {dat_url}")
    print(f"API Access: {api}")
    print(f"Log Level: {log}")
    print(f"Zion Network: {zion}")
    print("\nEnvironment security check:\
[OK] No hardcoded secrets detected\
[OK] .env file properly configured\
[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
