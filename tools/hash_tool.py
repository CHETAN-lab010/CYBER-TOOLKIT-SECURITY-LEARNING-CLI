import hashlib

def run():
    text = input("Enter text: ")
    result = hashlib.sha256(text.encode()).hexdigest()
    print("\nSHA256:", result)
