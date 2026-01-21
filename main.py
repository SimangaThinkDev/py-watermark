import os
from PIL import Image

def add_image_watermark(input_folder:str, output_folder:str, watermark_path, opacity=128):
    # Create output folder if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Load watermark image once
    watermark = Image.open(watermark_path).convert("RGBA")

    for filename in os.listdir(input_folder):
        if not filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue

        image_path = os.path.join(input_folder, filename)
        image = Image.open(image_path).convert("RGBA")

        width, height = image.size

        # Scale watermark to 1/40th the width of the image
        new_w = width // 40
        ratio = new_w / watermark.width
        new_h = int(watermark.height * ratio)
        resized_watermark = watermark.resize((new_w * 8, new_h * 8), Image.LANCZOS)

        # Calculate bottom-right position (with small padding)
        wm_width, wm_height = resized_watermark.size
        x = width - wm_width - 20 # Increase Padding
        y = height - wm_height - 20 # Increase Padding

        # Create a transparent layer and paste watermark onto it
        watermark_layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
        watermark_layer.paste(resized_watermark, (x, y), resized_watermark)

        # Combine image + watermark
        watermarked = Image.alpha_composite(image, watermark_layer)

        # Save result
        output_path = os.path.join(output_folder, filename)
        watermarked.convert("RGB").save(output_path, quality=95)

        print(f"✔ Watermarked {filename}")

# Example usage:
add_image_watermark(
    input_folder="mathomo_first_workshop",
    output_folder="output_images",
    watermark_path="logo.png"  # your favicon or logo file
)
