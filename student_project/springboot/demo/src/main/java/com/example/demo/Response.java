package com.example.demo;

import java.io.IOException;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import jakarta.servlet.http.HttpServletResponse;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RequestParam;

@RestController
public class Response {
    @RequestMapping("/response")
    public void request(HttpServletResponse response) throws IOException {
        // 设置响应状态码
        response.setStatus(404);
        // 设置响应头
        response.setHeader("name", "zenmeyang");
        // 设置响应体
        response.getWriter().write("<h1>hello zenmeyang</h1>");
    }

    @RequestMapping("/response2")
    public ResponseEntity<String> response2() {
        return ResponseEntity.status(404).header("name", "zenmeyang").body("<h1>hello zenmeyang</h1>");
    }

}
