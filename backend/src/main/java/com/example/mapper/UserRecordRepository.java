package com.example.mapper;

import com.example.model.UserRecord;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface UserRecordRepository extends JpaRepository<UserRecord, Long> {
    List<UserRecord> findByUserIdOrderByCreatedAtDesc(String userId);
    List<UserRecord> findByUserIdAndSubjectOrderByCreatedAtDesc(String userId, String subject);
}
