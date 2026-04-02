import re

with open(r"C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\index.html", 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "mockup" in line.lower():
        print(f"Line {i+1}: {line.strip()[:200]}...")
