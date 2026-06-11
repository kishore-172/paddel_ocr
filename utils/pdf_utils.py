import fitz
from PIL import Image


def pdf_to_images(pdf_path):

    images = []

    pdf = fitz.open(pdf_path)

    for page_num in range(len(pdf)):

        page = pdf.load_page(page_num)

        pix = page.get_pixmap(
            matrix=fitz.Matrix(1.5, 1.5)
        )

        image = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        images.append(image)

    pdf.close()

    return images