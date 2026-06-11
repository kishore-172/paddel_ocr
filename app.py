import streamlit as st
import tempfile
import json
from PIL import Image

from services.ocr_engine import OCREngine
from services.invoice_extractor import InvoiceExtractor
from services.document_classifier import DocumentClassifier
from services.document_builder import DocumentBuilder
from services.analytics import OCRAnalytics

from utils.pdf_utils import pdf_to_images

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="OCR Intelligence Platform",
    layout="wide"
)

# --------------------------------------------------
# LOAD OCR ENGINE ONCE
# --------------------------------------------------

@st.cache_resource
def load_ocr_engine():
    return OCREngine()

ocr_engine = load_ocr_engine()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📄 OCR Intelligence Platform")

st.caption(
    "OCR • Document Classification • Invoice Intelligence • Analytics"
)

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Image or PDF",
    type=["png", "jpg", "jpeg", "pdf"]
)

# --------------------------------------------------
# PROCESS FILE
# --------------------------------------------------

if uploaded_file:

    extension = uploaded_file.name.split(".")[-1].lower()

    # ==================================================
    # IMAGE
    # ==================================================

    if extension in ["png", "jpg", "jpeg"]:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        with st.spinner("Running OCR..."):

            document = ocr_engine.extract_document(
                image
            )

        # ----------------------------------------------
        # DOCUMENT CLASSIFICATION
        # ----------------------------------------------

        document_type = (
            DocumentClassifier.classify(
                document["text"]
            )
        )

        # ----------------------------------------------
        # INVOICE EXTRACTION
        # ----------------------------------------------

        invoice_data = (
            InvoiceExtractor.extract(
                document["text"]
            )
        )

        # ----------------------------------------------
        # MASTER JSON
        # ----------------------------------------------

        master_json = (
            DocumentBuilder.build(
                document_type=document_type,
                text=document["text"],
                confidence_scores=document[
                    "confidence_scores"
                ],
                invoice_data=invoice_data,
                pages=1
            )
        )

        # ----------------------------------------------
        # ANALYTICS
        # ----------------------------------------------

        analytics = (
            OCRAnalytics.generate(
                master_json
            )
        )

        # ----------------------------------------------
        # METRICS
        # ----------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Words Extracted",
            analytics["words"]
        )

        col2.metric(
            "Average Confidence",
            f"{analytics['avg_confidence']}%"
        )

        col3.metric(
            "Document Type",
            document_type
        )

        # ----------------------------------------------
        # OCR TEXT
        # ----------------------------------------------

        st.subheader("Extracted Text")

        st.text_area(
            "OCR Output",
            document["text"],
            height=350
        )

        # ----------------------------------------------
        # INVOICE INTELLIGENCE
        # ----------------------------------------------

        st.subheader("Invoice Intelligence")

        st.json(invoice_data)

        # ----------------------------------------------
        # MASTER DOCUMENT JSON
        # ----------------------------------------------

        st.subheader("Structured Document")

        st.json(master_json)

        # ----------------------------------------------
        # CONFIDENCE SCORES
        # ----------------------------------------------

        with st.expander(
            "View Confidence Scores"
        ):
            st.json(
                document["confidence_scores"]
            )

        # ----------------------------------------------
        # DOWNLOADS
        # ----------------------------------------------

        st.subheader("Downloads")

        txt_col, json_col = st.columns(2)

        with txt_col:

            st.download_button(
                "📄 Download TXT",
                document["text"],
                file_name="ocr_output.txt"
            )

        with json_col:

            st.download_button(
                "📦 Download JSON",
                json.dumps(
                    master_json,
                    indent=4,
                    ensure_ascii=False,
                    default=str
                ),
                file_name="ocr_output.json"
            )

    # ==================================================
    # PDF
    # ==================================================

    else:

        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as tmp:

            tmp.write(
                uploaded_file.read()
            )

            pdf_path = tmp.name

        pages = pdf_to_images(
            pdf_path
        )

        all_text = []
        all_confidences = []

        for idx, page in enumerate(pages):

            with st.spinner(
                f"Processing Page {idx+1}"
            ):

                document = (
                    ocr_engine.extract_document(
                        page
                    )
                )

            all_text.append(
                document["text"]
            )

            all_confidences.extend(
                document["confidence_scores"]
            )

        final_text = "\n\n".join(
            all_text
        )

        document_type = (
            DocumentClassifier.classify(
                final_text
            )
        )

        invoice_data = (
            InvoiceExtractor.extract(
                final_text
            )
        )

        master_json = (
            DocumentBuilder.build(
                document_type=document_type,
                text=final_text,
                confidence_scores=all_confidences,
                invoice_data=invoice_data,
                pages=len(pages)
            )
        )

        analytics = (
            OCRAnalytics.generate(
                master_json
            )
        )

        # ----------------------------------------------
        # METRICS
        # ----------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Pages",
            len(pages)
        )

        col2.metric(
            "Words",
            analytics["words"]
        )

        col3.metric(
            "Avg Confidence",
            f"{analytics['avg_confidence']}%"
        )

        col4.metric(
            "Document Type",
            document_type
        )

        # ----------------------------------------------
        # OCR TEXT
        # ----------------------------------------------

        st.subheader("Extracted Text")

        st.text_area(
            "PDF OCR Output",
            final_text,
            height=450
        )

        # ----------------------------------------------
        # INVOICE INTELLIGENCE
        # ----------------------------------------------

        st.subheader(
            "Invoice Intelligence"
        )

        st.json(
            invoice_data
        )

        # ----------------------------------------------
        # STRUCTURED JSON
        # ----------------------------------------------

        st.subheader(
            "Structured Document"
        )

        st.json(
            master_json
        )

        # ----------------------------------------------
        # DOWNLOADS
        # ----------------------------------------------

        st.subheader("Downloads")

        txt_col, json_col = st.columns(2)

        with txt_col:

            st.download_button(
                "📄 Download TXT",
                final_text,
                file_name="pdf_ocr_output.txt"
            )

        with json_col:

            st.download_button(
                "📦 Download JSON",
                json.dumps(
                    master_json,
                    indent=4,
                    ensure_ascii=False,
                    default=str
                ),
                file_name="pdf_ocr_output.json"
            )