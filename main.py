import os

LINE = "I added 400 lines of config so 'hello world' could break in staging, prod, and three regions — and have someone to blame at 3 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
