# Entry: laptop masih kemarin, production sudah besok, bug datang jam 3 pagi.
import os

ENTRY = (
    "It works on my machine because my laptop still thinks it is yesterday, "
    "so the cache served the demo while production, already tomorrow, "
    "met the real bug at 3 a.m."
)
LIMIT = 200


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
