"""Write the make.fun entry line to entry.txt in the output dir."""
import os

ENTRY = "$44,250 \u2014 spot-ETF outflows and a strong dollar keep every bounce sold into Friday, so BTC retests its $43,675 intraday low instead of reclaiming $46,880 resistance."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
