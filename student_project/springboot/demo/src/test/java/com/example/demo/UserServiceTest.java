package com.example.demo;

import org.apache.catalina.User;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

public class UserServiceTest {
    @BeforeAll // 在所有单元测试方法运行之前
    public static void beforeAll() {
        System.out.println("beforeAll");
    }

    @AfterAll // 在所有单元测试方法之后
    public static void afterAll() {
        System.err.println("afterAll");
    }

    @BeforeEach
    public void beforeEach() {
        System.err.println("beforeEach");
    }

    @AfterEach
    public void afterEach() {
        System.err.println("afterEach");
    }

    @Test
    public void testGetAge() {
        UserService userService = new UserService();
        Integer age = userService.getAge("101101010111010101");
        System.out.println(age);
    }

    @Test
    public void testGetGender() {
        UserService userService = new UserService();
        String gender = userService.getGender("101010101010101010");
        System.out.println(gender);
    }

    /*
     * 断言
     */
    @Test
    public void testGetGenderAssert() {
        UserService userService = new UserService();
        String gender = userService.getGender("101010101010101010");
        Assertions.assertEquals("男", gender);
    }

    /*
     * 参数化测试
     */
    @DisplayName("测试用户性别")
    @ParameterizedTest
    @ValueSource(strings = { "101010101010101010", "101010010101020311" })
    public void testGetGender(String idCard) {
        UserService userService = new UserService();
        String gender = userService.getGender(idCard);
        Assertions.assertEquals("男", gender);
    }
}
