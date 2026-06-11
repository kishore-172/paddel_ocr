class DocumentClassifier:

    @staticmethod
    def classify(text):

        text_lower = text.lower()

        if any(
            x in text_lower
            for x in [
                "invoice",
                "gstin",
                "invoice no",
                "due date"
            ]
        ):
            return "invoice"

        if any(
            x in text_lower
            for x in [
                "prescription",
                "dosage",
                "tablet",
                "doctor"
            ]
        ):
            return "prescription"

        if any(
            x in text_lower
            for x in [
                "lab report",
                "reference range",
                "test result"
            ]
        ):
            return "lab_report"

        return "unknown"