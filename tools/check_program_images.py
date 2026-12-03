#!/usr/bin/env python3
"""Verify the generated image set and uniform logo placement. Requires Pillow."""
from pathlib import Path
from hashlib import sha256
from PIL import Image, ImageChops
import program_content as C

root = Path(__file__).resolve().parent.parent / 'assets/img/program'
items = C.STAGES + C.BENEFITS
assert len(items) == 20
reference_logo = None
for kind, expected in (('hero',(1376,768)), ('og',(1200,630)), ('social',(1200,630))):
    hashes = set()
    for item in items:
        file = root/kind/item['hero']
        with Image.open(file) as im:
            assert im.format == 'JPEG' and im.size == expected, (file,im.size)
            if kind in ('og','social'):
                # The central logo tile is composed at identical coordinates.
                tile = im.convert('RGB').crop((80,48,240,104))
                if reference_logo is None: reference_logo = tile
                assert ImageChops.difference(reference_logo,tile).getbbox() is None, f'Logo placement differs: {file}'
        hashes.add(sha256(file.read_bytes()).digest())
    assert len(hashes) == 20, f'Duplicate {kind} images'
for item in items:
    assert (root/'hero'/(Path(item['hero']).stem+'-base.jpg')).exists(),item['hero']
print('PASS: 20 original bases, 60 uniquely composed images, dimensions and consistent logo placement')
