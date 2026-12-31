import hashlib

def run():
    data = input("Enter text: ")
    print("\nSHA256:", hashlib.sha256(data.encode()).hexdigest())
