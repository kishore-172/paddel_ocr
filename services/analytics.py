class OCRAnalytics:

    @staticmethod
    def generate(document):

        total_words = len(
            document["text"].split()
        )

        scores = [
            item["confidence"]
            for item in document["confidence_scores"]
        ]

        avg_confidence = (
            sum(scores) / len(scores)
            if scores else 0
        )

        return {
            "words": total_words,
            "avg_confidence":
                round(avg_confidence * 100, 2)
        }