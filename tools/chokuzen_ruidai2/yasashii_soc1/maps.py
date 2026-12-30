import sys,json,re; sys.path.insert(0,'/home/claude/fukayagtore-kyozai/tools/smartwork/src')
import wm as W
W.WP.update({'ニュージーランド':(173,-41,'n'),'マルタ島':(14.4,35.9,'e'),'ベルリン':(13.4,52.5,'n'),'金沢':(136.6,36.6,'n'),'長野':(138.2,36.65,'n'),'名古屋':(136.9,35.18,'e'),'高松':(134.05,34.34,'n'),'岐阜':(136.7,35.4,'n')})
W.BOX['オセ']=(105,-50,185,12); W.BOX['中部']=(131,32.2,141,38.4)
O={'nz':W.wm('オーストラリア',box='オセ',pins='ニュージーランド',W=250),'asean':W.wm('ベトナム タイ マレーシア インドネシア フィリピン',box='東南アジア',W=250),'malta':W.wm('ドイツ',box='ヨーロッパ',pins='マルタ島',W=230),'cho':W.wm('',box='中部',pins='長野 名古屋 高松',W=250),
'ryu':W.wm('日本 中国 朝鮮',box='東アジア',pins='琉球',W=240)}
for k in O: O[k]=re.sub(r'<rt>.*?</rt>','',O[k])
json.dump(O,open('maps.json','w'))
print({k:(len(v),v[:120]) for k,v in O.items()})
