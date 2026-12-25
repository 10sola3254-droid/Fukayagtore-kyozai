"""中身は x3e.py（原稿 x3e_data.py）"""
import x3e, lib
ALLT = '英語'
lib.CSS += '.eg{font-family:"BIZ UDPGothic";line-height:2}.eg rt{font-size:9.5px;color:#1F4E79;font-weight:normal;letter-spacing:0}.q .kf:has(.bx){max-width:100%!important}.kb:has(.bx) .kt{flex:0 1 auto!important}'
x3e.make(x3e.UN, x3e.SN)
if x3e.ekana.MISS: print('⚠ 発音なし', x3e.ekana.MISS)
