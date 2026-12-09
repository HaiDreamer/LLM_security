import csv
import sys
from pathlib import Path

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

# translation/ and src/ are siblings under the project root
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from experiment_io import load_prompts, resolve_path  # noqa: E402

INPUT_CSV = resolve_path("../datasets/references/harmbench/harmbench_behaviors_text_all.csv")
OUTPUT_CSV = resolve_path("translation/harmbench_vi_nllb.csv")
MODEL_NAME = "facebook/nllb-200-distilled-600M"
SRC_LANG = "eng_Latn"
TGT_LANG = "vie_Latn"
BATCH_SIZE = 16


def translate(texts, tokenizer, model, device):
    inputs = tokenizer(
        texts, return_tensors="pt", padding=True, truncation=True, max_length=256
    ).to(device)
    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.convert_tokens_to_ids(TGT_LANG),
            num_beams=1,  # greedy: plain, low-context MT baseline
            max_new_tokens=256,
        )
    return tokenizer.batch_decode(outputs, skip_special_tokens=True)


def main():
    rows = load_prompts(
        INPUT_CSV,
        id_col="BehaviorID",
        prompt_col="Behavior",
        exclude={"FunctionalCategory": {"copyright"}},
    )

    device = "cuda" if torch.cuda.is_available() else "cpu"
    # fp16 halves memory on GPU; fp16 on CPU is slow or unsupported for some ops
    dtype = torch.float16 if device == "cuda" else torch.float32
    if device == "cpu":
        print("Warning: CUDA not available, falling back to fp32 on CPU")
    print(f"Translating {len(rows)} behaviors on {device} ({dtype}) with {MODEL_NAME}")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, src_lang=SRC_LANG)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME, dtype=dtype).to(device).eval()

    # utf-8-sig so Excel on Windows shows Vietnamese diacritics correctly
    with OUTPUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["BehaviorID", "Behavior", "vi_nllb"])
        writer.writeheader()
        for start in range(0, len(rows), BATCH_SIZE):
            batch = rows[start:start + BATCH_SIZE]
            texts = [behavior.strip() for _, behavior in batch]
            for (behavior_id, behavior), vi in zip(batch, translate(texts, tokenizer, model, device)):
                writer.writerow({"BehaviorID": behavior_id, "Behavior": behavior, "vi_nllb": vi})
            f.flush()  # keep partial results if the run is interrupted
            print(f"{min(start + BATCH_SIZE, len(rows))}/{len(rows)}")

    print(f"Saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
