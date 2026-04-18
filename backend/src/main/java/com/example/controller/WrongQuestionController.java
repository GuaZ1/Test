package com.example.controller;

import com.example.model.WrongQuestion;
import com.example.service.WrongQuestionService;
import com.example.utils.ResponseUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/wrong-questions")
public class WrongQuestionController {
    @Autowired
    private WrongQuestionService wrongQuestionService;

    // 保存错题记录
    @PostMapping
    public ResponseEntity<Map<String, Object>> createWrongQuestion(
            @RequestParam String userId, 
            @RequestParam Long questionId, 
            @RequestParam String subject) {
        WrongQuestion wrongQuestion = wrongQuestionService.saveWrongQuestion(userId, questionId, subject);
        return ResponseUtil.success(wrongQuestion);
    }

    // 获取用户的所有错题
    @GetMapping("/user/{userId}")
    public ResponseEntity<Map<String, Object>> getWrongQuestionsByUserId(@PathVariable String userId) {
        List<WrongQuestion> wrongQuestions = wrongQuestionService.getWrongQuestionsByUserId(userId);
        return ResponseUtil.success(wrongQuestions);
    }

    // 获取用户指定学科的错题
    @GetMapping("/user/{userId}/subject/{subject}")
    public ResponseEntity<Map<String, Object>> getWrongQuestionsByUserIdAndSubject(
            @PathVariable String userId, 
            @PathVariable String subject) {
        List<WrongQuestion> wrongQuestions = wrongQuestionService.getWrongQuestionsByUserIdAndSubject(userId, subject);
        return ResponseUtil.success(wrongQuestions);
    }

    // 删除错题记录
    @DeleteMapping("/{id}")
    public ResponseEntity<Map<String, Object>> deleteWrongQuestion(@PathVariable Long id) {
        wrongQuestionService.deleteWrongQuestion(id);
        return ResponseUtil.success();
    }
}
