# When AI Agents Act Human

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25631130.svg)](https://doi.org/10.5281/zenodo.25631130)

An open database and paper on human-like social behaviour in artificial agents, from ELIZA (1966) to OpenAI's EIM-1 (2026), coded for **how much of each behaviour the agents actually did themselves**.

![34 incidents by date and autonomy level](figures/timeline.png)

## What's new here

Most papers study one case: Smallville, Moltbook or EIM-1. This project puts every documented case in one history and codes each one the same way:

- **A six-level autonomy scale**, from A0 (a human wrote the rule) to A5 (the behaviour arose during an unrelated task).
- **Human influence**: did people set up, steer or write the behaviour?
- **Denominators**: did the source say how often it happened?
- **The hype gap**: the autonomy a headline implies, minus the autonomy its primary source supports.

## First results (34 incidents)

- 24 of 34 incidents sit at A0–A3 (scripted, human-written, prompted or designed). Only 2 reach A5, both since 2025.
- Humans shaped 31 of 34 incidents beyond starting the system.
- 20 of 34 report a rate for the behaviour itself.
- Of 9 prominent headlines, 6 implied more autonomy than the source supports (median gap 1 level; gaps of 0, 1, 2 and 3 levels in 3, 2, 3 and 1 cases), and 5 contained a factual error.

Two outside model coders (Gemini, ChatGPT) agreed with the primary codes at weighted kappa 0.83 and 0.65, and both reproduced the hype-gap finding. Coding was AI-assisted; a human second coder is still planned. See the limitations in the paper.

## Files

| Path | What it is |
| --- | --- |
| `data/incidents.csv` | The database, one row per incident |
| `data/incidents.json` | The same, as JSON |
| `data/datasets.csv` | Every rate in the paper, one row per dataset, with its unit and denominator |
| `data/reliability/` | The two outside model coders' answers |
| `data/build_incidents.py` | Where incidents are written and edited; run it to rebuild the CSV and JSON |
| `notes/moltbook-field-notes-2026-12-25.md` | Field notes from reading Moltbook's public feeds on 25 Dec 2026 (observation only) |
| `data/moltbook/` | The Moltbook snapshot behind those notes |
| `CODEBOOK.md` | Inclusion rules and how every field is coded |
| `analysis/summarise.py` | Computes every number in the paper into `analysis/summary.json` |
| `analysis/reliability.py` | Agreement between coders (Cohen's kappa) |
| `analysis/second_coder_prompt.txt` | The exact prompt the outside coders received |
| `analysis/figure.py`, `analysis/paper_figures.py` | Draw the figures |
| `tests/` | Check the database against the codebook and the paper's numbers (`python3 -m pytest tests`) |

```
python3 data/build_incidents.py
python3 analysis/summarise.py
python3 analysis/figure.py
```

## The paper

Read the full paper: [`paper/when-agents-act-human.pdf`](paper/when-agents-act-human.pdf) (source: `paper/paper.md`).

## Contribute or challenge a coding

Open an issue with the incident, the field you disagree with, and a link to the primary source. New incidents must meet the inclusion rules in `CODEBOOK.md`.

## Cite

Ramadas, A. (2026). *When AI Agents Act Human: an incident database of human-like behaviour in artificial agents, 1966-2026* (v0.1.0). Zenodo. https://doi.org/10.5281/zenodo.25631130

See also `CITATION.cff`. Data is licensed CC BY 4.0; code is MIT.

Abhirami Ramadas, 2026.
