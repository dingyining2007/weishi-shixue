// 小程序逻辑自测（node 直跑，不在小程序包内）：对照 check_guanxin_20261224.py 的 K1 口径
const path = require('path')
process.chdir(__dirname + '/mini')
const store = {}
global.wx = {
  getStorageSync: (k) => store[k],
  setStorageSync: (k, v) => { store[k] = v },
  navigateTo: () => {}, redirectTo: () => {}, navigateBack: () => {},
  showModal: (o) => o.success && o.success({ confirm: false })
}
let pages = {}
global.Page = (o) => { pages.cur = o }
function mk(js) {
  require(path.resolve(process.cwd(), js))
  const p = pages.cur
  const ctx = Object.assign({}, p, { data: JSON.parse(JSON.stringify(p.data)) })
  ctx.setData = function (o) { Object.assign(this.data, o) }
  return ctx
}
const ok = (name, cond) => console.log((cond ? 'PASS ' : 'FAIL ') + name)

// 1) 首页
const idx = mk('pages/index/index.js')
idx.refresh()
ok('index 12 cards', idx.data.cards.length === 12)
ok('index wilson 0.242494', idx.data.wilson === 0.242494)

// 2) step 页：选态 → 冲突 → 写理由豁免 → 暂不判不计入
const s = mk('pages/step/step.js')
s.onLoad({ no: '3' })
ok('step3 has 4 views', s.data.states.length === 4)
ok('step3 orbit = 3,48,60,15', s.data.states.map(x => x.code).join(',') === '3,48,60,15')
s.pick({ currentTarget: { dataset: { key: 'id', state: '可进' } } })
s.pick({ currentTarget: { dataset: { key: 'comp', state: '退避' } } })
ok('2 states → conflict true', s.data.conflict === true)
s.onReason({ detail: { value: '此视角外部条件不同' } })
ok('reason exempts conflict', s.data.conflict === false)
store.gx_answers = {}          // 清空重来
s.load(3)
s.pick({ currentTarget: { dataset: { key: 'id', state: '可进' } } })
s.pick({ currentTarget: { dataset: { key: 'rev', state: '暂不判' } } })
ok('暂不判 不构成冲突', s.data.conflict === false)

// 3) 与 Python 端 K1 同口径：跨卡不串（第 1 卡 1 态 + 第 2 卡另 1 态 不算冲突）
store.gx_answers = {}
s.load(1); s.setData({ no: 1 }); s.pick({ currentTarget: { dataset: { key: 'id', state: '可进' } } })
s.setData({ no: 2 }); s.load(2); s.pick({ currentTarget: { dataset: { key: 'id', state: '退避' } } })
s.load(1)
ok('跨卡不串', s.data.conflict === false)
const utils = require(path.resolve(process.cwd(), 'utils.js'))
const D = require(path.resolve(process.cwd(), 'data.js'))
ok('card1 已标 1', utils.cardProgress(store.gx_answers, D.cards[0]).marked === 1 && utils.cardProgress(store.gx_answers, D.cards[1]).marked === 1)
