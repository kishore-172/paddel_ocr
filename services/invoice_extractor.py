import re


class InvoiceExtractor:

    @staticmethod
    def extract(text):

        extracted = {
            "invoice_number": None,
            "invoice_date": None,
            "due_date": None,
            "gstin": None,
            "email": None,
            "phone": None,
            "website": None,
            "po_number": None
        }

        patterns = {
            "invoice_number":
                r"INV[/A-Z0-9\-]+",

            "gstin":
                r"\d{2}[A-Z]{5}\d{4}[A-Z]{1}[A-Z0-9]{3}",

            "email":
                r"[\w\.-]+@[\w\.-]+\.\w+",

            "website":
                r"(?:www\.)?[a-zA-Z0-9\-]+\.[a-zA-Z]{2,}",

            "phone":
                r"\+?\d[\d\s\-]{8,}",

            "po_number":
                r"PO[-/]?\d+"
        }

        for key, pattern in patterns.items():

            match = re.search(pattern, text)

            if match:
                extracted[key] = match.group()

        date_matches = re.findall(
            r"\d{1,2}\s?[A-Za-z]{3,9}\s?\d{4}",
            text
        )

        if len(date_matches) > 0:
            extracted["invoice_date"] = date_matches[0]

        if len(date_matches) > 1:
            extracted["due_date"] = date_matches[1]

        return extracted