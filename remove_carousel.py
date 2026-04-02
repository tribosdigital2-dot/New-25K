
import os

file_path = r'c:\Users\Pedro Santos\Desktop\Produtos\SUPER NICHE\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
in_block = False
found = False

start_marker = '<!-- INFINITE LOGO CAROUSEL (TINY VERSION) -->'
# The closing div seems to be indented with 12 spaces based on previous view_file
end_marker_stripped = '</div>' 
indentation = '            ' # 12 spaces

for line in lines:
    if start_marker in line:
        in_block = True
        found = True
        continue
    
    if in_block:
        # Check for the closing div. 
        # Based on view_file, the closing div is on line 1821 and has 12 spaces indentation.
        # We need to be careful not to stop too early if there are nested divs.
        # But looking at the content, the inner divs are indented further.
        # The closing div for the main container should be at the same indentation level as the start (or close to it).
        # Let's count divs to be safe? 
        # Actually, the block structure is:
        # <!-- ... -->
        # <div class="mt-12px" ...>
        # ...
        # </div>
        # so if we find the start marker, we are just before the div.
        # Let's just use the fact that I viewed the file and know the structure.
        # The closing div is at line 1821.
        # It is: "            </div>"
        if line.startswith(indentation + '</div>'):
            in_block = False
            continue
        continue
        
    new_lines.append(line)

if found:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print("Successfully removed the carousel section.")
else:
    print("Could not find the start marker.")
