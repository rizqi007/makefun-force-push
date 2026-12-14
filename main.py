import os

ENTRY = (
    "I have force-pushed over main with full confidence and partial remorse; "
    "history is streamlined, Friday is cancelled, and rollback is now a group project."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
