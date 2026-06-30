from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "Qwen/Qwen3-0.6B"

print("Loading Qwen model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto",
    device_map="auto"
)

print("Qwen loaded successfully!")


def generate_fact(element):

    prompt = f"""
Write ONE interesting scientific fact about the chemical element {element['name']} ({element['symbol']}).

Rules:
- Maximum 3 sentences.
- Easy to understand.
- Don't repeat atomic number or atomic mass.
- Mention a real-world application or surprising property.
"""

    messages = [
        {"role": "user", "content": prompt}
    ]

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False
    )

    inputs = tokenizer(text, return_tensors="pt").to(model.device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=120,
        temperature=0.8,
        do_sample=True
    )

    answer = tokenizer.decode(
        outputs[0][inputs.input_ids.shape[-1]:],
        skip_special_tokens=True
    )

    return f"""
## 💡 AI Interesting Fact

{answer}
"""