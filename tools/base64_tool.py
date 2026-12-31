import base64

def run():
    print("\n[1] Encode")
    print("[2] Decode")
    choice = input("Select: ")
    data = input("Enter text: ")

    try:
        if choice == "1":
            print(base64.b64encode(data.encode()).decode())
        elif choice == "2":
            print(base64.b64decode(data).decode())
        else:
            print("Invalid option")
    except Exception:
        print("Invalid input")
