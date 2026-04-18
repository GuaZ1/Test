package com.example.mapper;

import com.example.model.Question;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.List;

public interface QuestionRepository extends JpaRepository<Question, Long> {
    List<Question> findBySubject(String subject);
    
    @Query("SELECT q FROM Question q WHERE q.subject = :subject ORDER BY RAND() LIMIT :limit")
    List<Question> findRandomQuestionsBySubject(@Param("subject") String subject, @Param("limit") int limit);
}
