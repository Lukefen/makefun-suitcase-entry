from pathlib import Path

ENTRY = "You unpack the souvenirs; I'll keep the sand, the salt, and the version of you who finally stopped checking the time."

def main():
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass

if __name__ == "__main__":
    main()
