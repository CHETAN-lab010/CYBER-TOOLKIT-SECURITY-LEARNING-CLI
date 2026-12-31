import base64


def encoding_menu():
    print("\n===== BASE64 TOOL =====")
    print("[1] Encode")
    print("[2] Decode")

    mode = input("Choose: ").strip()
    value = input("Enter text: ")

    if mode == "1":
        result = base64.b64encode(
            value.encode("utf-8")
        ).decode("utf-8")

        print("\nEncoded:")
        print(result)

    elif mode == "2":
        try:
            result = base64.b64decode(
                value
            ).decode("utf-8")

            print("\nDecoded:")
            print(result)

        except Exception:
            print("Invalid Base64 data.")

    else:
        print("Invalid option.")
