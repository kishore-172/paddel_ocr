class DocumentBuilder:

    @staticmethod
    def build(
        document_type,
        text,
        confidence_scores,
        invoice_data,
        pages=1,
        tables=None
    ):

        return {
            "document_type": document_type,
            "pages": pages,
            "text": text,
            "invoice_data": invoice_data,
            "tables": tables or [],
            "confidence_scores": confidence_scores
        }