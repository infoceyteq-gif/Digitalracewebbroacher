#!/usr/bin/env python3
"""Compose branded page images. Benefit 06 uses project photography until replaced."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import program_content as C
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets/img/program'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(size, bold=False): return ImageFont.truetype(BOLD if bold else REG, size)
def wrap(draw, text, f, max_width):
    lines, line = [], ''
    for word in text.split():
        candidate = (line + ' ' + word).strip()
        if line and draw.textlength(candidate, font=f) > max_width:
            lines.append(line); line = word
        else: line = candidate
    if line: lines.append(line)
    return lines

def create(item, category):
    name = item['hero']; stem = Path(name).stem
    source = OUT/'hero'/f'{stem}-base.jpg'
    if not source.exists():
        if stem != 'benefit-06-marketing-content': raise FileNotFoundError(source)
        source = ROOT/'assets/img/flyer-design.jpg'
    photo = Image.open(source).convert('RGB')
    ImageOps.fit(photo, (1376,768), Image.Resampling.LANCZOS).save(OUT/'hero'/name,quality=88,optimize=True,progressive=True)
    im=Image.new('RGB',(1200,630),'#0a1a32'); d=ImageDraw.Draw(im)
    im.paste(ImageOps.fit(photo,(525,630),Image.Resampling.LANCZOS),(675,0))
    d.rectangle((0,0,676,630),fill='#0a1a32'); d.rectangle((0,0,10,630),fill='#35b9e9')
    d.rounded_rectangle((62,35,275,119),radius=8,fill='white')
    logo=Image.open(ROOT/'assets/img/ceyteq-logo.png').convert('RGBA'); logo.thumbnail((185,70),Image.Resampling.LANCZOS)
    im.paste(logo,(76,42),logo)
    d.text((62,150),'DIGITAL RACE  /  '+category.upper()+'  '+item['number'],font=font(19,True),fill='#79d7f3')
    f=font(38,True); y=207
    for line in wrap(d,item['title_en'],f,550):
        d.text((62,y),line,font=f,fill='white');y+=52
    d.text((62,575),'digitalracebrochure.ceyteq.online',font=font(18),fill='#a4bbcb')
    for mode in ('og','social'):
        (OUT/mode).mkdir(parents=True,exist_ok=True)
        im.save(OUT/mode/name,quality=88,optimize=True,progressive=True)

if __name__=='__main__':
    for s in C.STAGES: create(s,'Journey stage')
    for b in C.BENEFITS: create(b,'Program benefit')
    print('Created 20 featured images and 40 landscape 1200 × 630 sharing visuals.')
