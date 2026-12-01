import os

REVIEW = (
    "1/5. Life on Earth is a mandatory subscription you can't cancel "
    "— only death refunds you."
)

def main() -> None:
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)

if __name__ == "__main__":
    main()
