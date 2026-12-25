import glob,re,json,subprocess,base64
from fontTools.ttLib import TTFont; from fontTools import subset
from fontTools.merge import Merger
D='../node_modules/@fontsource/lxgw-wenkai-tc/files/'; text=json.loads(subprocess.check_output(['node','-e','const {OILS,NEEDS,LIGHTS}=require("../app/data.js");let s="";for(const o of OILS){s+=o.zh+o.seal+o.la;for(const g of o.sig)s+=g.join("")}for(const n of NEEDS){s+=n.zh;for(const v of n.v)s+=v.n}s+=LIGHTS.join("");console.log(JSON.stringify(s))']))
text+='香籤抽卡配方紀錄第一二三四五六七八九十之・，。、挑張再次看今天想聞什麼你的這收好洗牌翻開換下首：0123456789'
need={ord(c) for c in text if ord(c)>126 or c.isdigit()}; parts=[];left=set(need)
for f in sorted(glob.glob(D+'*-400-normal.woff2')):
    t=TTFont(f); have=left&set(t.getBestCmap())
    if not have: continue
    o=subset.Options(); o.layout_features=[]; o.name_IDs=[1,2,4,6]; o.notdef_outline=True; o.hinting=False; s=subset.Subsetter(o); s.populate(unicodes=have); s.subset(t); t.flavor=None; p=f'/tmp/wk_{len(parts)}.ttf'; t.save(p); parts.append(p); left-=have
print('字數',len(need),'缺',''.join(map(chr,left)),'片',len(parts))
m=Merger().merge(parts); m.flavor='woff2'; m.save('../app/fonts/wenkai.woff2')
E='../node_modules/@fontsource/cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2'; t=TTFont(E); o=subset.Options(); o.layout_features=['kern','liga']; o.hinting=False; s=subset.Subsetter(o); s.populate(unicodes=list(range(32,127))+[0xd7]); s.subset(t); t.flavor='woff2'; t.save('../app/fonts/cormorant.woff2')
