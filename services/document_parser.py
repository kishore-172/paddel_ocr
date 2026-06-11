class DocumentParser:

    @staticmethod
    def build_json(document):

        return {
            "text": document["text"],
            "confidence_scores":
                document["confidence_scores"]
        }