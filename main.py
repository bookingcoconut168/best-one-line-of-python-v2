import os

# v2 (revised): bigger 32-row canvas and solid block glyphs — the fractal reads
# instantly as a picture, not a scatter of asterisks. Same one-bit trick.
LINE = "print('\\n'.join(''.join('█'if x&y==0 else' 'for x in range(32))for y in range(32)))"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
