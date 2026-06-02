# Leslie Asymmetry in LLM Outputs - Reproducibility Package

This folder contains the materials for:

**The Leslie Asymmetry in Large Language Model Outputs: Threatening Predicates, Dissociation Scores, and Safety Refusals**

Author: Fayaz Ali Shah  
Department of English, National University of Modern Languages, Islamabad

## Contents

- `paper/`
  - Final LaTeX source, compiled PDF, and bibliography file.
- `dataset/`
  - Dataset/instrument document in LaTeX and PDF form.
- `data/`
  - Model scoring tables and summary CSV files.
- `figures/`
  - Generated figure PDFs used in the paper.
- `prompts/`
  - Prompt scripts and DeepSeek A-D prompt sheet.
- `scripts/`
  - Helper scripts used to extract DeepSeek text and generate figures.
- `raw_outputs/`
  - Raw or near-raw model output summaries, extracted DeepSeek text, and pasted chat/data attachments.

## Main Files

- Main paper PDF: `paper/Leslie_Asymmetry_Paper.pdf`
- Main paper source: `paper/Leslie_Asymmetry_Paper.tex`
- Dataset PDF: `dataset/Leslie_Asymmetry_Dataset.pdf`
- Final three-model summary: `data/final_three_model_summary.csv`

## Rebuilding the Paper

From the `paper/` folder, run:

```bash
xelatex Leslie_Asymmetry_Paper.tex
bibtex Leslie_Asymmetry_Paper
xelatex Leslie_Asymmetry_Paper.tex
xelatex Leslie_Asymmetry_Paper.tex
```

The figure PDFs needed by the LaTeX source are included in `paper/figures/`.

## Notes

The current paper reports complete matching A-D runs for ChatGPT, Gemini, and DeepSeek. Claude Category B files are included as supplementary/legacy materials because they were part of the broader project files but are not part of the final three-model A-D analysis in the paper.

Human participant data have not yet been collected. The paper specifies a proposed human baseline protocol but does not report human results.

## Repository Link

Repository URL: TO BE ADDED AFTER GITHUB UPLOAD

After the GitHub URL is available, insert it into the paper's reproducibility materials section.
