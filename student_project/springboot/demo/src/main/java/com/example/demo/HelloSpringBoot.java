package com.example.demo;

import org.springframework.web.bind.annotation.RestController;

import jakarta.servlet.http.HttpServletRequest;

import org.springframework.web.bind.annotation.RequestMapping;

@RestController // 这是一个请求类
public class HelloSpringBoot {

    @RequestMapping("/request")
    public String requestString(HttpServletRequest request) {
        // 获取请求方式
        String method = request.getMethod();
        System.out.println(method);
        // 获取请求路径
        String url = request.getRequestURL().toString();
        System.out.println(url);
        // 获取请求路径
        String request_url = request.getRequestURI();
        System.out.println(request_url);
        // 获取请求协议
        String http = request.getProtocol();
        System.out.println(http);
        // 获取请求参数
        String name = request.getParameter("name");
        String age = request.getParameter("age");
        System.out.println(name);
        System.out.println(age);
        // 获取请求头
        String request_tou = request.getHeader("Accept");
        System.out.println(request_tou);
        return "OK";
    }

}
