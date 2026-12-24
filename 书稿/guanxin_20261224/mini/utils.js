// 本机记录与一致性校验（纯本机，不联网）
// 口径：K1 = 同轨（同一卡）不同码字的三态冲突且未写理由；粒度=轨内不同码字。
const KEY = 'gx_answers'

function loadAnswers() {
  try {
    const v = wx.getStorageSync(KEY)
    return v && typeof v === 'object' ? v : {}
  } catch (e) { return {} }
}
function saveAnswers(a) {
  try { wx.setStorageSync(KEY, a) } catch (e) {}
}
function getCardAnswer(all, no) {
  return all[no] || { states: {}, reason: '' }
}
function setCardState(all, no, viewKey, state) {
  const cur = getCardAnswer(all, no)
  const states = Object.assign({}, cur.states)
  if (states[viewKey] === state) delete states[viewKey]
  else states[viewKey] = state
  all[no] = { states: states, reason: cur.reason || '' }
  return all
}
function setCardReason(all, no, reason) {
  const cur = getCardAnswer(all, no)
  all[no] = { states: Object.assign({}, cur.states), reason: reason || '' }
  return all
}

// 与 check_guanxin_20261224.py::k1_check 同口径（轨内不同码字；reason 独立豁免；暂不判不计入）
function conflictOfCard(answer) {
  const st = answer && answer.states ? answer.states : {}
  const vals = []
  Object.keys(st).forEach(function (k) {
    if (st[k] && st[k] !== '暂不判') vals.push(st[k])
  })
  const uniq = Array.from(new Set(vals))
  if (uniq.length <= 1) return { conflict: false, states: uniq }
  const hasReason = !!(answer.reason || '').trim()
  return { conflict: !hasReason, states: uniq, exempted: hasReason }
}

function cardProgress(all, card) {
  const ans = getCardAnswer(all, card.no)
  const marked = card.views.filter(function (v) { return !!ans.states[v.key] }).length
  const c = conflictOfCard(ans)
  return { marked: marked, total: card.views.length, conflict: c.conflict, exempted: !!c.exempted }
}

module.exports = { loadAnswers, saveAnswers, getCardAnswer, setCardState, setCardReason, conflictOfCard, cardProgress }
