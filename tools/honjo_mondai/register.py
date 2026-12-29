#!/usr/bin/env python3
"""本庄東高校の教材を materials.json に登録する（何回かけてもよい。本庄東の行だけ作り直す）。
  python3 tools/honjo_mondai/register.py
public/materials/ にあるファイルを見て、あるものだけ登録する：
  honjo-年-回-教科-mondai.pdf        … 問題用紙（入試問題）
  honjo-年-回-教科-kaisetsu[-rN].pdf … くわしい解説
  honjo-年-回-教科-teinei[-rN].pdf   … とてもていねいな解説（＝［やさしい解説］ボタン）
  honjo-年-回-教科-kaitou.pdf        … 解説解答（原本。［原本の解答］ボタン）
  study/honjo-年-回-eigo.html        … 英語 1問ずつ学習
-rN は数字のいちばん大きいものを使う。
"""
import os, re, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PUB = os.path.join(ROOT, 'public')
SCHOOL = '本庄東高校'
KAI = {'2026': ['第1回', '第2回'], '2025': ['第1回', '第2回'], '2024': ['推薦第1回', '推薦第2回'], '2023': ['推薦第1回', '推薦第2回']}
SUB = [('eigo', '英語'), ('sugaku', '数学'), ('kokugo', '国語')]
TITLE = {
    'kaisetsu': {'eigo': '英語 くわしい解説（聞かれていること・根拠を色でつなぐ・選択肢の○×）',
                 'sugaku': '数学 くわしい解説（計算する順番・ステップごとの図）',
                 'kokugo': '国語 くわしい解説（本文の根拠マーカー・1問ずつ）'},
    'teinei': {'eigo': '英語 とてもていねいな解説（はじめての人向け・どこを読むか・1つずつ）',
               'sugaku': '数学 とてもていねいな解説（はじめての人向け・1行ずつ表と図で）',
               'kokugo': '国語 とてもていねいな解説（はじめての人向け・図で見てわかる）'},
}

def latest(stem):
    c = glob.glob(os.path.join(PUB, 'materials', stem + '.pdf')) + glob.glob(os.path.join(PUB, 'materials', stem + '-r[0-9]*.pdf'))
    def rev(p):
        m = re.search(r'-r(\d+)\.pdf$', p)
        return int(m.group(1)) if m else 1
    return 'materials/' + os.path.basename(max(c, key=rev)) if c else None

def rows():
    out = []
    for y in sorted(KAI, reverse=True):
        for s, sj in SUB:
            for k, kai in enumerate(KAI[y], 1):
                base = dict(教科='私立入試対策', フォルダ=f'{SCHOOL}/{y}年度/過去問/{sj}', 単元=f'{y}年度 {kai}')
                def add(title, url):
                    if url: out.append(dict(base, **{'細かい単元': title, 'URL': url}))
                add(f'{sj} 問題用紙（入試問題）', latest(f'honjo-{y}-{k}-{s}-mondai'))
                add(TITLE['kaisetsu'][s], latest(f'honjo-{y}-{k}-{s}-kaisetsu'))
                add(TITLE['teinei'][s], latest(f'honjo-{y}-{k}-{s}-teinei'))
                # 長文「読み方マップ」（tools/yomikata_map。名前は「読み方マップ」で始める＝［読み方］ボタン）
                add('読み方マップ（長文は設問が先・読む順番と読む所に色 大問1・2）' if s == 'eigo' else '読み方マップ（長文は設問が先・読む所に色 大問1・2）',
                    latest(f'honjo-{y}-{k}-{s}-yomikata'))
                if s == 'eigo' and os.path.exists(os.path.join(PUB, 'study', f'honjo-{y}-{k}-eigo.html')):
                    add('英語 1問ずつ学習（タブレット用・なんとなくチェック・図解・スラッシュ和訳・覚えるチェッカー）', f'study/honjo-{y}-{k}-eigo.html')
                add(f'{sj} 解説解答（原本の解答・解説）', latest(f'honjo-{y}-{k}-{s}-kaitou'))
    for s, sj, tj in (('sugaku', '数学', 'titles.json'), ('eigo', '英語', 'titles_eigo.json')):      # 類題プリント（大問別）：mk.py・mke.py が題名を書く
        rp = os.path.join(ROOT, 'tools', 'honjo_ruidai', tj)
        for key, ts in sorted(json.load(open(rp, encoding='utf-8')).items(), key=lambda z: (-int(z[0][:4]), z[0])) if os.path.exists(rp) else []:
            y, k = key[:4], int(key[5])
            for n, t in sorted(ts.items(), key=lambda z: int(z[0])):
                url = latest(f'honjo-{y}-{k}-{s}-ruidai-{n}')
                if url: out.append({'教科': '私立入試対策', 'フォルダ': f'{SCHOOL}/{y}年度/類題プリント（大問別）/{sj}', '単元': f'{y}年度 {KAI[y][k - 1]}', '細かい単元': f'大問{n} {t}', 'URL': url})
    return out

def main():
    path = os.path.join(PUB, 'materials.json')
    lines = open(path, encoding='utf-8').read().split('\n')
    keep = [l for l in lines if not re.search(rf'"フォルダ": "{SCHOOL}/20\d\d年度/', l)]   # 「数学の裏技」など、年度でないフォルダは残す
    last = max(i for i, l in enumerate(keep) if '"教科": "私立入試対策"' in l)
    if not keep[last].rstrip().endswith(','): keep[last] = keep[last].rstrip() + ','
    new = ['  ' + json.dumps(r, ensure_ascii=False) + ',' for r in rows()]
    nxt = keep[last + 1].strip()
    if nxt == ']': new[-1] = new[-1].rstrip(',')
    keep[last + 1:last + 1] = new
    open(path, 'w', encoding='utf-8').write('\n'.join(keep))
    json.load(open(path, encoding='utf-8'))
    print(len(new), '行を登録')

if __name__ == '__main__':
    main()
