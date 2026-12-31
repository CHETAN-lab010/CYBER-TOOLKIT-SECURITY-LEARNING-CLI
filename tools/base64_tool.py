import base64

def run():
    print("\n1. Encode")
    print("2. Decode")
    choice = input("Select: ")
    data = input("Text: ")

    try:
        if choice == "1":
            result = base64.b64encode(data.encode()).decode()
        elif choice == "2":
            result = base64.b64decode(data, validate=True).decode()
        else:
            print("Invalid choice")
            return
        print("\nResult:", result)
    except Exception:
        print("Invalid input")
