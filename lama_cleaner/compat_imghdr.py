"""Small Python 3.13 replacement for the removed stdlib imghdr module."""


def what(file, h=None):
    if h is None:
        if hasattr(file, "read"):
            location = file.tell()
            h = file.read(32)
            file.seek(location)
        else:
            with open(file, "rb") as f:
                h = f.read(32)

    if h.startswith(b"\xff\xd8"):
        return "jpeg"
    if h.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if h[:6] in (b"GIF87a", b"GIF89a"):
        return "gif"
    if h.startswith(b"BM"):
        return "bmp"
    if h.startswith(b"RIFF") and h[8:12] == b"WEBP":
        return "webp"
    if h[:4] in (b"II*\x00", b"MM\x00*"):
        return "tiff"
    return None
