# -*- coding: utf-8 -*-
"""观心三态卡 · 小程序数据生成（唯一真源→ data.js）
真源：research/yijing_weishi_20261224/guanxin/check_guanxin_20261224.py 的 CARDS（冻结映射）
本脚本只生成 data.js，不复制判据逻辑；判据复算仍以 check_guanxin_20261224.py 为准。
"""
import json, math, os, sys, hashlib

sys.path.insert(0, "/root/.openclaw/workspace/research/yijing_weishi_20261224/guanxin")
import importlib.util
spec = importlib.util.spec_from_file_location("cg", "/root/.openclaw/workspace/research/yijing_weishi_20261224/guanxin/check_guanxin_20261224.py")
cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)

HERE = os.path.dirname(os.path.abspath(__file__))

# 卡标题里用「反复内耗」（与冻结映射一致）；网页/小程序显示标题用「反复想同一件事」避缺字
TITLE_DISPLAY = {3: "反复想同一件事"}

SITUATION = {
    1: "我说的 A，对方听成 B，而且不肯再听。",
    2: "两条路都有人劝，也都有人说不行。",
    3: "同一件事想了几十遍，仍然没有结论。",
    4: "两个来源说法相反，无从判断。",
    5: "别人催我表态，我心里没底。",
    6: "已经做完了，开始想「当初不该那样」。",
    7: "我把某个看法当定论，被人当众驳了。",
    8: "只看到一面，就以为看清了全部。",
    9: "原判断还成立，但条件已经变了。",
    10: "别人都在做，怕自己不做就晚了。",
    11: "心里知道不对，但说不出来为什么。",
    12: "不知道该怎么办，只想先停一停。",
}
FIXED = "这一刻不必急着定论，先标出哪一部分还不知道。"
HINT = "先标未知，再议行动。"
VIEWS = [
    {"key": "id",   "name": "原判",     "short": "原判",   "ask": "我看到的这一面"},
    {"key": "rev",  "name": "倒过来看", "short": "倒过来", "ask": "若从对方那边看这件事，先看到的是哪一面？"},
    {"key": "comp", "name": "反过来看", "short": "反过来", "ask": "若这件事的相反面成立，那是什么情形？"},
    {"key": "cr",   "name": "倒转反看", "short": "倒转反", "ask": "若看的人不是我、看的角度也倒过来了呢？"},
]

def build():
    cards = []
    for i, (name, h) in enumerate(cg.CARDS, 1):
        cards.append({
            "no": i,
            "title": TITLE_DISPLAY.get(i, name),
            "titleRaw": name,
            "h": h,
            "orbit": cg.orbit4(h),
            "situation": SITUATION[i],
            "fixed": FIXED,
            "hint": HINT,
            "views": [{"key": v["key"], "name": v["name"],
                       "code": cg.orbit4(h)[j], "ask": v["ask"]} for j, v in enumerate(VIEWS)],
        })
    doc = {
        "generatedAt": "2026-12-24",
        "source": "check_guanxin_20261224.py (CARDS 冻结映射)",
        "states": ["可进", "待机缘", "退避"],
        "canUndecided": "暂不判",
        "stateMeaning": [
            {"k": "可进", "d": "条件已足，可以推进", "todo": "那就往前走一步"},
            {"k": "待机缘", "d": "外面的条件还没齐", "todo": "先等一等（等的是外面的变化，不是你不够努力）"},
            {"k": "退避", "d": "这条路不宜继续", "todo": "把力气收回来（不是消极避开、不是认输）"},
        ],
        "wilson12": round(cg.wilson_upper(0, 12), 6),
        "cards": cards,
        "fingerprint": hashlib.sha256(
            json.dumps({"cards": cg.CARDS, "orbit": [cg.orbit4(h) for _, h in cg.CARDS]},
                       ensure_ascii=False).encode()).hexdigest()[:16],
    }
    return doc

if __name__ == "__main__":
    doc = build()
    js = "// 自动生成，勿手改：build_mini.py → 真源 check_guanxin_20261224.py\n"
    js += "module.exports = " + json.dumps(doc, ensure_ascii=False, indent=2) + ";\n"
    open(os.path.join(HERE, "data.js"), "w", encoding="utf-8").write(js)
    print("cards", len(doc["cards"]), "fingerprint", doc["fingerprint"])
    # 自检：12 卡 × 4 码字 = 48 且互不重复
    allc = [c for card in doc["cards"] for c in card["orbit"]]
    assert len(allc) == 48 and len(set(allc)) == 48
    assert all(len(set(card["orbit"])) == 4 for card in doc["cards"])
    print("assert ok 48 distinct codes")
