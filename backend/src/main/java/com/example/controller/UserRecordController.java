package com.example.controller;

import com.example.model.UserRecord;
import com.example.service.UserRecordService;
import com.example.utils.ResponseUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/records")
public class UserRecordController {
    @Autowired
    private UserRecordService userRecordService;

    // 保存用户答题记录
    @PostMapping
    public ResponseEntity<Map<String, Object>> createUserRecord(@RequestBody UserRecord userRecord) {
        UserRecord savedUserRecord = userRecordService.saveUserRecord(userRecord);
        return ResponseUtil.success(savedUserRecord);
    }

    // 获取用户的所有答题记录
    @GetMapping("/user/{userId}")
    public ResponseEntity<Map<String, Object>> getUserRecordsByUserId(@PathVariable String userId) {
        List<UserRecord> userRecords = userRecordService.getUserRecordsByUserId(userId);
        return ResponseUtil.success(userRecords);
    }

    // 获取用户指定学科的答题记录
    @GetMapping("/user/{userId}/subject/{subject}")
    public ResponseEntity<Map<String, Object>> getUserRecordsByUserIdAndSubject(
            @PathVariable String userId, 
            @PathVariable String subject) {
        List<UserRecord> userRecords = userRecordService.getUserRecordsByUserIdAndSubject(userId, subject);
        return ResponseUtil.success(userRecords);
    }

    // 根据ID获取答题记录
    @GetMapping("/{id}")
    public ResponseEntity<Map<String, Object>> getUserRecordById(@PathVariable Long id) {
        UserRecord userRecord = userRecordService.getUserRecordById(id);
        if (userRecord != null) {
            return ResponseUtil.success(userRecord);
        } else {
            return ResponseUtil.notFound();
        }
    }

    // 删除答题记录
    @DeleteMapping("/{id}")
    public ResponseEntity<Map<String, Object>> deleteUserRecord(@PathVariable Long id) {
        userRecordService.deleteUserRecord(id);
        return ResponseUtil.success();
    }
}
