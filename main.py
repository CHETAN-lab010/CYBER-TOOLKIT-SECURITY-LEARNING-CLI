from tools.base64_tool import run as base64
from tools.hash_tool import run as hashing
from tools.file_checker import run as checker
from tools.learning import run as learning

while True:
    print("""
\033[92m
╔════════════════════════════════╗
║       CHETAN CYBER LAB V2      ║
║      SECURITY TOOLKIT          ║
╚════════════════════════════════╝
\033[0m
[1] Base64 Encoder / Decoder
[2] SHA256 Hash Generator
[3] File Integrity Checker
[4] Cyber Security Lessons
[5] Exit
""")

    choice = input("CYBER@CHETAN >> ")

    if choice == "1":
        base64()
    elif choice == "2":
        hashing()
    elif choice == "3":
        checker()
    elif choice == "4":
        learning()
    elif choice == "5":
        print("Session closed.")
        break
    else:
        print("Invalid option")
