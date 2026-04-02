import re

with open(r"C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\index.html", 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    # Look for lines with multiple images or known payment keywords
    if line.count('<img') > 2 or "visa" in line.lower() or "mastercard" in line.lower() or "paypal" in line.lower():
        print(f"Line {i+1}: {line.strip()[:200]}...")
