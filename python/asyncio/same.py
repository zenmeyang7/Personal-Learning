#同步编程
import time
def task1():
    print("Task 1 started")
    time.sleep(5)
    print("Task 1 completed")
    return 10
def task2():
    print("Task 2 started")
    time.sleep(3)
    print("Task 2 completed")
    return 20
def main():
    reslut1 = task1()
    result2 = task2()
    print("Result 1:",reslut1)
    print("Result 2:",result2)
if __name__ == "__main__":
    print("main start")
    main()
    print("main end")