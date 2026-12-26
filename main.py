from pathlib import Path
import os


entry_path = Path(__file__).with_name("entry.txt")
line = entry_path.read_text(encoding="utf-8")
assert line.endswith("\n")
content = line[:-1]
assert "\n" not in content
assert 1 <= len(content) <= 200

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line, encoding="utf-8")
print(len(content))
