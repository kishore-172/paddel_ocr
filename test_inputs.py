from PIL import Image
from transformers import AutoProcessor

processor = AutoProcessor.from_pretrained(
    "PaddlePaddle/PaddleOCR-VL",
    trust_remote_code=True
)

img = Image.open("invoice_test_sample.png").convert("RGB")

inputs = processor(
    text="<|IMAGE_PLACEHOLDER|>\nExtract all text.",
    images=img,
    return_tensors="pt"
)

print(inputs.keys())

for k,v in inputs.items():
    try:
        print(k, v.shape)
    except:
        print(k, type(v))