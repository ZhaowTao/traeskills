---
name: "thesis-ppt"
description: "Generate defense presentation PPT for thesis. Invoke when user needs to create defense slides or wants to generate thesis presentation."
---

# Thesis Defense PPT Generator

This skill generates professional defense presentation PPT for academic thesis using python-pptx.

## When to Invoke

Invoke this skill when:
- User wants to generate defense presentation PPT
- User needs thesis defense slides
- User asks about creating presentation for thesis
- User mentions "答辩PPT" or "defense slides"

## Features

### PPT Structure (10 slides)
1. **Cover** - Thesis title and author info
2. **Table of Contents** - Outline
3. **Research Background** - Problem and significance
4. **Data Collection** - Crawler and preprocessing
5. **Model Building** - Algorithm comparison and results
6. **SHAP Analysis** - Interpretability
7. **System Implementation** - Architecture and modules
8. **Innovation Points** - Key contributions
9. **Conclusion** - Summary and future work
10. **Acknowledgment** - Thanks and Q&A

### Design Style
- Color scheme: Dark blue (#1B2A4A) + Gold (#C9A84C)
- Aspect ratio: 16:9
- Professional academic style

## Usage

### Command Line
```bash
python thesis_pandoc/scripts/generate_ppt.py
```

### Output Location
- `thesis_pandoc/figures/paper-defense.pptx`

## Dependencies
- python-pptx

## Customization

To customize the PPT content, edit the following file:
- `thesis_pandoc/scripts/generate_ppt.py`

### Update Author Info
```python
p.text = "答辩人：XXX    指导教师：XXX"
```

### Update Model Results
```python
# Current values (CatBoost)
"最优模型：CatBoost，MAE=2,383.14元，R²=0.8216"
```

### Color Scheme
```python
DARK_BLUE = rgb(27, 42, 74)   # #1B2A4A
GOLD = rgb(201, 168, 76)      # #C9A84C
LIGHT_BG = rgb(247, 248, 250) # #F7F8FA
```

## Output Quality
- Slide size: 10" × 5.625" (16:9)
- Professional academic design
- Ready for defense presentation
