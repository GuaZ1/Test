package com.example.service;

import com.example.model.UserRecord;
import com.example.mapper.UserRecordRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class UserRecordService {
    @Autowired
    private UserRecordRepository userRecordRepository;

    // 保存用户答题记录
    public UserRecord saveUserRecord(UserRecord userRecord) {
        return userRecordRepository.save(userRecord);
    }

    // 获取用户的所有答题记录
    public List<UserRecord> getUserRecordsByUserId(String userId) {
        return userRecordRepository.findByUserIdOrderByCreatedAtDesc(userId);
    }

    // 获取用户指定学科的答题记录
    public List<UserRecord> getUserRecordsByUserIdAndSubject(String userId, String subject) {
        return userRecordRepository.findByUserIdAndSubjectOrderByCreatedAtDesc(userId, subject);
    }

    // 根据ID获取答题记录
    public UserRecord getUserRecordById(Long id) {
        return userRecordRepository.findById(id).orElse(null);
    }

    // 删除答题记录
    public void deleteUserRecord(Long id) {
        userRecordRepository.deleteById(id);
    }
}
