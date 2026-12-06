# 🎞️ Programme slides (LaTeX Beamer)

| File | Use |
|:--|:--|
| [`AlgoProfessor_30Day_Programme_Slides.pdf`](AlgoProfessor_30Day_Programme_Slides.pdf) | **Present**: 57 slides with step-by-step builds, animated live-candle charts and 8 quiz slides (278 pages, one per build step) |
| [`AlgoProfessor_30Day_Programme_Handout.pdf`](AlgoProfessor_30Day_Programme_Handout.pdf) | **Share / print**: one page per slide, everything visible, quiz answers shown |
| [`AlgoProfessor_30Day_Programme_Slides.tex`](AlgoProfessor_30Day_Programme_Slides.tex) | LaTeX source |

<p align="center"><img src="preview.png" width="640" alt="Title slide"></p>

**Present** the slides PDF full screen in Adobe Acrobat Reader or Okular to see the candlestick animations; other viewers show the finished chart.

**Build**

```bash
pdflatex AlgoProfessor_30Day_Programme_Slides.tex   # run twice
pdflatex -jobname=AlgoProfessor_30Day_Programme_Handout \
  "\PassOptionsToClass{handout}{beamer}\input{AlgoProfessor_30Day_Programme_Slides.tex}"
```

Needs `beamer`, `pgfplots`, `animate`, `mathptmx`, `courier`; images `algoprofessor-logo.png` and `photo.png` in this folder.
