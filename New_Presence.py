from PIL import Image, ImageOps, ImageStat

kleuren = {
    'navy': '#1f3a93', 'pine': '#1e6b4a', 'mint': '#98e6c0',
    'tan': '#d2b48c', 'sky': '#87ceeb', 'plum': '#8e4585',
}

basis = Image.open('pbf/static/pbf/disk_white.png').convert('RGBA')
alpha = basis.getchannel('A')
grijs = basis.convert('L')
gemiddeld = ImageStat.Stat(grijs, alpha.point(lambda a: 255 if a > 128 else 0)).mean[0]

for naam, code in kleuren.items():
    rgb = [int(code[i:i+2], 16) for i in (1, 3, 5)]
    kanalen = [grijs.point(lambda g, c=c: min(255, round(g * c / gemiddeld))) for c in rgb]
    Image.merge('RGBA', (*kanalen, alpha)).save(f'pbf/static/pbf/disk_{naam}.png')
    print('Made:', naam)