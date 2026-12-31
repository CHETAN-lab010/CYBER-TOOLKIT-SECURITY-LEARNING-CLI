#!/usr/bin/env python3

from tools.system_info import show_system_info
from tools.hash_tool import hash_file
from tools.password_tool import check_password
from tools.encoding_tool import encoding_menu
from tools.url_tool import parse_url
from tools.token_tool import generate_token

BANNER = r"""
╔══════════════════════════════════════╗
║          ⚡ CYBER-TOOLKIT ⚡         ║
║        SECURITY LEARNING CLI         ║
╚══════════════════════════════════════╝
"""


def main():
    while True:
        print(BANNER)
        print("[1] System Information")
        print("[2] File Hash")
        print("[3] Password Strength")
        print("[4] Base64 Encoder/Decoder")
        print("[5] URL Parser")
        print("[6] Secure Token Generator")
        print("[0] Exit")

        choice = input("\ncyber@toolkit:~$ ").strip()

        try:
            if choice == "1":
                show_system_info()
            elif choice == "2":
                hash_file()
            elif choice == "3":
                check_password()
            elif choice == "4":
                encoding_menu()
            elif choice == "5":
                parse_url()
            elif choice == "6":
                generate_token()
            elif choice == "0":
                print("Goodbye.")
                break
            else:
                print("Invalid option.")

        except Exception as e:
            print("Error:", e)

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
