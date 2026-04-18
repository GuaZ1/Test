package com.example.utils;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;

import java.util.HashMap;
import java.util.Map;

public class ResponseUtil {
    // 成功响应
    public static ResponseEntity<Map<String, Object>> success(Object data) {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 200);
        response.put("message", "success");
        response.put("data", data);
        return new ResponseEntity<>(response, HttpStatus.OK);
    }

    // 成功响应（无数据）
    public static ResponseEntity<Map<String, Object>> success() {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 200);
        response.put("message", "success");
        return new ResponseEntity<>(response, HttpStatus.OK);
    }

    // 错误响应
    public static ResponseEntity<Map<String, Object>> error(int code, String message) {
        Map<String, Object> response = new HashMap<>();
        response.put("code", code);
        response.put("message", message);
        return new ResponseEntity<>(response, HttpStatus.BAD_REQUEST);
    }

    // 未授权响应
    public static ResponseEntity<Map<String, Object>> unauthorized() {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 401);
        response.put("message", "unauthorized");
        return new ResponseEntity<>(response, HttpStatus.UNAUTHORIZED);
    }

    // 禁止访问响应
    public static ResponseEntity<Map<String, Object>> forbidden() {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 403);
        response.put("message", "forbidden");
        return new ResponseEntity<>(response, HttpStatus.FORBIDDEN);
    }

    // 资源不存在响应
    public static ResponseEntity<Map<String, Object>> notFound() {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 404);
        response.put("message", "resource not found");
        return new ResponseEntity<>(response, HttpStatus.NOT_FOUND);
    }

    // 服务器内部错误响应
    public static ResponseEntity<Map<String, Object>> internalError() {
        Map<String, Object> response = new HashMap<>();
        response.put("code", 500);
        response.put("message", "internal server error");
        return new ResponseEntity<>(response, HttpStatus.INTERNAL_SERVER_ERROR);
    }
}
