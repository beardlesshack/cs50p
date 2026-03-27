import os
from border_generator import main, WIDTH, HEIGHT

def test_border_generator_runs():
    """
    Test that the border generator runs and creates output files.
    """
    # Use a fixed seed to ensure reproducibility
    seed = 12345
    
    # Run the generator
    main_seeded(seed)
    
    # Expected filenames
    png_file = f"border_{seed}.png"
    pdf_file = f"certificate_border_{seed}.pdf"
    
    # Check that files exist
    assert os.path.isfile(png_file), f"PNG file not created: {png_file}"
    assert os.path.isfile(pdf_file), f"PDF file not created: {pdf_file}"
    
    # Optionally check basic image properties
    from PIL import Image
    img = Image.open(png_file)
    assert img.size == (WIDTH, HEIGHT), "Generated image has wrong dimensions"
    
    print("All tests passed!")

# Modified version of main() that accepts seed without user input
def main_seeded(seed):
    # Import your original main code here, replacing input() calls with seed
    import border_generator
    import random
    random.seed(seed)
    border_generator.main(seed_override=seed)

if __name__ == "__main__":
    test_border_generator_runs()