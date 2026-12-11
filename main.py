import os

LINE = (
    "4/5 stars: snores like a dying fridge, serves dinner at 6:02 sharp, "
    "weeps into my neck after bad days, still claims the warm couch corner. "
    "That corner is mine. Renewing the lease anyway."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
