"""Entry for make.fun: Your Session Has Expired: The One-Line Version That Hurts.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Your session has expired — congratulations, your unsaved work just joined the witness protection program, and it will never log in again.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 199, f"entry is {len(TEXT)} chars, limit 199"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
