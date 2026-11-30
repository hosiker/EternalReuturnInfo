"""실험체 얼굴 이미지(face_번호.webp) 만들기.

님블뉴런 팬키트의 `01. Character/번호. 이름/02. Default/이름_Half_00.png` 를 받아 `half_번호_이름.png` 로 저장해 두고 실행한다.
허락 조건(2026-11-26): 자르기와 크기 조절만 허용 — 색상 변경·합성 금지. 이 스크립트는 위쪽 정사각형으로 자르고 256x256 으로 줄이기만 한다.

    python -I tools/make_faces.py <half 이미지 폴더> <출력 폴더>

출력한 face_번호.webp 를 app/src/characterImages/res/drawable-nodpi 에 넣고, 새 실험체면 util/Characters.kt 의 NEW_NAMES 에 이름을 더한다.
"""
import sys, os, glob, re
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
rows=[]
for p in sorted(glob.glob(os.path.join(src,'half_*.png')), key=lambda x:int(re.search(r'half_(\d+)_',x).group(1))):
    n=int(re.search(r'half_(\d+)_',p).group(1)); name=os.path.basename(p).split('_',2)[2][:-4]
    im=Image.open(p).convert('RGBA')
    w,h=im.size
    side=min(w,h)                      # 위쪽 정사각형만 자른다(자르기)
    left=(w-side)//2
    face=im.crop((left,0,left+side,side)).resize((256,256), Image.LANCZOS)   # 크기만 줄인다(크기 조절)
    face.save(os.path.join(out,f'face_{n}.webp'), 'WEBP', quality=90, method=6)
    rows.append((n,name,(w,h),os.path.getsize(os.path.join(out,f'face_{n}.webp'))))
for r in rows: print(r)
# 확인용 컨택트 시트 (6열)
cols=6; cell=170
sheet=Image.new('RGB',(cols*cell, ((len(rows)+cols-1)//cols)*cell),(30,30,34))
for i,(n,name,_,_) in enumerate(rows):
    f=Image.open(os.path.join(out,f'face_{n}.webp')).convert('RGBA').resize((160,160))
    sheet.paste(f,((i%cols)*cell+5,(i//cols)*cell+5),f)
sheet.save(os.path.join(out,'_sheet.png'))
