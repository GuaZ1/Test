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
@Table(name = "questions")
public class Question {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String subject;
    
    private String type;
    
    private String content;
    
    @ElementCollection
    private List<String> options;
    
    private String answer;
    
    private String explanation;
    
    private Integer difficulty;
    
    private Date createdAt;
}
