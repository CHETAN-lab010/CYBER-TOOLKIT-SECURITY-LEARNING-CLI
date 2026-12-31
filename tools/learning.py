def run():
    lessons = {
        "1": "Hashing converts data into a fixed-length digest.",
        "2": "Base64 is encoding, not encryption.",
        "3": "2FA adds another layer of account protection.",
        "4": "File integrity checks help detect file changes."
    }

    print("\nCYBER SECURITY LESSONS")
    for key, value in lessons.items():
        print(f"[{key}] {value}")
