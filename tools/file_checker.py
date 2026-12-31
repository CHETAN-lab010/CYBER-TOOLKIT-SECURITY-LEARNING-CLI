import hashlib
import os

def run():
    path = input("File path: ").strip()

    if not os.path.isfile(path):
        print("File not found")
        return

    h = hashlib.sha256()

    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)

    actual = h.hexdigest()
    print("\nFile SHA256:", actual)

    expected = input("Expected SHA256 (Enter to skip): ").strip()

    if expected:
        print("MATCH" if actual.lower() == expected.lower()
              else "MISMATCH")
