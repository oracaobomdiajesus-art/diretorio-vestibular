# Gera public/index.html juntando src/template.html com src/data.js
from pathlib import Path
root = Path(__file__).parent
t = (root / "src/template.html").read_text(encoding="utf-8")
d = (root / "src/data.js").read_text(encoding="utf-8")
(root / "public/index.html").write_text(t.replace("/*DATA*/", d), encoding="utf-8")
print("public/index.html gerado")
