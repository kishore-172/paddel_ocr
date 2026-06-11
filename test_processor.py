from PIL import Image
import torch

from transformers import (
    AutoProcessor,
    AutoModelForCausalLM
)

MODEL_NAME = "PaddlePaddle/PaddleOCR-VL"

print("Loading processor...")
processor = AutoProcessor.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True,
    dtype=torch.float32
)

print("Opening image...")
image = Image.open("invoice_test_sample.png").convert("RGB")

prompt = "<|IMAGE_PLACEHOLDER|>\nExtract all text from this document."

inputs = processor(
    text=prompt,
    images=image,
    return_tensors="pt"
)

print("Generating...")

with torch.no_grad():

    outputs = model.generate(
        **inputs,
        max_new_tokens=512,
        do_sample=False
    )

print("Decoding...")

result = processor.batch_decode(
    outputs,
    skip_special_tokens=True
)

print(result[0])