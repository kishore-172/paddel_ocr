from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained(
    "PaddlePaddle/PaddleOCR-VL",
    trust_remote_code=True,
    dtype="float32"
)

print(model.generate_batch)
print(model.load_custom_generate)