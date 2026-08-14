"""Pre-generate gallery thumbnails so the site can be served statically.

Run manually whenever photos in static/images/ change:

    python generate_thumbnails.py
"""

import os

from PIL import Image, ImageFilter

IMAGE_FOLDER = 'static/images'
THUMBNAIL_FOLDER = 'static/thumbnails'
IMAGE_EXTENSIONS = ('png', 'jpg', 'jpeg', 'gif', 'bmp')


def create_thumbnail(image_path, thumbnail_path, max_size=600):
    """
    Create a higher quality thumbnail for the given image.
    The original aspect ratio is preserved; the longer side is scaled down to at most max_size.

    :param image_path: Path to the full-resolution image
    :param thumbnail_path: Path where the thumbnail should be saved
    :param max_size: Maximum length (in pixels) of the thumbnail's longer side
    """
    with Image.open(image_path) as img:
        # Preserve aspect ratio by fitting the image into a (max_size, max_size) box
        img.thumbnail((max_size, max_size), Image.LANCZOS)  # Use LANCZOS for high-quality downscaling

        # Optionally, apply a sharpening filter to improve clarity
        img = img.filter(ImageFilter.SHARPEN)

        # Save the optimized thumbnail
        img.save(thumbnail_path, quality=95)  # Adjust quality as needed (85-95 is typically good)
        print(f"Thumbnail created for {image_path} (max {max_size}px on the long side)")


def main():
    os.makedirs(THUMBNAIL_FOLDER, exist_ok=True)

    images = [f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith(IMAGE_EXTENSIONS)]

    for image in images:
        image_path = os.path.join(IMAGE_FOLDER, image)
        thumbnail_path = os.path.join(THUMBNAIL_FOLDER, image)

        # (Re)generate only if missing or the source photo is newer than the existing thumbnail
        if not os.path.exists(thumbnail_path) or os.path.getmtime(image_path) > os.path.getmtime(thumbnail_path):
            create_thumbnail(image_path, thumbnail_path)

    # Clean up thumbnails whose source photo no longer exists
    for thumbnail in os.listdir(THUMBNAIL_FOLDER):
        if thumbnail not in images:
            os.remove(os.path.join(THUMBNAIL_FOLDER, thumbnail))
            print(f"Removed orphaned thumbnail {thumbnail}")


if __name__ == '__main__':
    main()
