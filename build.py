"""Inline the logo and font into src/index.src.html -> index.html (one self-contained file)."""
import base64, pathlib
r = pathlib.Path(__file__).parent
b = lambda f, m: f"data:{m};base64," + base64.b64encode((r / "src" / f).read_bytes()).decode()
s = (r / "src/index.src.html").read_text()
s = s.replace("{{LOGO}}", b("logo-220.png", "image/png")).replace("{{FONT}}", b("source-sans-3-latin.woff2", "font/woff2")).replace("{{BOLD}}", b("source-sans-3-latin-bold.woff2", "font/woff2"))
(r / "index.html").write_text(s)
print(len(s), "bytes")
