# CV Builder

ReportLab ile üretilen modern, 2 sütunlu PDF CV oluşturucu.

## Özellikler

- **3 dil**: `en` (İngilizce) · `tr` (Türkçe) · `demo` (anonim / John Doe)
- **5 renk teması**: `navy_cyan` · `midnight_green` · `obsidian_gold` · `deep_purple` · `carbon_red`
- **3 foto stili**: `circle` · `hexagon` (PCB trace'li) · `ic_package` (QFN chip)
- Opsiyonel diagonal sidebar ve QR kod desteği

## Kullanım

```bash
pip install reportlab
python cv.py
```

Tüm ayarlar `config.py` dosyasından yapılır:

```python
CONFIG = {
    'language'         : 'demo',      # 'en' | 'tr' | 'demo'
    'theme'            : 'navy_cyan', # 5 tema seçeneği
    'photo_style'      : 'circle',    # 'circle' | 'hexagon' | 'ic_package'
    'pcb_traces'       : False,
    'diagonal_sidebar' : False,
    'photo_rings'      : True,
}
```

İçerik `content.py` dosyasından düzenlenir.  
Kişisel foto ve QR kod dosyaları repoya dahil değildir (`.gitignore`).
