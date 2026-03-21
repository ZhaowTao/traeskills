---
name: "thesis-figures"
description: "Generate thesis figures including system architecture diagrams and ER diagrams. Invoke when user needs to create diagrams for thesis or wants to generate paper figures."
---

# Thesis Figures Generator

This skill generates professional figures for academic thesis documents using matplotlib.

## When to Invoke

Invoke this skill when:
- User wants to generate thesis figures/diagrams
- User needs system architecture diagram
- User needs database ER diagram
- User asks about creating paper illustrations

## Features

### 1. System Architecture Diagram
- Four-layer architecture (Presentation, Interface, Business Logic, Data Persistence)
- Professional color scheme
- 150dpi output quality

### 2. Database ER Diagram
- Entity relationship visualization
- Primary key (PK) and Foreign key (FK) notation
- Relationship cardinality (1:N, etc.)

## Usage

### Command Line
```bash
python thesis_pandoc/scripts/generate_figures.py
```

### Output Location
- `thesis_pandoc/figures/system_architecture.png`
- `thesis_pandoc/figures/er_diagram.png`

## Dependencies
- matplotlib
- numpy

## Customization

To customize the diagrams, edit the following file:
- `thesis_pandoc/scripts/generate_figures.py`

### Color Scheme
```python
colors = {
    'layer': '#E8EEF5',      # Layer background
    'component': '#FFFFFF',   # Component background
    'border': '#333333',      # Border color
    'text': '#333333',        # Text color
    'arrow': '#666666'        # Arrow color
}
```

## Output Quality
- Resolution: 150dpi
- Format: PNG
- Background: White
- Suitable for academic papers
