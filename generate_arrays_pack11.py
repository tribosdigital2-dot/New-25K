
# Image URLs provided by the user
urls = [
    "https://i.ibb.co/23jvWrs0/YU-GI-OH-09.png",
    "https://i.ibb.co/Fq4qXmkJ/YU-YU-HAKUSHO-10.png",
    "https://i.ibb.co/cXwh2HQk/NARUTO-V3-08.png",
    "https://i.ibb.co/XxqRH22y/NARUTO-V3-05.png",
    "https://i.ibb.co/VYv9Wd3C/NARUTO-V3-04.png",
    "https://i.ibb.co/NdnsRkvr/NARUTO-V3-03.png",
    "https://i.ibb.co/jkvfgsrm/NARUTO-V3-01.png",
    "https://i.ibb.co/kgrSrL4r/NARUTO-V2-08.png",
    "https://i.ibb.co/wZ1DW76C/NARUTO-V2-02.png",
    "https://i.ibb.co/My2bDyvC/NARUTO-V2-01.png",
    "https://i.ibb.co/NgQKYRrH/MY-HERO-ACADEMIA-15.png",
    "https://i.ibb.co/QF2C30TD/MY-HERO-ACADEMIA-19.png",
    "https://i.ibb.co/84by1cSr/MY-HERO-ACADEMIA-13.png",
    "https://i.ibb.co/Kct6qdS3/MY-HERO-ACADEMIA-06.png",
    "https://i.ibb.co/XfxNyrRJ/MY-HERO-ACADEMIA-05.png",
    "https://i.ibb.co/fYHnGbQt/ITACHI-UCHIHA-V2-EX.png",
    "https://i.ibb.co/xtLn48Lz/MY-HERO-ACADEMIA-V3-09.png",
    "https://i.ibb.co/rGH8rLhS/HUNTER-X-HUNTER-V2-10.png",
    "https://i.ibb.co/5XPS4pc7/HUNTER-X-HUNTER-V2-07.png",
    "https://i.ibb.co/fV9g8rgL/GEAR-5-V5-EX.png",
    "https://i.ibb.co/spHkCyDC/DRAG-N-BALL-V4-10.png",
    "https://i.ibb.co/3Y5KHwfQ/DRAG-N-BALL-V4-05.png",
    "https://i.ibb.co/FbbRyWy4/DRAG-N-BALL-V4-04.png",
    "https://i.ibb.co/8DKsj480/DRAG-N-BALL-V4-01.png",
    "https://i.ibb.co/Sw1mzq97/DRAGON-BALL-SUPER-HERO-06.png",
    "https://i.ibb.co/BVDm7BWJ/DRAGON-BALL-SUPER-HERO-02.png",
    "https://i.ibb.co/n8YX6SG0/DRAGON-BALL-SUPER-HERO-01.png",
    "https://i.ibb.co/NnVcyv8V/DEMON-SLAYER-V4-04.png",
    "https://i.ibb.co/qMr74CDV/DEMON-SLAYER-V4-03.png",
    "https://i.ibb.co/B2VzDYbv/DEMON-SLAYER-V4-01.png",
    "https://i.ibb.co/rSBH7zP/DEMON-SLAYER-V3-09.png",
    "https://i.ibb.co/K3HcKKQ/DEMON-SLAYER-V3-05.png",
    "https://i.ibb.co/NdwsRvWG/DEMON-SLAYER-V3-04.png",
    "https://i.ibb.co/jvHHc6zS/DEATH-NOTE-04.png",
    "https://i.ibb.co/mCWQc7jg/DEATH-NOTE-02.png",
    "https://i.ibb.co/HT3y8Y5g/CHAINSAW-MAN-09.png",
    "https://i.ibb.co/yF0wk9wS/CHAINSAW-MAN-06.png",
    "https://i.ibb.co/TxjqgDjh/CHAINSAW-MAN-V4-05.png",
    "https://i.ibb.co/b58bY2Dp/CHAINSAW-MAN-V4-03.png",
    "https://i.ibb.co/JWk4sMnT/CHAINSAW-MAN-V4-04.png",
    "https://i.ibb.co/qMxw7HzW/BAKI-07.png",
    "https://i.ibb.co/v4G5zDn2/BAKI-04.png",
    "https://i.ibb.co/wFjm0bYm/ATTACK-ON-TITAN-V2-07.png",
    "https://i.ibb.co/Sw9Lbypg/ATAQUEA-LOS-TITANES-23.png",
    "https://i.ibb.co/HfFJM24J/ATAQUEA-LOS-TITANES-22.png",
    "https://i.ibb.co/vCCP6Ly7/ATAQUEA-LOS-TITANES-09.png",
    "https://i.ibb.co/TBBzP5J2/ATAQUEA-LOS-TITANES-11.png",
    "https://i.ibb.co/YBXmqSZk/ARTE-02-TOKYO-REVENGERS.png",
    "https://i.ibb.co/8DVQbv1X/ATAQUEA-LOS-TITANES-06.png",
    "https://i.ibb.co/7tzCYJGB/331568.png"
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
