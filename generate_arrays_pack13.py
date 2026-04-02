
# Image URLs provided by the user
urls = [
    "https://i.ibb.co/8L2YqL1D/98-Converted.png",
    "https://i.ibb.co/KkLPxBL/gym.png",
    "https://i.ibb.co/ZzFdT3wG/84.png",
    "https://i.ibb.co/WpK3Fyt9/95-Converted.png",
    "https://i.ibb.co/zTW7GCdG/6bc3ea90-ba7e-4ca5-995d-fc9fe60f1334.png",
    "https://i.ibb.co/V0yjrg2V/70-Converted.png",
    "https://i.ibb.co/8gjSFbjv/64-Converted.png",
    "https://i.ibb.co/vvYDLNFk/59-Converted.png",
    "https://i.ibb.co/VpwZztkp/63-Converted.png",
    "https://i.ibb.co/pB7dbGzg/57.png",
    "https://i.ibb.co/rRNB6bwB/53-Converted.png",
    "https://i.ibb.co/fGqBBVYK/56.png",
    "https://i.ibb.co/nsdbWx9T/4.png",
    "https://i.ibb.co/PGzYGfSW/38-Converted.png",
    "https://i.ibb.co/qLWc0HSf/32.png",
    "https://i.ibb.co/jkScRzLj/32-Converted.png",
    "https://i.ibb.co/1fbMXzJ7/30.png",
    "https://i.ibb.co/Pv8G8fst/29.png",
    "https://i.ibb.co/7JnwwXvx/28.png",
    "https://i.ibb.co/PZXcvkk5/25.png",
    "https://i.ibb.co/NGygcWn/23.png",
    "https://i.ibb.co/R8rXgHF/22.png",
    "https://i.ibb.co/BVqrtQ3m/17.png",
    "https://i.ibb.co/9mMkCYtx/1918-Converted.png",
    "https://i.ibb.co/VYVxGD77/16.png",
    "https://i.ibb.co/DHWVGZFx/15.png",
    "https://i.ibb.co/h1mbtf47/14-Converted.png",
    "https://i.ibb.co/cpL0w6x/14.png",
    "https://i.ibb.co/VW53pTZL/101-Converted.png",
    "https://i.ibb.co/9mvSJmRF/102-Converted.png",
    "https://i.ibb.co/JwpyjSSq/100.png",
    "https://i.ibb.co/hJkJx6T0/1.png"
]

def extract_path(url):
    # Extracts the part after "i.ibb.co/" which is the unique identifier
    parts = url.split("i.ibb.co/")
    if len(parts) > 1:
        return parts[1]
    return url

processed_urls = [extract_path(url) for url in urls]

# Split into two lists
mid_index = len(processed_urls) // 2
list1 = processed_urls[:mid_index]
list2 = processed_urls[mid_index:]

def format_js_array(img_list):
    # Formats as a JavaScript array of strings
    formatted = "[" + ", ".join([f'"{img}"' for img in img_list]) + "]"
    return formatted

print("--- JS Array 1 ---")
print(format_js_array(list1))
print("\n--- JS Array 2 ---")
print(format_js_array(list2))
