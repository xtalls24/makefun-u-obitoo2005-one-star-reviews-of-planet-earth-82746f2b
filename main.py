import os

REVIEW = (
    "1/5. Nice planet, but the landlord is a ball of fire that can burn you "
    "from 93 million miles away."
)

def main() -> None:
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)

if __name__ == "__main__":
    main()
