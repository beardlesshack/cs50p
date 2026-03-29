import random
import math
from PIL import Image, ImageDraw
from fpdf import FPDF

# 8.5x11 inches at 300 DPI (landscape)
WIDTH = 3300
HEIGHT = 2550
MARGIN = 250  

def draw_cat_head(draw, cx, cy, size, orientation='up'):
    """
    Draws a cat head centered at cx, cy.
    Orientation: 'up', 'down', 'left', 'right' (to face outside the border)
    """
    r = size
    # Draw Head (Ellipse)
    draw.ellipse([cx-r, cy-int(r*0.8), cx+r, cy+int(r*0.8)], outline="black", width=3)
    
    # Ear Math: Determine direction of ear peaks based on orientation
    # Peak points away from the center of the certificate
    ear_size = int(r * 0.7)
    spread = int(r * 0.5)

    if orientation == 'up':
        ears = [((cx-spread, cy-int(r*0.5)), (cx-r, cy-r-ear_size)), # Left
                ((cx+spread, cy-int(r*0.5)), (cx+r, cy-r-ear_size))] # Right
    elif orientation == 'down':
        ears = [((cx-spread, cy+int(r*0.5)), (cx-r, cy+r+ear_size)),
                ((cx+spread, cy+int(r*0.5)), (cx+r, cy+r+ear_size))]
    elif orientation == 'left':
        ears = [((cx-int(r*0.5), cy-spread), (cx-r-ear_size, cy-r)),
                ((cx-int(r*0.5), cy+spread), (cx-r-ear_size, cy+r))]
    else: # right
        ears = [((cx+int(r*0.5), cy-spread), (cx+r+ear_size, cy-r)),
                ((cx+int(r*0.5), cy+spread), (cx+r+ear_size, cy+r))]

    for base, peak in ears:
        # Drawing simple triangles for ears
        draw.line([base, peak], fill="black", width=3)
        # Connect peak back to head side
        side_connect = (peak[0] + (base[0]-peak[0])*0.2, base[1] + (base[1]-peak[1])*0.5)
        draw.line([peak, (base[0]+(peak[0]-base[0])//2, base[1]+size//2)], fill="black", width=3)

def draw_cat_border(draw):
    step = 250 
    cat_size = 40
    
    # Top and Bottom Edges
    for x in range(MARGIN + step, WIDTH - MARGIN, step):
        draw_cat_head(draw, x, MARGIN, cat_size, 'up')
        draw_cat_head(draw, x, HEIGHT - MARGIN, cat_size, 'down')
        
    # Left and Right Edges
    for y in range(MARGIN + step, HEIGHT - MARGIN, step):
        draw_cat_head(draw, MARGIN, y, cat_size, 'left')
        draw_cat_head(draw, WIDTH - MARGIN, y, cat_size, 'right')

def draw_corner_cats(draw):
    corners = [
        (MARGIN, MARGIN, 'up'),
        (WIDTH-MARGIN, MARGIN, 'up'),
        (MARGIN, HEIGHT-MARGIN, 'down'),
        (WIDTH-MARGIN, HEIGHT-MARGIN, 'down')
    ]
    for cx, cy, orient in corners:
        # Large Hero Cats for the corners
        draw_cat_head(draw, cx, cy, size=100, orientation=orient)

def main():
    seed = random.randint(1, 100000)
    random.seed(seed)
    
    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(img)

    # 1. Subtle frame lines
    draw.rectangle([MARGIN, MARGIN, WIDTH-MARGIN, HEIGHT-MARGIN], outline="black", width=2)
    
    # 2. Add the feline elements
    draw_cat_border(draw)
    draw_corner_cats(draw)

    img.save(f"cat_border_{seed}.png")
    print(f"Design saved with seed: {seed}")

if __name__ == "__main__":
    main()