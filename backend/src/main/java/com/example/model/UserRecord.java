package com.example.model;

import lombok.Data;
import lombok.Builder;
import lombok.AllArgsConstructor;
import lombok.NoArgsConstructor;

import jakarta.persistence.*;
import java.util.Date;
import java.util.List;

@Data
@Builder
@AllArgsConstructor
@NoArgsConstructor
@Entity
@Table(name = "user_records")
public class UserRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String userId;
    
    private String subject;
    
    private String mode;
    
    private Integer score;
    
    private Integer totalQuestions;
    
    private Integer correctCount;
    
    @ElementCollection
    private List<Integer> wrongQuestions;
    
    private Integer duration;
    
    private Date createdAt;
}
