"""Gate checks for the embedded picture.

The bounty gate accepts one whole PNG or JPEG, at most 1024x1024 and
1 MiB. main.py embeds a 1024x1024 JPEG (276097 bytes); this module
re-checks the size and the JPEG frame markers at run time so a
corrupted embed fails loudly instead of writing junk to the output.
"""

MAX_BYTES = 1048576  # 1 MiB
MAX_DIMENSION = 1024
JPEG_SOI = b"\xff\xd8"  # start of image
JPEG_EOI = b"\xff\xd9"  # end of image


def check_image(image):
    """Raise ValueError unless image is a whole JPEG within the gate."""
    if not 0 < len(image) <= MAX_BYTES:
        raise ValueError(
            f"embedded image is {len(image)} bytes, over the 1 MiB gate"
        )
    if not image.startswith(JPEG_SOI) or not image.endswith(JPEG_EOI):
        raise ValueError("embedded image is not a whole JPEG frame")
    return len(image)
