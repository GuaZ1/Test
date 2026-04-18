Page({
  data: {
    mode: 'practice', // 默认练习模式
    subjects: ['数学', '语文', '英语', '专业课1', '专业课2', '专业课3', '专业课4']
  },

  // 选择模式
  selectMode(e) {
    const mode = e.currentTarget.dataset.mode;
    this.setData({
      mode: mode
    });
  },

  // 选择学科并跳转到刷题页
  selectSubject(e) {
    const subject = e.currentTarget.dataset.subject;
    wx.navigateTo({
      url: `/pages/exam/exam?subject=${subject}&mode=${this.data.mode}`
    });
  }
})