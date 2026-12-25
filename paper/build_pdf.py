"""Builds paper/paper.md and the PDF from a markdown export of the paper doc.
Usage: python3 paper/build_pdf.py <exported.md>"""
import re, sys, subprocess, pathlib
here = pathlib.Path(__file__).resolve().parent
s = open(sys.argv[1]).read()
m = re.search(r"## Abstract\n\n(.*?)\n## 1\.", s, re.S)
abstract = m.group(1).strip().replace("**", "")
body = s[m.end() - len("## 1."):]
body = re.sub(r"\*Chart: Off-task emergence[^\n]*\*", "![All 34 incidents by date and autonomy level. Only two reach A5, both since 2025. The time axis is compressed before 2023.](fig1_timeline.pdf){width=100%}", body)
body = re.sub(r"\*Chart: Headlines implied more autonomy[^\n]*\*", "![Hype gap: the autonomy level implied by a prominent headline (blue) against the level its primary source supports (grey), for the 9 incidents with such a headline.](fig2_hype_gap.pdf){width=100%}", body)
assert "fig1_timeline" in body and "fig2_hype" in body
yaml = '''---
title: "When AI Agents Act Human"
subtitle: "A history and evidence review of human-like social behaviour in artificial agents, 1966–2026"
author: "Abhirami Ramadas · Independent researcher, Thiruvananthapuram, India"
date: "December 2026"
abstract: |
''' + "\n".join("  " + l for l in abstract.split("\n")) + '''
documentclass: article
classoption: [11pt, a4paper]
geometry: margin=1in
linestretch: 1.12
colorlinks: true
linkcolor: "black"
urlcolor: "blue!60!black"
header-includes:
  - \\usepackage{booktabs}
  - \\usepackage{caption}
  - \\captionsetup{font=small,labelfont=bf}
  - \\usepackage{etoolbox}
  - \\AtBeginEnvironment{longtable}{\\small}
  - \\setlength{\\parskip}{4pt}
---

'''
(here / "paper.md").write_text(yaml + body)
subprocess.run(["pandoc", "paper.md", "-o", "when-agents-act-human.pdf", "--pdf-engine=xelatex", "--columns=60"], cwd=here, check=True)
print("built")
