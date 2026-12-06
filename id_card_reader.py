
from io import BytesIO
import re

import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR


_engine = None


def get_engine():

    global _engine

    if _engine is None:
        _engine = RapidOCR()

    return _engine


def read_id_card(image_bytes):

    # Open uploaded ID card
    image = Image.open(
        BytesIO(image_bytes)
    ).convert("RGB")

    image_array = np.array(image)

    # Extract text using RapidOCR
    result, _ = get_engine()(image_array)

    lines = []

    if result:

        for item in result:

            if len(item) >= 2 and item[1]:

                lines.append(str(item[1]).strip())

    extracted_text = "\n".join(lines)

    # Find registration number specifically
    # after labels such as RegNo, Reg No, Registration No.

    pattern = (
        r"REG(?:ISTRATION)?\s*NO\.?\s*[:#\-]?\s*"
        r"([A-Z0-9][A-Z0-9/-]{4,24})"
    )

    match = re.search(
        pattern,
        extracted_text,
        re.IGNORECASE
    )

    if match:

        detected_reg = re.sub(
            r"[^A-Z0-9]",
            "",
            match.group(1).upper()
        )

    else:

        detected_reg = ""

    return extracted_text, detected_reg
