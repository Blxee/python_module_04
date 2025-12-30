def main():
    """Test using the with context statement"""
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")

    try:
        print("\nSECURE EXTRACTION:")
        file_name = "classified_data.txt"
        with open(file_name, "r") as file:
            print(file.read())

        print("\nSECURE PRESERVATION:")
        file_name = "new_classified_data.txt"
        data = "[CLASSIFIED] New security protocols archived\n"
        with open(file_name, "w") as file:
            print(data, end="")
            file.write(data)

        print("Vault automatically sealed upon completion")
        print("\nAll vault operations completed with maximum security.")

    except Exception:
        print("Error: Could not read/write to files")


if __name__ == "__main__":
    main()
