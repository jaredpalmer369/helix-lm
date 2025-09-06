# Helix-LM

Minimal repo for Sinq's Helix-LM training runs (LoRA/QLoRA on 7B).

## Layout
- `ml/data/sft/v0/train.jsonl` — SFT pairs (not committed)
- `ml/data/eval/v0/dev.jsonl` — eval items (not committed)
- `ml/eval/run_eval.py` — tiny eval harness
- `ml/configs/helix-7b-sft.yaml` — LoRA config
- `ml/DATASET_CARD.md` — dataset notes

## Quickstart
1. Put your `train.jsonl` and `dev.jsonl` in the paths above.
2. Upload to GCS and launch a Vertex training job.
3. Use `run_eval.py` to print a one-table eval.
