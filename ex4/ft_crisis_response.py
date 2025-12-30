def main():
    """Test different type of file access errors with try-except"""
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")

    file_name = "lost_archive.txt"
    print(f"\nCRISIS ALERT: Attempting access to '{file_name}'...")
    try:
        with open(file_name, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    print("STATUS: Crisis handled, system stable")

    file_name = "classified_vault.txt"
    print(f"\nCRISIS ALERT: Attempting access to '{file_name}'...")
    try:
        with open(file_name, "w") as file:
            file.write("hello world")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    print("STATUS: Crisis handled, security maintained")

    file_name = "standard_archive.txt"
    print(f"\nROUTINE ACCESS: Attempting access to '{file_name}'...")
    try:
        with open(file_name, "r") as file:
            content = file.read()
            print(f"SUCCESS: Archive recovered - '{content}'")
    except Exception:
        print("RESPONSE:  Crisis handled")

    print("STATUS: Normal operations resumed")
    print("\nAll crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
