package com.example.mapper;

import com.example.model.WrongQuestion;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface WrongQuestionRepository extends JpaRepository<WrongQuestion, Long> {
    List<WrongQuestion> findByUserId(String userId);
    List<WrongQuestion> findByUserIdAndSubject(String userId, String subject);
    WrongQuestion findByUserIdAndQuestionId(String userId, Long questionId);
}
