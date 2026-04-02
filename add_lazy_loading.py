import re

def optimize_html(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Regex to find img tags
    # We want to insert loading="lazy" and decoding="async"
    # But skip the first few images (hero section)
    
    img_tag_pattern = re.compile(r'<img\s+([^>]*)>', re.IGNORECASE)
    
    count = 0
    
    def replacer(match):
        nonlocal count
        attrs = match.group(1)
        count += 1
        
        # Skip first 3 images (Hero / Logo)
        if count <= 3:
            # Maybe ensure they are eager?
            if 'loading=' not in attrs:
                return f'<img {attrs} loading="eager" decoding="async">'
            return match.group(0)
            
        # Add lazy loading if not present
        new_attrs = attrs
        if 'loading=' not in new_attrs:
            new_attrs += ' loading="lazy"'
        if 'decoding=' not in new_attrs:
            new_attrs += ' decoding="async"'
            
        return f'<img {new_attrs}>'

    new_content = img_tag_pattern.sub(replacer, content)
    
    # Preload Critical Image (First one)
    # Extract src of first image
    first_match = img_tag_pattern.search(content)
    if first_match:
        src_match = re.search(r'src=["\']([^"\']+)["\']', first_match.group(1))
        if src_match:
            src = src_match.group(1)
            # Add preload link in head end
            preload_link = f'<link rel="preload" as="image" href="{src}">'
            new_content = new_content.replace('</head>', f'{preload_link}\n</head>')
            print(f"Added preload for {src}")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Optimized {count} images in {filepath}")

if __name__ == "__main__":
    optimize_html(r"C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\index.html")
