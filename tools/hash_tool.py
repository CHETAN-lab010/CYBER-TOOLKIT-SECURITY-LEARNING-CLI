import hashlib
from pathlib import Path


def hash_file():
    path = Path(input("Enter file path: ").strip())

    if not path.is_file():
        print("File not found.")
        return

    data = path.read_bytes()

    sha256 = hashlib.sha256(data).hexdigest()
    sha512 = hashlib.sha512(data).hexdigest()

    print("\n===== FILE HASH =====")
    print("SHA-256:")
    print(sha256)

    print("\nSHA-512:")
    print(sha512)
