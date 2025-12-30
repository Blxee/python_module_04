def main():
    """Test reading files"""

    file_name = "ancient_fragment.txt"

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print("Accessing Storage Vault:", file_name)
    try:
        file = open(file_name, "r")
        print("Connection established...\n")

        print("RECOVERED DATA:")
        content = file.read()
        print(content)
        file.close()
        print("\nData recovery complete. Storage unit disconnected.")
    except Exception:
        print("ERROR: Storage vault not found")


if __name__ == "__main__":
    main()
