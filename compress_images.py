from PIL import Image
import os

# Path to your images folder
IMAGE_FOLDER = os.path.join('static', 'images')

# Desired compression quality (lower = smaller file size)
QUALITY = 75  # good balance for web use


def compress_image(file_path):
    """Compress and convert image to optimized WebP."""
    try:
        # Open image
        img = Image.open(file_path).convert("RGB")

        # Create output path with .webp extension
        base, ext = os.path.splitext(file_path)
        output_path = base + ".webp"

        # Save as WebP
        img.save(output_path, "webp", quality=QUALITY, optimize=True, method=6)

        # Show size comparison
        old_size = os.path.getsize(file_path) / 1024
        new_size = os.path.getsize(output_path) / 1024
        print(f"✅ {os.path.basename(file_path)} compressed: {old_size:.1f}KB → {new_size:.1f}KB")

    except Exception as e:
        print(f"⚠️ Error compressing {file_path}: {e}")


def main():
    if not os.path.exists(IMAGE_FOLDER):
        print(f"❌ Folder not found: {IMAGE_FOLDER}")
        return

    print(f"🔍 Compressing images in {IMAGE_FOLDER}...\n")

    for root, _, files in os.walk(IMAGE_FOLDER):
        for file in files:
            file_path = os.path.join(root, file)

            # Skip already optimized small webp files
            if file.endswith(".webp"):
                compress_image(file_path)
            elif file.lower().endswith((".jpg", ".jpeg", ".png")):
                compress_image(file_path)

    print("\n✅ All images processed!")


if __name__ == "__main__":
    main()
