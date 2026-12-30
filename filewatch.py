
import hashlib
import os
import json

HASH_FILE = "file_hashes.json"


def hash_file(path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"Error reading {path}: {error}")
        return None


def load_previous_hashes():
    """Load previously saved hashes."""

    if os.path.exists(HASH_FILE):
        try:
            with open(HASH_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read previous hash records.")
    
    return {}


def save_hashes(hashes):
    """Save current hashes."""

    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


def scan_folder(folder_path):

    print("\n===== FILEWATCH: FILE INTEGRITY MONITOR =====\n")

    previous_hashes = load_previous_hashes()
    current_hashes = {}

    if not os.path.isdir(folder_path):
        print("Test folder does not exist!")
        return

    for filename in sorted(os.listdir(folder_path)):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            file_hash = hash_file(file_path)

            if file_hash is None:
                continue

            current_hashes[filename] = file_hash

            if filename not in previous_hashes:
                status = "NEW FILE"

            elif previous_hashes[filename] == file_hash:
                status = "UNCHANGED"

            else:
                status = "MODIFIED"

            print(f"File: {filename}")
            print(f"SHA-256: {file_hash}")
            print(f"Status: {status}")
            print("-" * 70)

    for filename in previous_hashes:
        if filename not in current_hashes:
            print(f"DELETED FILE: {filename}")

    save_hashes(current_hashes)


if __name__ == "__main__":
    scan_folder("test_folder")
