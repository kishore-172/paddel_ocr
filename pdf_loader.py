import fitz
import os

def pdf_to_images(pdf_path, output_dir="data/page_images"):
    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(pdf_path)

    image_paths = []

    for page_num in range(len(doc)):
        page = doc.load_page(page_num)

        pix = page.get_pixmap(dpi=300)

        image_path = f"{output_dir}/page_{page_num+1}.png"

        pix.save(image_path)

        image_paths.append(image_path)

    return image_paths