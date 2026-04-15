# CV Builder

A modern, two-column PDF CV generator built with ReportLab.

## Features

- **3 languages**: `en` (English) · `tr` (Turkish) · `demo` (anonymous / John Doe)
- **5 color themes**: `navy_cyan` · `midnight_green` · `obsidian_gold` · `deep_purple` · `carbon_red`
- **3 photo styles**: `circle` · `hexagon` (with PCB traces) · `ic_package` (QFN chip frame)
- Optional diagonal sidebar and QR code support

## Usage

```bash
pip install reportlab
python cv.py
```

All settings are configured in `config.py`:

```python
CONFIG = {
    'language'         : 'demo',      # 'en' | 'tr' | 'demo'
    'theme'            : 'navy_cyan', # 5 theme options
    'photo_style'      : 'circle',    # 'circle' | 'hexagon' | 'ic_package'
    'pcb_traces'       : False,
    'diagonal_sidebar' : False,
    'photo_rings'      : True,
}
```

Content is managed in `content.py`.  
Personal photo and QR code files are excluded from the repo (`.gitignore`).
