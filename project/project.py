import random
import math
from PIL import Image, ImageDraw
from fpdf import FPDF

WIDTH = 3300
HEIGHT = 2550
MARGIN = 200


def main(seed_override=None):

    if seed_override is None:
        seed = random.randint(1, 100000)
    else:
        seed = seed_override

    random.seed(seed)
    print("Seed:", seed)

    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(img)

    draw_frame(draw)
    draw_yarn_border(draw)

    img_filename = f"yarn_{seed}.png"
    pdf_filename = f"yarn_{seed}.pdf"

    img.save(img_filename)
    create_pdf(img_filename, pdf_filename)

    print("Saved:", img_filename, pdf_filename)


# simple frame
def draw_frame(draw):
    for i in range(6):
        draw.rectangle(
            (MARGIN+i, MARGIN+i, WIDTH-MARGIN-i, HEIGHT-MARGIN-i),
            outline="black"
        )


# MAIN YARN PATH
def draw_yarn_border(draw):

    points = []

    # rectangle dimensions
    w = WIDTH - 2*MARGIN
    h = HEIGHT - 2*MARGIN
    perimeter = 2*(w + h)

    # yarn parameters
    base_amp = random.randint(20, 40)
    base_freq = random.uniform(0.01, 0.03)

    t = 0
    steps = 20000   # increase for more wraps

    for i in range(steps):

        t += 1

        # move CCW along perimeter
        travel = (t * 6) % perimeter

        # slowly vary amplitude/frequency (adds realism)
        amp = base_amp + 10 * math.sin(t * 0.002)
        freq = base_freq + 0.01 * math.sin(t * 0.001)

        # --- START LOWER RIGHT, MOVE CCW ---
        if travel < h:
            # RIGHT EDGE (going UP)
            x = WIDTH - MARGIN
            y = HEIGHT - MARGIN - travel

            # oscillate horizontally
            x += amp * math.sin(travel * freq)

        elif travel < h + w:
            # TOP EDGE (going LEFT)
            t2 = travel - h
            x = WIDTH - MARGIN - t2
            y = MARGIN

            # oscillate vertically
            y += amp * math.sin(t2 * freq)

        elif travel < h + w + h:
            # LEFT EDGE (going DOWN)
            t2 = travel - (h + w)
            x = MARGIN
            y = MARGIN + t2

            # oscillate horizontally
            x += amp * math.sin(t2 * freq)

        else:
            # BOTTOM EDGE (going RIGHT)
            t2 = travel - (h + w + h)
            x = MARGIN + t2
            y = HEIGHT - MARGIN

            # oscillate vertically
            y += amp * math.sin(t2 * freq)

        # slight jitter → makes it look less perfect
        x += random.uniform(-30, 40)
        y += random.uniform(-40, 30)

        points.append((x, y))

    draw.line(points, fill="black", width=2)


def create_pdf(image_file, pdf_file):
    pdf = FPDF(orientation="L", unit="pt", format=[WIDTH, HEIGHT])
    pdf.add_page()
    pdf.image(image_file, 0, 0, WIDTH, HEIGHT)
    pdf.output(pdf_file)


if __name__ == "__main__":
    main()