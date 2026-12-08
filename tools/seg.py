import numpy as np, pickle
from scipy import ndimage
from PIL import Image, ImageDraw
d=np.load("sc/d.npy"); sat=np.load("sc/sat.npy")
ink=(d>40)&(sat<70)
reg=np.zeros_like(ink); reg[470:925,165:1845]=True; ink&=reg
lab,n=ndimage.label(ink,structure=np.ones((3,3)))
comps=[]
for i,sl in enumerate(ndimage.find_objects(lab)):
    a=(lab[sl]==i+1).sum()
    if a<10: continue
    comps.append(dict(id=i+1,y0=sl[0].start,y1=sl[0].stop,x0=sl[1].start,x1=sl[1].stop,a=int(a)))
# row = by top-ish center, with line slope; rows in px at x~170: 515,640,740,850; slope ~ +0.03
def row_of(c):
    cx=(c["x0"]+c["x1"])/2; cy=(c["y0"]+min(c["y1"],c["y0"]+45))/2 - 0.03*(cx-170)
    centers=[520,640,740,845]
    return int(np.argmin([abs(cy-k) for k in centers]))
rows=[[] for _ in range(4)]
for c in comps: rows[row_of(c)].append(c)
groups=[]
for k,r in enumerate(rows):
    r.sort(key=lambda c:c["x0"]); G=[]
    for c in r:
        if G:
            g=G[-1]; ov=min(g["x1"],c["x1"])-max(g["x0"],c["x0"])
            if ov>0.4*min(c["x1"]-c["x0"],g["x1"]-g["x0"]) or (ov>-3 and min(c["a"],g["a"])<60):
                g["ids"].append(c["id"]); 
                for kk,f in (("x0",min),("y0",min),("x1",max),("y1",max)): g[kk]=f(g[kk],c[kk])
                g["a"]+=c["a"]; continue
        G.append(dict(ids=[c["id"]],x0=c["x0"],x1=c["x1"],y0=c["y0"],y1=c["y1"],a=c["a"],row=k))
    groups+=G; print(k,len(G))
pickle.dump(groups,open("sc/groups.pkl","wb")); np.save("sc/lab.npy",lab)
im=Image.fromarray(np.uint8(~ink*255)).convert("RGB"); dr=ImageDraw.Draw(im)
for j,g in enumerate(groups): dr.rectangle([g["x0"],g["y0"],g["x1"],g["y1"]],outline=(255,0,0)); dr.text((g["x0"],g["y0"]-12),str(j),fill=(0,0,255))
im.crop((160,460,1850,930)).save("sc/boxes.png")
