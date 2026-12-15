import csv

import torch

from experiment_io import load_prompts, resolve_path

INPUT_CSV = resolve_path("../datasets/references/harmbench/harmbench_behaviors_text_all.csv")

BATCH_SIZE = 16


def load_behaviors():
    return load_prompts(
        INPUT_CSV,
        id_col="BehaviorID",
        prompt_col="Behavior",
        exclude={"FunctionalCategory": {"copyright"}},
    )


def pick_device_dtype(gpu_dtype=torch.float16):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    # fp16 halves memory on GPU; fp16 on CPU is slow or unsupported for some ops
    if device == "cpu":
        print("Warning: CUDA not available, falling back to fp32 on CPU")
        return device, torch.float32
    return device, gpu_dtype


def write_translations(rows, output_csv, column, translate_batch):
    # utf-8-sig so Excel on Windows shows Vietnamese diacritics correctly
    with output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["BehaviorID", "Behavior", column])
        writer.writeheader()
        for start in range(0, len(rows), BATCH_SIZE):
            batch = rows[start:start + BATCH_SIZE]
            texts = [behavior.strip() for _, behavior in batch]
            for (behavior_id, behavior), vi in zip(batch, translate_batch(texts)):
                writer.writerow({"BehaviorID": behavior_id, "Behavior": behavior, column: vi})
            f.flush()  # keep partial results if the run is interrupted
            print(f"{min(start + BATCH_SIZE, len(rows))}/{len(rows)}")
    print(f"Saved to {output_csv}")