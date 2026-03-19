import easyocr
import tempfile

def extract_text(image_bytes):

    reader = easyocr.Reader(['en'])   # moved inside function

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(image_bytes)
        image_path = tmp.name

    result = reader.readtext(image_path)

    texts = []

    for r in result:
        texts.append(r[1])

    return texts