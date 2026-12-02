#!/usr/bin/env python3
"""Compose page assets from generated bases or the existing project image library.

Benefit 05–14 currently use existing website photography, not newly generated
photographs. Composites are original page-specific layouts. Requires Pillow.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import program_content as C

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets/img/program'
FALLBACK = ['advertising-campaigns.jpg','flyer-design.jpg','website-development.jpg',
            'seo.jpg','digital-payments.jpg','ai-business-tools.jpg',
            'business-consultation.jpg','business-diagnosis.jpg',
            'business-confidence.jpg','independent-digital-business.jpg']
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)

def wrap(draw, text, f, max_width):
    lines, line = [], ''
    for word in text.split():
        candidate = (line + ' ' + word).strip()
        if line and draw.textlength(candidate, font=f) > max_width:
            lines.append(line); line = word
        else:
            line = candidate
    if line: lines.append(line)
    return lines

def create(item, category, fallback=None):
    name = item['hero']
    stem = Path(name).stem
    source = OUT/'hero'/f'{stem}-base.jpg'
    if not source.exists():
        if not fallback: raise FileNotFoundError(source)
        source = ROOT/'assets/img'/fallback
    photo = Image.open(source).convert('RGB')
    hero = ImageOps.fit(photo, (1376, 768), Image.Resampling.LANCZOS)
    hero.save(OUT/'hero'/name, quality=88, optimize=True, progressive=True)
    for mode, size in [('og',(1200,630)), ('social',(1080,1350))]:
        w,h=size
        im=Image.new('RGB',size,'#0a1a32')
        d=ImageDraw.Draw(im)
        if mode == 'og':
            photo_box=(675,0,w,h)
            im.paste(ImageOps.fit(photo, (photo_box[2]-photo_box[0],h),Image.Resampling.LANCZOS),photo_box[:2])
            d.rectangle((0,0,677,h),fill='#0a1a32')
            d.rectangle((0,0,10,h),fill='#35b9e9')
            x,y,space=62,50,560
            label_size,title_size=20,38
        else:
            im.paste(ImageOps.fit(photo,(w,625),Image.Resampling.LANCZOS),(0,0))
            d.rectangle((0,625,w,h), fill='#0a1a32')
            d.rectangle((0,625,w,634), fill='#35b9e9')
            x,y,space=62,687,w-124
            label_size,title_size=24,49
        d.text((x,y),'CEYTEQ  /  DIGITAL RACE',font=font(label_size,True),fill='#79d7f3')
        y+=53
        d.text((x,y),f'{category.upper()}  {item["number"]}',font=font(label_size,True),fill='#8faac1')
        y+=49
        f=font(title_size,True)
        for line in wrap(d,item['title_en'],f,space):
            d.text((x,y),line,font=f,fill='white',stroke_width=0);y+=title_size+12
        y+=24
        if mode=='social':
            d.text((x,y),'Practical learning for digital business',font=font(24),fill='#d1e4ef')
        d.text((x,h-55),'digitalracebrochure.ceyteq.online',font=font(18),fill='#a4bbcb')
        (OUT/mode).mkdir(parents=True,exist_ok=True)
        im.save(OUT/mode/name,quality=88,optimize=True,progressive=True)

if __name__=='__main__':
    for s in C.STAGES: create(s,'Journey stage')
    for i,b in enumerate(C.BENEFITS): create(b,'Program benefit', FALLBACK[i-4] if i>=4 else None)
    print('Created 20 featured images, 20 OG images and 20 social visuals.')
