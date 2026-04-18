Page({
  data: {
    subject: '',
    mode: '',
    questions: [],
    currentIndex: 0,
    selectedOption: -1,
    answers: []
  },

  onLoad(options) {
    this.setData({
      subject: options.subject,
      mode: options.mode
    });
    this.loadQuestions();
  },

  // 加载题目数据
  loadQuestions() {
    // 模拟题目数据
    const mockQuestions = [
      {
        content: '1 + 1 = ?',
        options: ['A. 1', 'B. 2', 'C. 3', 'D. 4'],
        answer: 'B'
      },
      {
        content: '2 + 2 = ?',
        options: ['A. 2', 'B. 3', 'C. 4', 'D. 5'],
        answer: 'C'
      },
      {
        content: '3 + 3 = ?',
        options: ['A. 5', 'B. 6', 'C. 7', 'D. 8'],
        answer: 'B'
      }
    ];

    this.setData({
      questions: mockQuestions,
      answers: new Array(mockQuestions.length).fill(-1)
    });
  },

  // 获取当前题目
  get currentQuestion() {
    return this.data.questions[this.data.currentIndex];
  },

  // 选择选项
  selectOption(e) {
    const index = e.currentTarget.dataset.index;
    this.setData({
      selectedOption: index
    });
    
    // 保存答案
    const answers = [...this.data.answers];
    answers[this.data.currentIndex] = index;
    this.setData({
      answers: answers
    });
  },

  // 上一题
  prevQuestion() {
    if (this.data.currentIndex > 0) {
      this.setData({
        currentIndex: this.data.currentIndex - 1,
        selectedOption: this.data.answers[this.data.currentIndex - 1]
      });
    }
  },

  // 下一题
  nextQuestion() {
    if (this.data.currentIndex < this.data.questions.length - 1) {
      this.setData({
        currentIndex: this.data.currentIndex + 1,
        selectedOption: this.data.answers[this.data.currentIndex + 1]
      });
    }
  },

  // 提交答案
  submitAnswers() {
    // 计算得分
    let score = 0;
    let correctCount = 0;
    const wrongQuestions = [];

    this.data.questions.forEach((question, index) => {
      const selectedIndex = this.data.answers[index];
      const selectedOption = question.options[selectedIndex];
      if (selectedOption && selectedOption.startsWith(question.answer)) {
        score += 100 / this.data.questions.length;
        correctCount++;
      } else {
        wrongQuestions.push(index);
      }
    });

    // 跳转到结果页
    wx.navigateTo({
      url: `/pages/result/result?score=${score}&correctCount=${correctCount}&totalQuestions=${this.data.questions.length}&wrongQuestions=${JSON.stringify(wrongQuestions)}`
    });
  }
})