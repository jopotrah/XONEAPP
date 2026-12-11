from pathlib import Path
from PIL import Image
import cairosvg,io
r=Path('app/src/main');res=r/'res';a=r/'assets/icons';(res/'drawable-nodpi').mkdir(exist_ok=True)
forms=['<rect x="8" y="11" width="32" height="30" rx="8"/><path d="M16 7v9m16-9v9M8 21h32M16 29h.1m8 0h.1m8 0h.1M16 35h.1m8 0h.1m8 0h.1"/>','<path d="M9 35V13m0 22h30M16 28v-6m9 6V16m9 12V9"/><path d="m14 15 9-6 7 3 8-7"/>','<rect x="7" y="16" width="34" height="24" rx="7"/><path d="M17 16v-5q0-3 3-3h8q3 0 3 3v5M7 25h34m-21 0v5h8v-5"/>','<rect x="7" y="11" width="34" height="27" rx="8"/><path d="M41 20H29a5 5 0 0 0 0 10h12m-12-5h.1"/>','<circle cx="24" cy="24" r="17"/><path d="M24 13v12l8 5"/>','<path d="M9 35V13l15 15 15-15v22"/><path d="m19 36 4 4 8-8"/>','<rect x="10" y="15" width="28" height="23" rx="4"/><path d="M17 9v12m14-12v12M10 23h28"/><path d="m17 30 5 5 10-10"/>','<path d="M24 7 40 15 24 24 8 15 24 7Zm-16 17 16 9 16-9M8 33l16 9 16-9"/>']
pal=[['#F68B42','#17A98D','#F26866','#397FE5','#E29B3A','#D24B9F','#28A8BC','#5053B6'],['#FFAA65','#5CE8D2','#FFAF90','#89CFFF','#FDD68C','#FFA5D7','#94E8BE','#AEAFFC'],['#FFDFCA','#CCFAEB','#FFD8DB','#D6EBFF','#FFF0CB','#FAD7F0','#E4F6C8','#E4DEFF'],['#493020','#173D3B','#512C3D','#213B67','#493620','#452743','#2B493D','#373355'],['#FFB077','#5DE3CF','#ECA8D0','#9DADF9','#C5E7B5','#F7AFD9','#77C6FF','#E3C3FF']]; pastel=['#8F4723','#176E61','#A23F58','#305EAA','#91652C','#8B3F77','#4C7837','#5952A1']
def render(s,size=432,view=100):return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {view} {view}">{s}</svg>'.encode()))).convert('RGBA')
def glyph(i,fg):
 im=render(f'<g fill="none" stroke="{fg}" stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round">{forms[i]}</g>',432,48);im=im.crop(im.getbbox());im.thumbnail((174,174),Image.Resampling.LANCZOS);layer=Image.new('RGBA',(432,432));layer.alpha_composite(im,((432-im.width)//2,(432-im.height)//2));return layer
mask=render('<path d="M50 2 C85 2 98 15 98 50 S85 98 50 98 S2 85 2 50 S15 2 50 2Z" fill="white"/>',256).getchannel('A')
for g in range(5):
 for i in range(8):
  n=g*8+i+1;top=pal[g][i];rgb=tuple(int(top[j:j+2],16) for j in (1,3,5));factor=[.88,.65,.87,.45,.82][g];bottom='#'+''.join(f'{int(x*factor):02x}' for x in rgb);fg=pastel[i] if g==2 else '#FFE4CD' if g==3 and i==0 else '#FFFFFF' if g<4 else '#30304A'
  if g==3 and i!=0:fg='#E8E6FA'
  bg=render(f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="100" height="100" fill="url(#g)"/>'+('<path d="M-15 80 Q50 25 115 42V110H-15Z" fill="white" opacity=".15"/>' if g in (1,4) else ''))
  fgim=glyph(i,fg);mono=glyph(i,'#FFFFFF')
  for suffix,im in [('bg',bg),('fg',fgim),('mono',mono)]:
   name=f'shift31_{n}_{suffix}';im.save(res/'drawable-nodpi'/f'{name}.png',optimize=True);(res/'drawable'/f'ic_app_{n}_{suffix}.xml').write_text(f'<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@drawable/{name}" android:gravity="fill"/>')
  base=f'<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@drawable/ic_app_{n}_bg"/><foreground android:drawable="@drawable/ic_app_{n}_fg"/>'
  (res/'mipmap-anydpi-v26'/f'ic_app_{n}.xml').write_text(base+'</adaptive-icon>');v33=res/'mipmap-anydpi-v33';v33.mkdir(exist_ok=True);(v33/f'ic_app_{n}.xml').write_text(base+f'<monochrome android:drawable="@drawable/ic_app_{n}_mono"/></adaptive-icon>')
  bg.alpha_composite(fgim);preview=bg.crop((72,72,360,360)).resize((256,256),Image.Resampling.LANCZOS);preview.putalpha(mask);preview.save(a/f'ic_{n}.png');preview.save(res/'mipmap-xxxhdpi'/f'ic_app_{n}.png')
(res/'drawable'/'ic_notif_calendar.xml').write_text('<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24"><path android:pathData="M6,3 L6,6 M18,3 L18,6 M4,9 L20,9 M7,5 L17,5 Q20,5 20,8 L20,18 Q20,21 17,21 L7,21 Q4,21 4,18 L4,8 Q4,5 7,5 Z M8,15 L11,18 L16,12" android:fillColor="#00000000" android:strokeColor="#FFFFFF" android:strokeWidth="2" android:strokeLineCap="round" android:strokeLineJoin="round"/></vector>')
