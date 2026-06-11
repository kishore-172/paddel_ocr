from paddleocr import PaddleOCR

ocr = PaddleOCR()

result = ocr.predict("invoice_test_sample.png")

print(result)