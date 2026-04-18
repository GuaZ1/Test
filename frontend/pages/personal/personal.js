Page({
  data: {
    learningRecords: [],
    wrongQuestions: [],
    totalQuestions: 0,
    correctRate: 0,
    totalTime: '0小时'
  },

  onLoad() {
    this.loadData();
  },

  // 加载数据
  loadData() {
    // 模拟学习记录
    const mockLearningRecords = [
      {
        subject: '数学',
        time: '2026-04-08 10:00',
        score: 85
      },
      {
        subject: '语文',
        time: '2026-04-07 15:30',
        score: 90
      },
      {
        subject: '英语',
        time: '2026-04-06 09:15',
        score: 78
      }
    ];

    // 模拟错题本
    const mockWrongQuestions = [
      {
        subject: '数学',
        count: 3
      },
      {
        subject: '英语',
        count: 2
      }
    ];

    this.setData({
      learningRecords: mockLearningRecords,
      wrongQuestions: mockWrongQuestions,
      totalQuestions: 120,
      correctRate: 85,
      totalTime: '5小时'
    });
  }
})