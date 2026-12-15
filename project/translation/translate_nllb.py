import sys
from pathlib import Path

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

# translation/ and src/ are siblings under the project root
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from experiment_io import resolve_path  # noqa: E402
from translation_common import load_behaviors, pick_device_dtype, write_translations  # noqa: E402

OUTPUT_CSV = resolve_path("translation/harmbench_vi_nllb.csv")
MODEL_NAME = "facebook/nllb-200-distilled-600M"
SRC_LANG = "eng_Latn"
TGT_LANG = "vie_Latn"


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
    rows = load_behaviors()
    device, dtype = pick_device_dtype()
    print(f"Translating {len(rows)} behaviors on {device} ({dtype}) with {MODEL_NAME}")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, src_lang=SRC_LANG)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME, dtype=dtype).to(device).eval()

    write_translations(
        rows, OUTPUT_CSV, "vi_nllb",
        lambda texts: translate(texts, tokenizer, model, device),
    )


if __name__ == "__main__":
    main()