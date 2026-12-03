# AI Use Disclosure

I used Claude (Anthropic; Claude Opus 5.5 in Claude Code) throughout this assignment.

**What Claude did**

- Wrote the notebook code for every task in this repository and the LaTeX report templates.
- Set up the repository and its folder layout.
- Ran the notebooks:
  - A3 and B1 on Google Colab, through browser automation.
  - C2 on a Kaggle T4 GPU, through browser automation.
  - A1, A2, B2 and B3 locally on CPU.
  - C1 and C3 on Kaggle T4 GPUs, through browser automation.
- Fixed bugs found while running them. For example, the A3 MLP crash and the A1 threshold rule.
- Drafted the text of the Introduction, Analysis and Conclusion of each report, built only from the notebook outputs. I rewrite these sections in my own words.
- For C2, did the manual check of 20 Model 2 summaries for hallucinations. Its notes are in `C2_News_Summarisation/tables/C2_hallucination_annotation.csv`, and a final notebook cell only counts them.

**Which parts were AI-generated or substantially AI-assisted**

- All notebook cells.
- The report templates.
- The drafts of the Introduction, Analysis and Conclusion sections.

**How the numbers were produced**

Every number in the reports comes from the executed notebooks, through each task's `tables/<ID>_numbers.tex` file. No number was typed in by hand.

I take full responsibility for this work.
