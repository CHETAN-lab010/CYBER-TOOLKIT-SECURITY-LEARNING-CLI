from tools.base64_tool import run as base64_tool
from tools.hash_tool import run as hash_tool

print("""
====================================
       CHETAN CYBER LAB
====================================
       SECURITY LEARNING CLI
====================================
""")

while True:
    print("\n[1] Base64 Encoder / Decoder")
    print("[2] SHA256 Hash Generator")
    print("[3] Exit")

    choice = input("\nCYBER@LAB >> ")

    if choice == "1":
        base64_tool()
    elif choice == "2":
        hash_tool()
    elif choice == "3":
        print("Session closed.")
        break
    else:
        print("Invalid option")
