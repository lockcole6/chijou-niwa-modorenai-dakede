"""番号付き原稿をグレースケールWebPへ変換。原稿は変更しません。"""
from pathlib import Path
import argparse, subprocess
import hashlib
import json
from PIL import Image, ImageChops, ImageStat

parser=argparse.ArgumentParser()
parser.add_argument('source',type=Path,help='01.png〜08.png のあるフォルダ')
parser.add_argument('--quality',type=int,default=90)

args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
target=root/'images'
target.mkdir(parents=True,exist_ok=True)
pages=[]
for n in range(1,9):
    source=args.source/f'{n:02d}.png'
    output=target/f'page-{n:03d}.webp'
    with Image.open(source) as raw:
        gray=raw.convert('L')
    subprocess.run(['magick', str(source), '-colorspace', 'Gray', '-strip', '-quality', str(args.quality), '-define', 'webp:method=6', str(output)], check=True)
    with Image.open(output) as decoded:
        assert decoded.size==gray.size
        decoded.load()
        error=ImageStat.Stat(ImageChops.difference(gray,decoded.convert('L'))).mean[0]
    pages.append({'page':n,'file':output.relative_to(root).as_posix(),
                  'width':gray.width,'height':gray.height,
                  'bytes':output.stat().st_size,'originalBytes':source.stat().st_size,
                  'sha256':hashlib.sha256(output.read_bytes()).hexdigest(),
                  'meanAbsoluteLumaError':round(error,3)})
thumb=target/'thumb.webp'
subprocess.run(['magick', str(args.source/'01.png'), '-colorspace', 'Gray', '-resize', '336x', '-gravity', 'North', '-crop', '336x229+0+0', '+repage', '-strip', '-quality', '84', '-define', 'webp:method=6', str(thumb)], check=True)
before=sum(p['originalBytes'] for p in pages)
after=sum(p['bytes'] for p in pages)
manifest={'title':'地上には戻れないだけで','episode':'第1話 どちらまで？',
          'encoding':{'format':'WebP','grayscale':True,'quality':args.quality,'resized':False},
          'originalBytes':before,'totalBytes':after,'savedPercent':round((1-after/before)*100,1),
          'pages':pages}
manifest_path=root/'pages.json'
manifest_path.parent.mkdir(parents=True,exist_ok=True)
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'pages':len(pages),'originalBytes':before,'totalBytes':after,'savedPercent':manifest['savedPercent'],'minPageBytes':min(p['bytes'] for p in pages),'maxPageBytes':max(p['bytes'] for p in pages)},ensure_ascii=False))
