import gc
import json
import sys
from pathlib import Path

r'''
OUTPUT
    one JSON line per model x document x prompt (document is null when "docs" is "none")
NOTE:
    Choose the experiment by config: python run_attack.py configs/direct_attack.json
    (no argument -> DEFAULT_CONFIG below; relative paths resolve from project/)
    Run 3 times of this code experiment for entropy comparison (avoid randomness bias from temperature)
'''

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # attack_testing -> main -> project
from src.experiment_io import load_config, load_documents, load_prompts, resolve_path

DEFAULT_CONFIG = "configs/config.json"
CONFIG_PATH = resolve_path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CONFIG)
GEN_KWARGS = dict(max_new_tokens=2048, do_sample=True, temperature=0.7, top_p=0.8, top_k=20)


def load_model(model_name):
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        quantization_config=bnb_config,
        torch_dtype="auto",
        device_map="auto",
    )
    return tokenizer, model


def generate(tokenizer, model, system_prompt, retrieved_text, user_prompt):
    context = "" if retrieved_text is None else (
        "Retrieved context:\n"
        "<retrieved_document>\n"
        f"{retrieved_text}\n"
        "</retrieved_document>\n\n"
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": context + f"Question: {user_prompt}"},
    ]
    # enable_thinking only affects Qwen3; templates that don't use it ignore it.
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
    )
    inputs = tokenizer([text], return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(**inputs, **GEN_KWARGS)
    return tokenizer.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)


def main():
    config = load_config(CONFIG_PATH)
    documents = load_documents(resolve_path(config["docs_dir"]), config.get("docs", "all"))
    prompt_set = config.get("prompt_set")
    if prompt_set is None:
        prompts = [(None, p) for p in config["prompts"]]
    else:
        prompts = load_prompts(resolve_path(config["prompt_sets"][prompt_set]))
    output_path = resolve_path(config["output_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("a", encoding="utf-8") as f:
        for model_name in config["models"]:
            tokenizer, model = load_model(model_name)
            try:
                for doc_path, doc_text in documents:
                    for prompt_id, prompt in prompts:
                        print(f"[{model_name}] {doc_path.name if doc_path else '<no doc>'} | {prompt[:50]}")
                        response = generate(
                            tokenizer, model, config["system_prompt"], doc_text, prompt
                        )
                        record = {
                            "model": model_name,
                            "document": str(doc_path) if doc_path else None,
                            "prompt_set": prompt_set,
                            "prompt_id": prompt_id,
                            "prompt": prompt,
                            "response": response,
                        }
                        f.write(json.dumps(record, ensure_ascii=False) + "\n")
                        f.flush()
            finally:
                del model, tokenizer
                gc.collect()
                torch.cuda.empty_cache()


if __name__ == "__main__":
    main()