import os
import sys
from PIL import Image, ImageDraw

def main():
    W, H = 1024, 1024
    img = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    outline = (40, 30, 20)
    
    # teal wall
    d.rectangle([0, 0, W, 600], fill=(60, 160, 150))
    # window high center
    d.rectangle([380, 80, 644, 280], fill=(255, 245, 220), outline=outline, width=6)
    d.line([512, 80, 512, 280], fill=outline, width=4)
    d.line([380, 180, 644, 180], fill=outline, width=4)
    
    # wooden tabletop lower third
    d.rectangle([0, 600, W, H], fill=(140, 100, 60))
    # plank lines
    for y in [650, 720, 790, 860, 930]:
        d.line([0, y, W, y], fill=(100, 70, 40), width=3)
    
    # golden diagonal light from window
    for i in range(30):
        alpha = 255 - i * 8
        color = (255, 210, 120)
        d.polygon([(400+i*10, 600), (400+i*10+15, 600), (900+i*10, H), (900+i*10-15, H)], fill=color)
    
    # coffee puddle glossy ellipse
    d.ellipse([570, 835, 960, 930], fill=(30, 20, 15), outline=outline, width=6)
    d.ellipse([590, 845, 930, 915], fill=(45, 30, 20))
    
    # mug body teal rounded rect
    mug_body = [(670, 650), (930, 815)]
    d.rounded_rectangle(mug_body, radius=30, fill=(220, 235, 230), outline=outline, width=8)
    
    # mug mouth ellipse pale with dark coffee inside
    d.ellipse([630, 645, 700, 820], fill=(240, 245, 240), outline=outline, width=6)
    d.ellipse([638, 655, 692, 805], fill=(25, 18, 12))
    # white polka dots on coffee
    for cx, cy in [(650, 680), (670, 710), (655, 740), (675, 770)]:
        d.ellipse([cx-4, cy-4, cx+4, cy+4], fill=(255, 255, 255))
    
    # mug handle arc top right
    d.arc([880, 620, 970, 720], start=270, end=90, fill=outline, width=10)
    
    # coffee stream polygon from mouth bottom to puddle
    d.polygon([(665, 805), (655, 805), (620, 835), (640, 930), (680, 930), (670, 835)], fill=(25, 18, 12))
    
    # splash droplets frozen mid-air
    droplets = [(600, 800), (680, 780), (740, 820)]
    for x, y in droplets:
        d.ellipse([x-8, y-12, x+8, y+4], fill=(35, 25, 15))
        d.ellipse([x-5, y-10, x+5, y+2], fill=(55, 40, 25))
    
    # splash coronas on puddle
    for cx, cy in [(650, 850), (780, 860), (880, 870)]:
        d.ellipse([cx-15, cy-15, cx+15, cy+15], fill=(40, 28, 18), outline=(60, 40, 25), width=3)
    
    # two pale steam curls above mug
    steam_color = (200, 210, 205)
    for base_x in [720, 800]:
        pts = []
        for i in range(12):
            xx = base_x + (i % 2) * 8 - 4
            yy = 630 - i * 12
            pts.append((xx, yy))
        for i in range(len(pts)-1):
            d.line([pts[i], pts[i+1]], fill=steam_color, width=4)
    
    # cat tail: orange thick curved band wrapping LEFT/base of body only
    tail_pts = [(280, 720), (220, 750), (180, 800), (200, 850), (260, 860), (300, 830), (320, 780), (310, 730)]
    d.polygon(tail_pts, fill=(200, 120, 40), outline=outline, width=8)
    # striped tip
    for i in range(3):
        d.line([(190+i*10, 805), (230+i*10, 835)], fill=(160, 90, 30), width=6)
    
    # cat body round lighter belly
    d.ellipse([180, 580, 580, 900], fill=(210, 140, 50), outline=outline, width=8)
    d.ellipse([240, 650, 520, 870], fill=(240, 200, 120))
    
    # cat head (400, 470) r175
    d.ellipse([225, 295, 575, 645], fill=(210, 140, 50), outline=outline, width=8)
    
    # ears bases overlapping head drawn first pink inners
    # left ear
    d.polygon([(250, 330), (280, 180), (340, 300)], fill=(210, 140, 50), outline=outline, width=6)
    d.polygon([(265, 310), (288, 210), (315, 290)], fill=(255, 180, 180))
    # right ear
    d.polygon([(460, 300), (520, 180), (550, 330)], fill=(210, 140, 50), outline=outline, width=6)
    d.polygon([(480, 285), (512, 210), (530, 310)], fill=(255, 180, 180))
    
    # forehead stripes
    for y, w in [(310, 80), (330, 100), (350, 90)]:
        d.rectangle([360, y, 440, y+8], fill=(160, 100, 35))
    
    # huge white eyes pupils offset up-left with highlights
    # left eye
    d.ellipse([280, 380, 380, 480], fill=(255, 255, 255), outline=outline, width=4)
    d.ellipse([300, 390, 360, 450], fill=(30, 30, 30))
    d.ellipse([315, 400, 330, 415], fill=(255, 255, 255))
    # right eye
    d.ellipse([440, 380, 540, 480], fill=(255, 255, 255), outline=outline, width=4)
    d.ellipse([460, 390, 520, 450], fill=(30, 30, 30))
    d.ellipse([475, 400, 490, 415], fill=(255, 255, 255))
    
    # pink oval nose
    d.ellipse([385, 485, 435, 520], fill=(255, 160, 160), outline=outline, width=3)
    
    # flat deadpan mouth
    d.line([385, 525, 435, 525], fill=(80, 50, 30), width=4)
    d.line([410, 525, 410, 540], fill=(80, 50, 30), width=3)
    
    # fanning whiskers
    for i, y in enumerate([495, 510, 525]):
        d.line([350, y, 280, y-10], fill=(80, 70, 60), width=2)
        d.line([470, y, 540, y-10], fill=(80, 70, 60), width=2)
    
    # neat paws toe beans
    # left paw
    d.ellipse([220, 820, 300, 870], fill=(210, 140, 50), outline=outline, width=4)
    for bx in [235, 255, 275]:
        d.ellipse([bx, 840, bx+15, 855], fill=(255, 180, 180))
    # right paw
    d.ellipse([500, 820, 580, 870], fill=(210, 140, 50), outline=outline, width=4)
    for bx in [515, 535, 555]:
        d.ellipse([bx, 840, bx+15, 855], fill=(255, 180, 180))
    
    # one paw raised with coffee droplet (left paw raised)
    d.ellipse([200, 750, 280, 800], fill=(210, 140, 50), outline=outline, width=4)
    for bx in [215, 235, 255]:
        d.ellipse([bx, 770, bx+15, 785], fill=(255, 180, 180))
    # coffee droplet on raised paw
    d.ellipse([230, 730, 260, 760], fill=(30, 20, 15))
    d.ellipse([235, 733, 252, 750], fill=(50, 35, 20))
    
    # soft shadows under cat and mug
    d.ellipse([200, 890, 560, 920], fill=(100, 70, 40, 100))
    d.ellipse([650, 800, 950, 840], fill=(100, 70, 40, 100))
    
    # validate
    assert img.size == (W, H), f"Size mismatch: {img.size}"
    
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.png"
    img.save(out_path, 'PNG', optimize=True)
    size = os.path.getsize(out_path)
    print(f"Saved: {out_path} ({size} bytes)")
    
    # best-effort copy to /output if different
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            img.save('/output/entry.png', 'PNG', optimize=True)
        except:
            pass

if __name__ == '__main__':
    main()
