"""Scan a web page for personal info: text patterns + metadata inside embedded images."""
import re, sys, base64, io
from PIL import Image
src = open(sys.argv[1], encoding="utf-8").read()
imgs = re.findall(r"data:image/(\w+);base64,([A-Za-z0-9+/=]+)", src)
text = re.sub(r"data:image/\w+;base64,[A-Za-z0-9+/=]+", "data:IMG", src)
checks = {
  "Email address": r"[\w.+-]+@[\w-]+\.(?:com|net|org|edu|io|co|us|gov)\b",
  "Phone number": r"(?<![\w-])(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?!\d)",
  "Street address": r"\b\d{1,5}\s+[A-Z][a-z]+(?:\s[A-Z][a-z]+)?\s+(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Lane|Dr|Drive)\b",
  "SSN-like number": r"\b\d{3}-\d{2}-\d{4}\b",
  "Card-like number": r"\b(?:\d[ -]?){13,16}\b",
  "API key / token": r"(?i)(?:sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{30,}|xox[bp]-[A-Za-z0-9-]+|(?:api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{6,})",
  "IP address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
  "Local file path": r"(?:/home/|/Users/|/root/|/mnt/|C:\\\\Users)",
  "Owner/device names": r"(?i)\b(?:avleen|nick)\b",
  "Real-name meta tags": r"(?i)<meta[^>]+name=[\"'](?:author|creator)",
}
found = 0
for label, rx in checks.items():
    for m in re.finditer(rx, text):
        line = text.count("\n", 0, m.start()) + 1
        ctx = text[max(0, m.start()-50):m.end()+30].replace("\n", " ")
        print(f"[{label}] line {line}: …{ctx}…"); found += 1
for i, (fmt, b64) in enumerate(imgs, 1):
    im = Image.open(io.BytesIO(base64.b64decode(b64)))
    exif = dict(im.getexif()); info = {k: v for k, v in im.info.items() if k not in ("jfif", "jfif_version", "jfif_unit", "jfif_density", "dpi")}
    print(f"Embedded image {i} ({fmt} {im.size[0]}x{im.size[1]}): EXIF tags={len(exif)}, GPS={'yes' if 34853 in exif else 'no'}, other metadata={list(info) or 'none'}")
    found += bool(exif or info)
print(f"\n{found} item(s) flagged; {len(imgs)} embedded image(s) checked.")
