#!/usr/bin/env python3
"""Generate native launcher icons from the exact pinned PulseLoop R11 ring artwork."""
from PIL import Image
from pathlib import Path
p = Path('app/src/main/res')
ring = Image.open(p/'drawable-nodpi/ring_yawell_r11.png').convert('RGBA')
# Same source art as the PWA, on a dark background; safe central inset for Android adaptive crops.
ring = ring.crop(ring.getbbox())
icon=Image.new('RGBA',(512,512),(17,20,27,255))
ring.thumbnail((408,408),Image.Resampling.LANCZOS)
icon.alpha_composite(ring,((512-ring.width)//2,(512-ring.height)//2))
for density in ['mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi']:
 for name in ['ic_launcher.png','ic_launcher_round.png','ic_launcher_foreground.png']:
  q=p/f'mipmap-{density}'/name
  size=Image.open(q).size
  if 'foreground' in name:
   img=Image.new('RGBA',size,(0,0,0,0)); side=int(size[0]*.62)
   crop=icon.resize((side,side),Image.Resampling.LANCZOS)
   img.alpha_composite(crop,((size[0]-side)//2,(size[1]-side)//2))
  else:
   img=icon.resize(size,Image.Resampling.LANCZOS)
  img.save(q,optimize=True)
