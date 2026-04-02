
urls = [
    "https://i.ibb.co/QFQGdvpp/You-ve-Got-Jesus-In-Your-Heart.png",
    "https://i.ibb.co/HppyCB97/Teach-Peace.png",
    "https://i.ibb.co/vCPxWdb2/The-Rhythmic-Of-Raindrops.png",
    "https://i.ibb.co/5x8pTgQT/Take-It-Easy.png",
    "https://i.ibb.co/kgf16969/Silence-Of-Our-Hearts.png",
    "https://i.ibb.co/RJbBYJK/Make-Heaven-Crowded-Vintage-Quotes.png",
    "https://i.ibb.co/1t6GFnSF/Made-To-Worship.png",
    "https://i.ibb.co/Psd3hFxx/Jesus-T-Shirt-Design-Template.png",
    "https://i.ibb.co/0yW4K8KH/Jesus-The-One-I-Always-Believe-Faith-Of-God.png",
    "https://i.ibb.co/5X5vGtPz/Jesus-Name-Above-All-Names.png",
    "https://i.ibb.co/B1tYxpY/Jesus-Never-Fails.png",
    "https://i.ibb.co/h1DRMbTM/Jesus-Is-King.png",
    "https://i.ibb.co/ZRhy6XTj/Jesus-Forgive.png",
    "https://i.ibb.co/Z6Wwyh47/Jesus-Cross.png",
    "https://i.ibb.co/wrMQYjLG/God-s-Plan.png",
    "https://i.ibb.co/TxtrhCDk/Jesus-Created-with-a-Purpose.png",
    "https://i.ibb.co/p9gtJJB/God-Is-Everywhere.png",
    "https://i.ibb.co/1fDsKcmj/Fear-not-for-Jesus-Lion-of-Judah.png",
    "https://i.ibb.co/6ctS2M2f/Faith-Over-Fear.png",
    "https://i.ibb.co/KpSWsT3B/Faith-Over-Fear-2.png",
    "https://i.ibb.co/bj9QVCzz/Faith-Over-Fear-1.png",
    "https://i.ibb.co/ns4vL8Ls/Faith-Is-Believe-In-Jesus.png",
    "https://i.ibb.co/ZRMkT63z/Everlasting.png"
]

def extract_path(url):
    return url.replace("https://i.ibb.co/", "")

paths = [extract_path(u) for u in urls]

mid = len(paths) // 2
row1 = paths[:mid]
row2 = paths[mid:]

print("Row 1:")
print(str(row1).replace("'", '"'))
print("\nRow 2:")
print(str(row2).replace("'", '"'))
