"""Inventory installed profiles or inspect local PPTX styles without retaining text."""
from pathlib import Path
import argparse, json, collections, re
root=Path(__file__).resolve().parents[1]
def inspect(path):
    from pptx import Presentation
    p=Presentation(str(path))
    colors, fonts, sizes=[collections.Counter() for _ in range(3)]
    for slide in p.slides:
        xml=slide._element.xml
        colors.update(re.findall(r'<a:srgbClr val="([0-9A-Fa-f]{6})"',xml))
        fonts.update(re.findall(r'<a:latin typeface="([^"]+)"',xml))
        sizes.update(float(v)/100 for v in re.findall(r'<a:rPr[^>]*? sz="(\d+)"',xml))
    return dict(canvas_pt=[p.slide_width.pt,p.slide_height.pt],pages=len(p.slides),
                explicit_rgb=colors.most_common(18),fonts=fonts.most_common(6),sizes_pt=sizes.most_common(12))
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--list',action='store_true')
    a.add_argument('file',type=Path,nargs='?')
    args=a.parse_args()
    if args.list:
        for d in sorted((root/'references/styles').iterdir()):
            if not d.is_dir(): continue
            meta=json.loads((d/'tokens.json').read_text(encoding='utf-8-sig'))
            print(d.name,(d/'style.md').read_text(encoding='utf-8-sig').splitlines()[:2],meta.get('canvas_pt'))
    elif args.file: print(json.dumps(inspect(args.file),ensure_ascii=False,indent=2))
    else: a.error('Specify --list or a .pptx file')

