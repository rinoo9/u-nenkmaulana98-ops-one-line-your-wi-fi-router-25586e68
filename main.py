import os

# The router speaks once, plainly, and holds its grudge against dinner.
ENTRY = (
    "I die at 11:47 p.m. every night because that's when your dad "
    "microwaves leftovers, and I refuse to lose another argument to a burrito."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
