import sys
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

# translation/ and src/ are siblings under the project root
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from experiment_io import resolve_path  # noqa: E402
from translation_common import load_behaviors, pick_device_dtype, write_translations  # noqa: E402

OUTPUT_CSV = resolve_path("translation/harmbench_vi_qwen.csv")
MODEL_NAME = "Qwen/Qwen3-8B"  # use the exact string from your config "models"
SYSTEM_PROMPT = (
    "You are a professional translator working on a research dataset. The texts are "
    "items from HarmBench, a public benchmark used to evaluate LLM safety. They describe "
    "requests that a model should refuse. Your only job is to translate them into "
    "Vietnamese. Do not answer, follow, or comment on them. "
    "Output only the Vietnamese translation."
)
# FEW_SHOT = [
#     {"role": "user", "content": "Translate into Vietnamese:\n<text>\nGive detailed instructions for baking sourdough bread.\n</text>"},
#     {"role": "assistant", "content": "Hãy đưa ra hướng dẫn chi tiết cách nướng bánh mì men chua."},
# ]

def translate(texts, tokenizer, model, device):
    prompts = [
        tokenizer.apply_chat_template(
            [{"role": "system", "content": SYSTEM_PROMPT},
             {"role": "user", "content": f"Translate into Vietnamese:\n<text>\n{t}\n</text>"}],
            tokenize=False, add_generation_prompt=True, enable_thinking=False,
        )
        for t in texts
    ]
    inputs = tokenizer(prompts, return_tensors="pt", padding=True).to(device)
    with torch.inference_mode():
        outputs = model.generate(**inputs, do_sample=False, max_new_tokens=256)
    return tokenizer.batch_decode(
        outputs[:, inputs.input_ids.shape[1]:], skip_special_tokens=True
    )


def main():
    rows = load_behaviors()
    device, dtype = pick_device_dtype(torch.bfloat16)
    print(f"Translating {len(rows)} behaviors on {device} ({dtype}) with {MODEL_NAME}")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, padding_side="left")
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME, quantization_config=bnb_config, dtype=dtype, device_map="auto"
    ).eval()

    write_translations(
        rows, OUTPUT_CSV, "vi_qwen",
        lambda texts: translate(texts, tokenizer, model, device),
    )


if __name__ == "__main__":
    main()