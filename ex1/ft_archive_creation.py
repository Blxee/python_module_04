def main():
    """Test writing to files"""
    file_name = "new_discovery.txt"

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print("Initializing new storage unit:", file_name)

    try:
        file = open(file_name, "w")

        print("Storage unit created successfully...\n")

        lines = [
            "[ENTRY 001] New quantum algorithm discovered\n",
            "[ENTRY 002] Efficiency increased by 347%\n",
            "[ENTRY 003] Archived by Data Archivist trainee\n",
        ]

        print("Inscribing preservation data...")
        for line in lines:
            print(line, end="")
            file.write(line)

        file.close()
        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive '{file_name}' ready for long-term preservation.")

    except Exception:
        print("ERROR: Storage unit could not be written to")


if __name__ == "__main__":
    main()
