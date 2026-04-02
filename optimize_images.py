import os
from PIL import Image

def optimize_images(directory):
    print(f"Optimizing images in {directory}...")
    for filename in os.listdir(directory):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            filepath = os.path.join(directory, filename)
            try:
                with Image.open(filepath) as img:
                    # Calculate new size (max width 800px to keep quality but reduce size significantly for web)
                    # For hero backgrounds we might want larger, but for grid items 800 is plenty.
                    # Given the filenames (1-1.png etc), they look like grid items.
                    
                    # Check file size
                    file_size = os.path.getsize(filepath)
                    
                    # Convert to WebP
                    webp_filename = os.path.splitext(filename)[0] + ".webp"
                    webp_path = os.path.join(directory, webp_filename)
                    
                    # Resize logic: proportional resize if width > 1000px
                    if img.width > 1000:
                        ratio = 1000 / img.width
                        new_height = int(img.height * ratio)
                        img = img.resize((1000, new_height), Image.Resampling.LANCZOS)
                        
                    img.save(webp_path, "WEBP", quality=80)
                    
                    new_size = os.path.getsize(webp_path)
                    print(f"Converted {filename} ({file_size/1024:.1f}KB) -> {webp_filename} ({new_size/1024:.1f}KB)")
                    
            except Exception as e:
                print(f"Error converting {filename}: {e}")

if __name__ == "__main__":
    optimize_images(r"C:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\images")
