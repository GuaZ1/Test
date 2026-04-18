package com.example.service;

import com.example.model.WrongQuestion;
import com.example.mapper.WrongQuestionRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.Date;
import java.util.List;

@Service
public class WrongQuestionService {
    @Autowired
    private WrongQuestionRepository wrongQuestionRepository;

    // 保存或更新错题记录
    public WrongQuestion saveWrongQuestion(String userId, Long questionId, String subject) {
        WrongQuestion existingWrongQuestion = wrongQuestionRepository.findByUserIdAndQuestionId(userId, questionId);
        
        if (existingWrongQuestion != null) {
            // 更新已存在的错题记录
            existingWrongQuestion.setWrongCount(existingWrongQuestion.getWrongCount() + 1);
            existingWrongQuestion.setLastWrongTime(new Date());
            return wrongQuestionRepository.save(existingWrongQuestion);
        } else {
            // 创建新的错题记录
            WrongQuestion newWrongQuestion = WrongQuestion.builder()
                    .userId(userId)
                    .questionId(questionId)
                    .subject(subject)
                    .wrongCount(1)
                    .lastWrongTime(new Date())
                    .createdAt(new Date())
                    .build();
            return wrongQuestionRepository.save(newWrongQuestion);
        }
    }

    // 获取用户的所有错题
    public List<WrongQuestion> getWrongQuestionsByUserId(String userId) {
        return wrongQuestionRepository.findByUserId(userId);
    }

    // 获取用户指定学科的错题
    public List<WrongQuestion> getWrongQuestionsByUserIdAndSubject(String userId, String subject) {
        return wrongQuestionRepository.findByUserIdAndSubject(userId, subject);
    }

    // 删除错题记录
    public void deleteWrongQuestion(Long id) {
        wrongQuestionRepository.deleteById(id);
    }
}
