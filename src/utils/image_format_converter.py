from PIL import Image
import sys
def convert_webp_to_jpg(input_path, output_path):
    """
    Converts a WebP image to JPG format.

    Args:   
        input_path (str): The path to the input WebP file.
        output_path (str): The path to save the output JPG file.
    """

    input_path = sys.argv[1]
    output_path = sys.argv[2]
    try:

        img = Image.open(input_path)
        if img.mode in ('RGBA', 'LA'):
            img = img.convert('RGB')

        img.save(output_path, 'jpeg')
        print(f"Successfully converted '{input_path}' to '{output_path}'")
    except FileNotFoundError:
        print(f"Error: Input file '{input_path}' not found.")
    except Exception as e:
        print(f"An error occurred during conversion: {e}")

# Example usage:
input_webp_file = sys.argv[1]
output_jpg_file = sys.argv[2]

convert_webp_to_jpg(input_webp_file, output_jpg_file)