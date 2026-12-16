# -*- coding: utf-8 -*-
"""查经证：三条出处在 CBETA（cbdata.dila.edu.tw/stable）是否真在。
纯标准库（urllib），需联网；离线时会打印「跳过」。
对应书稿 v5 第 9 章 §五 / 附录 B
"""
import json
import urllib.parse
import urllib.request

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'weishi-shixue/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode('utf-8', 'ignore')

QUERIES = [
    ("元珪（三不能出处）", "元珪", "T51n2076", 4),
    ("开者即是十住（文句）", "開者即是十住", "T34n1718", 4),
    ("三际托空（应为 0）", "三際托空", None, None),
]

for name, q, work, juan in QUERIES:
    url = "https://cbdata.dila.edu.tw/stable/search?q=" + urllib.parse.quote(q)
    try:
        st, body = get(url)
        d = json.loads(body)
        nf = d.get('num_found')
        hits = [(r['file'], r['juan'], r['title']) for r in d.get('results', [])[:3]]
        print(f"[{name}] q={q!r} HTTP {st} num_found={nf}")
        for f, j, t in hits:
            print(f"    {f} 卷{j}  {t}")
    except Exception as e:
        print(f"[{name}] 跳过（{e}）")
print("\n注：检索只给「命中」，卷内位置（T51.233c14–c21 / T34.51b06–b22）在书稿第9章§五有 curl 记录。")
