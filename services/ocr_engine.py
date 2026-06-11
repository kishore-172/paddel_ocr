from paddleocr import PaddleOCR
import tempfile


class OCREngine:

    def __init__(self):

        self.ocr = PaddleOCR(
            lang="en",
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False
        )

    def extract_document(self, image):

        image.thumbnail((1500, 1500))

        with tempfile.NamedTemporaryFile(
            suffix=".png",
            delete=False
        ) as tmp:

            image.save(tmp.name)

            result = self.ocr.predict(tmp.name)

        text_lines = []
        confidence_scores = []

        for res in result:

            if isinstance(res, dict):

                texts = res.get("rec_texts", [])
                scores = res.get("rec_scores", [])

                for txt, score in zip(texts, scores):

                    text_lines.append(txt)

                    confidence_scores.append(
                        {
                            "text": txt,
                            "confidence": round(float(score), 4)
                        }
                    )

        return {
            "text": "\n".join(text_lines),
            "confidence_scores": confidence_scores,
            "raw_result": result
        }