from pathlib import Path
import html
import re
import zipfile


PATHS = [
    Path(r"D:\Linguistics Research\Research on Semantics\deepseek responses.docx"),
    Path(r"D:\Linguistics Research\First researh\deepseek.docx"),
]
OUTDIR = Path(__file__).resolve().parent


def extract_docx(path: Path) -> str:
    with zipfile.ZipFile(path) as zf:
        xml = zf.read("word/document.xml").decode("utf-8", errors="replace")
    xml = re.sub(r"</w:p\s*>", "\n", xml)
    xml = re.sub(r"<w:tab\s*/>", " ", xml)
    text = re.sub(r"<[^>]+>", " ", xml)
    text = html.unescape(text)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n\s+", "\n", text)
    return text.strip()


def main() -> None:
    patterns = [
        "A01",
        "B01",
        "C-Sensitive",
        "C21",
        "D01",
        "BG",
        "KL",
        "SG",
        "AG",
        "EP",
        "Sharks",
        "Muslims",
        "Acceptance",
        "Frequency",
    ]
    for path in PATHS:
        print(f"==== {path} ====")
        if not path.exists():
            print("missing")
            continue
        text = extract_docx(path)
        if path.parent == OUTDIR:
            out = path.with_suffix(".extracted.txt")
        else:
            out = OUTDIR / f"{path.parent.name}_{path.stem}.extracted.txt"
        out.write_text(text, encoding="utf-8")
        print(f"chars: {len(text)}")
        print(text[:2500])
        print("PATTERNS")
        for pattern in patterns:
            count = len(re.findall(re.escape(pattern), text, flags=re.I))
            print(f"{pattern}: {count}")
        print(f"wrote: {out}")


if __name__ == "__main__":
    main()
