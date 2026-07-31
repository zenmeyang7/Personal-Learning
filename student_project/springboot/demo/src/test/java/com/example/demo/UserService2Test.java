package com.example.demo;

import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

public class UserService2Test {

    private static UserService userService;

    @BeforeAll
    public static void beforInit() {
        userService = new UserService();
    }

    @DisplayName("测试性别-不存在")
    @Test
    public void testGenderExist() {
        Assertions.assertThrows(IllegalArgumentException.class, () -> {
            userService.getGender(null);
        });
    }

    @DisplayName("测试性别-空串")
    @Test
    public void testGenderEmpty() {
        Assertions.assertThrows(IllegalArgumentException.class, () -> {
            userService.getGender("");
        });
    }

    @DisplayName("测试性别-长度比较小")
    @Test
    public void testGendersmall() {
        Assertions.assertThrows(IllegalArgumentException.class, () -> {
            userService.getGender("101");
        });
    }

    @DisplayName("测试性别-长度过长")
    @Test
    public void testGenderLong() {
        Assertions.assertThrows(IllegalArgumentException.class, () -> {
            userService.getGender("10124101010101012310");
        });
    }

}
