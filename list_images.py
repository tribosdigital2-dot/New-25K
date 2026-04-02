import re

with open(r"C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\index.html", 'r', encoding='utf-8') as f:
    content = f.read()
    
matches = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', content)
print(f"Found {len(matches)} images:")
for src in matches:
    print(src)
