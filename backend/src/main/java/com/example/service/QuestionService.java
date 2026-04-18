package com.example.service;

import com.example.model.Question;
import com.example.mapper.QuestionRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class QuestionService {
    @Autowired
    private QuestionRepository questionRepository;

    // 根据学科获取题目
    public List<Question> getQuestionsBySubject(String subject) {
        return questionRepository.findBySubject(subject);
    }

    // 随机获取指定学科的题目
    public List<Question> getRandomQuestionsBySubject(String subject, int limit) {
        return questionRepository.findRandomQuestionsBySubject(subject, limit);
    }

    // 根据ID获取题目
    public Question getQuestionById(Long id) {
        return questionRepository.findById(id).orElse(null);
    }

    // 保存题目
    public Question saveQuestion(Question question) {
        return questionRepository.save(question);
    }

    // 删除题目
    public void deleteQuestion(Long id) {
        questionRepository.deleteById(id);
    }
}
