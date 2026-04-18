package com.example.controller;

import com.example.model.Question;
import com.example.service.QuestionService;
import com.example.utils.ResponseUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/questions")
public class QuestionController {
    @Autowired
    private QuestionService questionService;

    // 获取指定学科的题目
    @GetMapping("/subject/{subject}")
    public ResponseEntity<Map<String, Object>> getQuestionsBySubject(@PathVariable String subject) {
        List<Question> questions = questionService.getQuestionsBySubject(subject);
        return ResponseUtil.success(questions);
    }

    // 随机获取指定学科的题目
    @GetMapping("/random/{subject}")
    public ResponseEntity<Map<String, Object>> getRandomQuestionsBySubject(
            @PathVariable String subject, 
            @RequestParam(defaultValue = "10") int limit) {
        List<Question> questions = questionService.getRandomQuestionsBySubject(subject, limit);
        return ResponseUtil.success(questions);
    }

    // 根据ID获取题目
    @GetMapping("/{id}")
    public ResponseEntity<Map<String, Object>> getQuestionById(@PathVariable Long id) {
        Question question = questionService.getQuestionById(id);
        if (question != null) {
            return ResponseUtil.success(question);
        } else {
            return ResponseUtil.notFound();
        }
    }

    // 创建题目
    @PostMapping
    public ResponseEntity<Map<String, Object>> createQuestion(@RequestBody Question question) {
        Question savedQuestion = questionService.saveQuestion(question);
        return ResponseUtil.success(savedQuestion);
    }

    // 更新题目
    @PutMapping("/{id}")
    public ResponseEntity<Map<String, Object>> updateQuestion(@PathVariable Long id, @RequestBody Question question) {
        Question existingQuestion = questionService.getQuestionById(id);
        if (existingQuestion != null) {
            question.setId(id);
            Question updatedQuestion = questionService.saveQuestion(question);
            return ResponseUtil.success(updatedQuestion);
        } else {
            return ResponseUtil.notFound();
        }
    }

    // 删除题目
    @DeleteMapping("/{id}")
    public ResponseEntity<Map<String, Object>> deleteQuestion(@PathVariable Long id) {
        questionService.deleteQuestion(id);
        return ResponseUtil.success();
    }
}
