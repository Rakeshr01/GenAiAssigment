# Assignment 1: Detecting Scientific Conflicts with Prompting

This repository contains three paper-pair excerpts (`pair_XX_[ab].txt`), their reference labels (`gold_paperXX.json`), and a script that asks an OpenAI-compatible Chat Completions API to compare the same excerpts with two prompt strategies.

## Requirements

- Python 3.10+
- An API key for an OpenAI-compatible Chat Completions endpoint

## Run

```sh
export OPENAI_API_KEY='...'
python3 run_prompts.py
```

Optional settings: `OPENAI_BASE_URL` (defaults to `https://api.openai.com/v1`), `OPENAI_MODEL` (defaults to `gpt-4o-mini`). The script writes one JSON result per pair and strategy under `outputs/`. Strategy 1 is direct zero-shot extraction; Strategy 2 requests claim-by-claim evidence comparison and scope checking. Paper texts are identical between strategies.

The script does not grade the answers. Fill in `evaluation.csv` after reviewing generated answers against the gold labels: `conflict_type_correct` and `claim_correct` are yes/no; `explanation_score` is a manual 1–5 score.

## Files

- `gold_paper01.json`–`gold_paper03.json`: reference answers prepared from the cited papers.
- `pair_XX_a.txt`, `pair_XX_b.txt`: abstracts or relevant excerpts supplied to both prompts.
- `run_prompts.py`: reproducible API invocation and JSON output.
- `report.md`: concise report draft and evaluation table.

API usage can incur charges. Record the model and run date when reporting results.
