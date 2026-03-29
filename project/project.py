import math
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 3300, 2550

def cubic_bezier(t, p0, p1, p2, p3):
    cx = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
    cy = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
    return cx, cy

def draw_layered_bezier(draw, cx, cy, segments, scale, complexity):
    for layer in range(complexity):
        full_path = []
        shift = layer * 3 
        for p0, p1, p2, p3 in segments:
            sp0 = (cx + p0[0]*scale, cy - p0[1]*scale + shift)
            sp1 = (cx + p1[0]*scale, cy - p1[1]*scale + shift)
            sp2 = (cx + p2[0]*scale, cy - p2[1]*scale + shift)
            sp3 = (cx + p3[0]*scale, cy - p3[1]*scale + shift)
            for i in range(0, 51):
                full_path.append(cubic_bezier(i/50, sp0, sp1, sp2, sp3))
        draw.line(full_path, fill="black", width=2)

def draw_final_balanced_paw(draw, cx, cy, global_scale, complexity):
    """
    Iteration 3:
    - Main Pad: Increased (1.1x of global)
    - Toe Pads: Reverted to standard scale (kept consistent)
    """
    import cv2
import numpy as np

def extract_contours_from_image(image_path):
    # 1. Load the image in grayscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    # 2. Use Canny Edge Detection to find the 'lines'
    # Adjust 100, 200 based on the image's contrast
    edges = cv2.Canny(img, 100, 200)
    
    # 3. Find coordinates of the contours
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 4. Return the points to be fed into your Guilloche/Bezier engine
    return contours
    
    # 1. MAIN PAD (ENLARGED)
    # We increased this from 0.75x to 1.1x for a bolder center
    main_scale = global_scale * 1.1 
    main_pad_segments = [
        ((-30, 30), (-15, 60), (15, 60), (30, 30)),
        ((30, 30), (45, 10), (35, -20), (20, -25)),
        ((20, -25), (10, -15), (-10, -15), (-20, -25)),
        ((-20, -25), (-35, -20), (-45, 10), (-30, 30))
    ]
    draw_layered_bezier(draw, cx, cy, main_pad_segments, main_scale, complexity)

    # 2. TOE PADS (STATIC SCALE)
    # Keeping the 4 pads consistent as requested
    toe_data = [
        (-50, 45, 0.8),  # Outer Left
        (-22, 85, 0.85), # Inner Left
        (22, 85, 0.85),  # Inner Right
        (50, 45, 0.8)    # Outer Right
    ]

    toe_shape = [
        ((0, -15), (-18, -15), (-18, 15), (0, 22)),
        ((0, 22), (18, 15), (18, -15), (0, -15))
    ]

    for tx, ty, t_scale in toe_data:
        # Standardized toe scale
        final_toe_scale = global_scale * t_scale
        draw_layered_bezier(draw, cx + tx*global_scale, cy - ty*global_scale, 
                            toe_shape, final_toe_scale, complexity)

# --- EXECUTION ---
img = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw = ImageDraw.Draw(img)

# Render with the new larger main pad
draw_final_balanced_paw(draw, WIDTH//2, HEIGHT//2, global_scale=4.5, complexity=8)

img.save("balanced_paw_v3.png")
print("Iteration 3 Complete: Larger main pad with consistent toe sizing.")