from io import BytesIO

from PIL import Image


def convert_to_webp(
    uploaded_file,
    quality=75,
    max_width=800,
    method=6,
):
    img = Image.open(uploaded_file)

    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA" if "A" in img.mode else "RGB")

    original_size = uploaded_file.size

    if img.width > max_width:
        ratio = max_width / img.width
        new_height = int(img.height * ratio)
        img = img.resize((max_width, new_height), Image.LANCZOS)

    output = BytesIO()
    img.save(
        output,
        format="WEBP",
        quality=quality,
        method=method,
    )

    compressed_size = output.tell()
    gain = round(
        (original_size - compressed_size) / original_size * 100,
        1,
    )
    
    output.seek(0)

    return output, {
        "before": original_size,
        "after": compressed_size,
        "gain": gain,
        "width": img.width,
        "height": img.height,
    }
