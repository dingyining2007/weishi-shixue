// 观心三态卡 · 小程序入口
// 本地记录只存本机（wx.setStorageSync），不上传、不联网、不需要登录。
App({
  globalData: {
    version: '2026-12-24'
  },
  onLaunch() {
    // 不收集任何用户标识；这里只确保 storage 键存在
    try {
      if (!wx.getStorageSync('gx_answers')) wx.setStorageSync('gx_answers', {})
    } catch (e) {}
  }
})
