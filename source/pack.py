from build import *
ct='阿尔及利亚 阿根廷 亚美尼亚 澳大利亚 奥地利 阿塞拜疆 孟加拉国 白俄罗斯 比利时 玻利维亚 巴西 保加利亚 加拿大 智利 中国 哥伦比亚 捷克 丹麦 多米尼加 厄瓜多尔 埃及 埃塞俄比亚 芬兰 法国 格鲁吉亚 德国 希腊 匈牙利 印度 印度尼西亚 伊朗 爱尔兰 以色列 意大利 日本 哈萨克斯坦 马来西亚 毛里求斯 墨西哥 荷兰 尼日利亚 朝鲜 挪威 巴基斯坦 巴拿马 秘鲁 菲律宾 波兰 葡萄牙 卡塔尔 罗马尼亚 俄罗斯 沙特阿拉伯 塞内加尔 新加坡 南非 韩国 西班牙 瑞典 瑞士 中国台湾 泰国 突尼斯 土耳其 英国 美国 乌克兰 阿联酋 乌兹别克斯坦 委内瑞拉 越南'.split()
def country(n):return n.rsplit(',',1)[1].strip().replace(' [bad]','')
cn=dict(zip(sorted(set(map(country,names))),ct,strict=True));groups={}
for n in names:
 k=re.sub('[^a-z0-9_-]','',n.rsplit(',',1)[0].lower().replace(' ','_'));a=base(n);en=re.sub(' (S-Bahn|HEV|RER)$','',a);en={'New York':'New York City','Kobe New Transit':'Kobe'}.get(en,en);co=country(n);title=tr.get(en,tr[a])
 if title=='广州':title='广州 · 佛山';en='Guangzhou · Foshan'
 d=groups.setdefault((en,co),dict(t=title,e=en,c=cn[co],co=co,l={},s={},bad=False));d['bad']|='[bad]' in n
 for f in json.loads(Path('osm/'+k+'.json').read_bytes())['features']:
  p=f['properties'];g=f['geometry'];v=g['coordinates'];name=p.get('name') or ''
  if g['type']=='Point' and name:d['s'][name,round(v[0],3),round(v[1],3)]=[name,*v,int(p.get('marker-color')=='#ff2600')]
  elif g['type']=='LineString' and len(v)>1:
   ref=str(p.get('ref') or name.split(':')[0] or '•');color=p.get('stroke') or '#387997'
   if co=='China' and '号线' in name and ref.isdigit():ref+='号线'
   d['l'].setdefault((ref,color),[]).append(v)
out=[]
for d in groups.values():
 st=list(d['s'].values());lon,lat=st[0][1:3];r=math.cos(math.radians(lat))
 def xy(x,y):return round((x-lon)*11132*r),round((lat-y)*11132)
 d['s']=sorted([[n,*xy(x,y),b] for n,x,y,b in st],key=lambda a:-a[-1]);ls=[]
 for (ref,color),vs in d['l'].items():
  paths=[]
  for v in vs:
   pts=[]
   for x,y in v:
    t=xy(x,y)
    if not pts or pts[-1]!=t:pts.append(t)
   if len(pts)>1:paths.append('M'+' '.join('%d,%d'%t for t in pts))
  if paths:ls.append([ref,color,' '.join(paths)])
 d['l']=ls;assert ls;out.append(d)
print(len(out),sum(len(x['s']) for x in out));print([(d['t'],d['c'],len(d['l'])) for d in out if d['t'] in '伦敦 东京 北京 上海 纽约 香港 新加坡 巴黎'])
raw=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace(chr(60),chr(92)+'u003c');Path('../index.html').write_text(Path('page.txt').read_text(encoding='utf-8-sig').replace('DATA_HERE',raw),encoding='utf8')

