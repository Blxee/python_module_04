from sys import stdin, stdout, stderr


def main():
    """Test different standard streams"""
    if stdin.closed or stdout.closed or stderr.closed:
        return

    """Test the different standard streams (out, in, err)"""
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    archivist_id = input("Input Stream active. Enter archivist ID: ")
    status_report = input("Input Stream active. Enter status report: ")
    print(f"\n[STANDARD] Archive status from {archivist_id}: {status_report}")

    print("[ALERT] System diagnostic: Communication channels verified",
          file=stderr)

    print("[STANDARD] Data transmission complete", file=stdout)

    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    main()
