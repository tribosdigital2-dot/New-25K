import os
import random

image_dir = r"c:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\images"
files = [f for f in os.listdir(image_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
random.shuffle(files)

# Select top 60 images (20 per column)
selected_files = files[:60] if len(files) > 60 else files

# Split into 3 columns
col1 = selected_files[0::3]
col2 = selected_files[1::3]
col3 = selected_files[2::3]

columns = [col1, col2, col3]

html = '<div id="waterfall-overlay" style="position:fixed; top:0; left:0; width:100%; height:100%; z-index:-1; overflow:hidden; opacity:0.6; pointer-events:none; background:#FFF;">\n'
html += '  <div style="display:flex; justify-content:space-between; width:110%; margin-left:-5%; height:100%;">\n'

for i, col in enumerate(columns):
    # Different speeds for "parallax" feel? User asked for fast. Let's keep them unified or slightly varied.
    # User said "fast".
    duration = "10s" 
    
    html += f'    <div class="waterfall-col" style="width:32%; position:relative; height:100%; overflow:hidden;">\n'
    html += f'      <div class="waterfall-track" style="animation: waterfallUp {duration} linear infinite; will-change: transform;">\n'
    
    # Original Set
    for img in col:
        html += f'        <img src="images/{img}" style="width:100%; display:block; margin-bottom:15px; border-radius:8px; box-shadow:0 4px 10px rgba(0,0,0,0.05);">\n'
    
    # Duplicate Set for Loop
    for img in col:
        html += f'        <img src="images/{img}" style="width:100%; display:block; margin-bottom:15px; border-radius:8px; box-shadow:0 4px 10px rgba(0,0,0,0.05);">\n'
        
    html += '      </div>\n'
    html += '    </div>\n'

html += '  </div>\n'
html += '</div>\n'

# Add CSS for animation
html += '<style>\n'
html += '@keyframes waterfallUp {\n'
html += '  0% { transform: translateY(0); }\n'
html += '  100% { transform: translateY(-50%); }\n'
html += '}\n'
# Mobile override
html += '@media (max-width: 768px) {\n'
html += '  #waterfall-overlay { opacity: 0.5 !important; }\n' 
html += '  .waterfall-track { animation-duration: 8s !important; }\n'
html += '}\n'
html += '</style>\n'

with open("waterfall_code.html", "w", encoding="utf-8") as f:
    f.write(html)

