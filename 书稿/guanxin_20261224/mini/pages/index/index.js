const data = require('../../data.js')
const utils = require('../../utils.js')
// 资源型小程序：无网络请求、无登录、无收集

Page({
  data: {
    cards: [],
    total: 12,
    markedCards: 0,
    conflicts: [],
    wilson: data.wilson12
  },
  onShow() {
    this.refresh()
  },
  refresh() {
    const all = utils.loadAnswers()
    const cards = data.cards.map(function (c) {
      const p = utils.cardProgress(all, c)
      return {
        no: c.no, title: c.title, situation: c.situation,
        marked: p.marked, total: p.total, conflict: p.conflict, mid: c.no,
        done: p.marked > 0
      }
    })
    const conflicts = cards.filter(function (c) { return c.conflict }).map(function (c) { return c.no })
    const markedCards = cards.filter(function (c) { return c.done }).length
    this.setData({ cards: cards, conflicts: conflicts, markedCards: markedCards })
  },
  open(e) {
    const no = e.currentTarget.dataset.no
    wx.navigateTo({ url: '/pages/step/step?no=' + no })
  },
  reset() {
    const self = this
    wx.showModal({
      title: '清空本机记录？',
      content: '只清这一部手机上存的标记，清掉就没有了。',
      confirmText: '清空', cancelText: '不清',
      success(res) {
        if (res.confirm) {
          utils.saveAnswers({})
          self.refresh()
        }
      }
    })
  },
  toDoc() {
    wx.navigateTo({ url: '/pages/doc/doc' })
  }
})
