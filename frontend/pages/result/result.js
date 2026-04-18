Page({
  data: {
    score: 0,
    correctCount: 0,
    totalQuestions: 0,
    wrongQuestions: []
  },

  onLoad(options) {
    this.setData({
      score: parseFloat(options.score),
      correctCount: parseInt(options.correctCount),
      totalQuestions: parseInt(options.totalQuestions),
      wrongQuestions: JSON.parse(options.wrongQuestions)
    });
  },

  // 重新练习
  restart() {
    wx.navigateBack({
      delta: 1
    });
  },

  // 返回首页
  backToHome() {
    wx.navigateTo({
      url: '/pages/index/index'
    });
  }
})