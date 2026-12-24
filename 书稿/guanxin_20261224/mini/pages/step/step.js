const data = require('../../data.js')
const utils = require('../../utils.js')

const ALL_STATES = data.states.concat([data.canUndecided])

Page({
  data: {
    no: 1,
    card: null,
    states: [],       // [{key,name,code,ask,chosen}]
    allStates: ALL_STATES,
    reason: '',
    conflict: false,
    marked: 0,
    total: 4,
    isLast: false
  },
  onLoad(options) {
    const no = parseInt(options.no || '1', 10)
    this.setData({ no: no })
    this.load(no)
  },
  onShow() {
    if (this.data.card) this.load(this.data.no)
  },
  load(no) {
    const card = data.cards.filter(function (c) { return c.no === no })[0]
    const all = utils.loadAnswers()
    const ans = utils.getCardAnswer(all, no)
    const states = card.views.map(function (v) {
      return { key: v.key, name: v.name, code: v.code, ask: v.ask, chosen: ans.states[v.key] || '' }
    })
    const c = utils.conflictOfCard(ans)
    this.setData({
      card: card, states: states, reason: ans.reason || '',
      conflict: c.conflict, marked: states.filter(function (s) { return !!s.chosen }).length,
      total: states.length, isLast: no >= data.cards.length
    })
  },
  pick(e) {
    const key = e.currentTarget.dataset.key
    const st = e.currentTarget.dataset.state
    const all = utils.loadAnswers()
    utils.setCardState(all, this.data.no, key, st)
    utils.saveAnswers(all)
    this.load(this.data.no)
  },
  onReason(e) {
    const all = utils.loadAnswers()
    utils.setCardReason(all, this.data.no, e.detail.value)
    utils.saveAnswers(all)
    const c = utils.conflictOfCard(utils.getCardAnswer(all, this.data.no))
    this.setData({ reason: e.detail.value, conflict: c.conflict })
  },
  prev() {
    if (this.data.no <= 1) return
    wx.navigateTo({ url: '/pages/step/step?no=' + (this.data.no - 1) })
  },
  next() {
    if (this.data.no >= data.cards.length) {
      wx.navigateBack()
      return
    }
    wx.redirectTo({ url: '/pages/step/step?no=' + (this.data.no + 1) })
  },
  back() { wx.navigateBack() }
})
