import asyncio
from concurrent.futures import ThreadPoolExecutor 
import time
async def task1():
    print("task 1 started")
    await asyncio.sleep(5)
    print("task 1 completed")
    return 10

async def task2():
    print("task 2 started")
    await asyncio.sleep(3)
    print("task 2 completed")
    return 20

async def task3():
    print("task 3 started")
    await subtask()
    print("task 3 completed")
    return 30

def thread_task(future):
    print("thread task started")
    time.sleep(5)
    print("thread task completed")
    future.set_result(100)

async def subtask():
    #创建一个future对象
    event_loop = asyncio.get_running_loop()
    future = event_loop.create_future()
    #创建一个线程
    excute = ThreadPoolExecutor()
    event_loop.run_in_executor(excute,thread_task,future)
    return await future

async def main():
    # 原始方法
    # event_loop = asyncio.get_running_loop()
    # t1=event_loop.create_task(task1())
    # t2=event_loop.create_task(task2())
    # result = await t1
    # print("Result 1:",result)
    # result = await t2
    # print("Result 2:",result)
    result = await asyncio.gather(task1(),task2(),task3())
    print(result)

if __name__ == "__main__":
    print("main start")
    start_time = time.time()
    # 创建事件循环
    # event_loop = asyncio.get_event_loop()
    # 开启循环
    # event_loop.run_until_complete(main())
    asyncio.run(main())
    print(time.time()-start_time)