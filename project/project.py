import random
import math
from PIL import Image, ImageDraw
from fpdf import FPDF

# 8.5x11 inches at 300 DPI (landscape)
WIDTH = 3300
HEIGHT = 2550
MARGIN = 200  # safe margin for edge patterns

def main():
    # Seed for reproducibility
    seed_input = input("Enter design seed (0=random): ")
    seed = int(seed_input)
    if seed == 0:
        seed = random.randint(1, 100000)
    random.seed(seed)
    print("Design seed:", seed)

    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(img)

    draw_frame(draw)
    draw_edge_waves(draw, layers=random.randint(3,6))
    draw_edge_motifs(draw)
    draw_corner_rosettes(draw)

    # Save files using the seed to avoid overwriting
    img_filename = f"border_{seed}.png"
    pdf_filename = f"certificate_border_{seed}.pdf"
    img.save(img_filename)
    create_pdf(img_filename, pdf_filename)
    print(f"Files created: {img_filename}, {pdf_filename}")

# Draw basic rectangle frame
def draw_frame(draw):
    for i in range(8):
        draw.rectangle(
            (MARGIN+i, MARGIN+i, WIDTH-MARGIN-i, HEIGHT-MARGIN-i),
            outline="black"
        )

# Edge waves with multiple layers and harmonics
def draw_edge_waves(draw, layers=4):
    edges = ['top','bottom','left','right']
    for edge in edges:
        for layer in range(layers):
            amp1 = random.randint(10,50)
            amp2 = random.randint(5,25)
            freq1 = random.uniform(0.005,0.03)
            freq2 = random.uniform(0.01,0.05)
            phase1 = random.uniform(0, math.pi)
            phase2 = random.uniform(0, math.pi)
            offset = random.uniform(-3,3)
            points = []

            if edge in ['top','bottom']:
                y_base = MARGIN if edge=='top' else HEIGHT-MARGIN
                for x in range(MARGIN, WIDTH-MARGIN):
                    y = y_base + amp1*math.sin(x*freq1 + phase1)
                    y += amp2*math.sin(x*freq2 + phase2)
                    y += offset
                    points.append((x,y))
            else:  # left/right
                x_base = MARGIN if edge=='left' else WIDTH-MARGIN
                for y in range(MARGIN, HEIGHT-MARGIN):
                    x = x_base + amp1*math.sin(y*freq1 + phase1)
                    x += amp2*math.sin(y*freq2 + phase2)
                    x += offset
                    points.append((x,y))
            draw.line(points, fill="black", width=1)

# Repeating motifs along edges with random size/rotation
def draw_edge_motifs(draw):
    step = random.randint(100,180)
    # top and bottom edges
    for x in range(MARGIN, WIDTH-MARGIN, step):
        size = random.randint(15,35)
        draw.polygon([
            (x, MARGIN),
            (x+size, MARGIN-size),
            (x+2*size, MARGIN),
            (x+size, MARGIN+size)
        ], outline="black")
        draw.polygon([
            (x, HEIGHT-MARGIN),
            (x+size, HEIGHT-MARGIN-size),
            (x+2*size, HEIGHT-MARGIN),
            (x+size, HEIGHT-MARGIN+size)
        ], outline="black")
    # left and right edges
    for y in range(MARGIN, HEIGHT-MARGIN, step):
        size = random.randint(15,35)
        draw.polygon([
            (MARGIN, y),
            (MARGIN-size, y+size),
            (MARGIN, y+2*size),
            (MARGIN+size, y+size)
        ], outline="black")
        draw.polygon([
            (WIDTH-MARGIN, y),
            (WIDTH-MARGIN-size, y+size),
            (WIDTH-MARGIN, y+2*size),
            (WIDTH-MARGIN+size, y+size)
        ], outline="black")

# Corner rosettes with multiple overlapping spirograph-like curves
def draw_corner_rosettes(draw):
    corners = [
        (MARGIN, MARGIN),
        (WIDTH-MARGIN, MARGIN),
        (MARGIN, HEIGHT-MARGIN),
        (WIDTH-MARGIN, HEIGHT-MARGIN)
    ]
    for cx, cy in corners:
        for _ in range(random.randint(2,4)):
            draw_rosette(draw, cx, cy)

def draw_rosette(draw, cx, cy):
    points = []
    R = random.randint(60,120)
    a = random.randint(15,45)
    k = random.randint(6,12)
    for t in range(360):
        theta = math.radians(t)
        r = R + a*math.sin(k*theta)
        x = cx + r*math.cos(theta)
        y = cy + r*math.sin(theta)
        points.append((x,y))
    draw.line(points, fill="black", width=2)

# Create PDF from PNG
def create_pdf(image_file, pdf_file):
    pdf = FPDF(orientation="L", unit="pt", format=[WIDTH, HEIGHT])
    pdf.add_page()
    pdf.image(image_file, 0, 0, WIDTH, HEIGHT)
    pdf.output(pdf_file)

if __name__ == "__main__":
    main()