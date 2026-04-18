// 模拟题目数据
const mockQuestions = {
  '数学': [
    {
      id: 1,
      content: '1 + 1 = ?',
      type: '单选题',
      options: ['A. 1', 'B. 2', 'C. 3', 'D. 4'],
      answer: 'B',
      explanation: '1 + 1 = 2，这是基本的加法运算。'
    },
    {
      id: 2,
      content: '2 + 2 = ?',
      type: '单选题',
      options: ['A. 2', 'B. 3', 'C. 4', 'D. 5'],
      answer: 'C',
      explanation: '2 + 2 = 4，这是基本的加法运算。'
    },
    {
      id: 3,
      content: '3 + 3 = ?',
      type: '单选题',
      options: ['A. 5', 'B. 6', 'C. 7', 'D. 8'],
      answer: 'B',
      explanation: '3 + 3 = 6，这是基本的加法运算。'
    }
  ],
  '语文': [
    {
      id: 4,
      content: '下列哪个是正确的成语？',
      type: '单选题',
      options: ['A. 画蛇添足', 'B. 画蛇加足', 'C. 画蛇增足', 'D. 画蛇补足'],
      answer: 'A',
      explanation: '画蛇添足是正确的成语，比喻做了多余的事，反而不恰当。'
    },
    {
      id: 5,
      content: '下列哪个字的读音是"zhōng"？',
      type: '单选题',
      options: ['A. 忠', 'B. 钟', 'C. 中', 'D. 终'],
      answer: 'C',
      explanation: '中字的读音是"zhōng"，其他选项的读音分别是：忠(zhōng)、钟(zhōng)、终(zhōng)。'
    }
  ],
  '英语': [
    {
      id: 6,
      content: 'What is the capital of China?',
      type: '单选题',
      options: ['A. Shanghai', 'B. Beijing', 'C. Guangzhou', 'D. Shenzhen'],
      answer: 'B',
      explanation: '北京是中国的首都。'
    },
    {
      id: 7,
      content: 'How do you say "谢谢" in English?',
      type: '单选题',
      options: ['A. Hello', 'B. Thank you', 'C. Goodbye', 'D. Sorry'],
      answer: 'B',
      explanation: '谢谢在英语中是Thank you。'
    }
  ],
  '专业课1': [
    {
      id: 8,
      content: '计算机网络中，OSI模型分为几层？',
      type: '单选题',
      options: ['A. 5层', 'B. 6层', 'C. 7层', 'D. 8层'],
      answer: 'C',
      explanation: 'OSI模型分为7层：物理层、数据链路层、网络层、传输层、会话层、表示层、应用层。'
    }
  ],
  '专业课2': [
    {
      id: 9,
      content: '数据库中，主键的作用是什么？',
      type: '单选题',
      options: ['A. 唯一标识记录', 'B. 加速查询', 'C. 保证数据完整性', 'D. 以上都是'],
      answer: 'D',
      explanation: '主键的作用包括唯一标识记录、加速查询、保证数据完整性。'
    }
  ],
  '专业课3': [
    {
      id: 10,
      content: '算法的时间复杂度是指什么？',
      type: '单选题',
      options: ['A. 算法执行的时间', 'B. 算法执行的步骤数', 'C. 算法执行所需的存储空间', 'D. 算法的难易程度'],
      answer: 'B',
      explanation: '算法的时间复杂度是指算法执行的步骤数，用于衡量算法的效率。'
    }
  ],
  '专业课4': [
    {
      id: 11,
      content: '软件工程中，瀑布模型的步骤顺序是什么？',
      type: '单选题',
      options: ['A. 需求分析→设计→编码→测试→维护', 'B. 设计→需求分析→编码→测试→维护', 'C. 编码→设计→需求分析→测试→维护', 'D. 测试→编码→设计→需求分析→维护'],
      answer: 'A',
      explanation: '瀑布模型的步骤顺序是：需求分析→设计→编码→测试→维护。'
    }
  ]
};

export default mockQuestions;
