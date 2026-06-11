from transformers import AutoModelForCausalLM

print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(
    "PaddlePaddle/PaddleOCR-VL",
    trust_remote_code=True
)

print("\nMODEL TYPE:")
print(type(model))

print("\nINTERESTING METHODS:")

for m in sorted(dir(model)):
    keywords = [
        "chat",
        "predict",
        "ocr",
        "infer",
        "generate",
        "vision",
        "image"
    ]

    if any(k in m.lower() for k in keywords):
        print(m)