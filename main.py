import os

REVIEW = (
    "1/5. Would not recommend this planet. Its sun keeps trying to set "
    "me on fire."
)

def main() -> None:
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)

if __name__ == "__main__":
    main()
