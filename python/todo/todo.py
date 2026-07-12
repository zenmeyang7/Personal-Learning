import json 
import os
class task:
    def __init__(self,file_path):
        self.file_path = file_path
        self.task_list = []
    def load_path(self):
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path,'r',encoding='utf-8') as f:
                    self.task_list = json.load(f)
        except json.JSONDecodeError:
            print("文件已经损坏")
        except Exception as e:
            print(f"读取失败:{e}")
    
    def save_file(self):
        try:
            with open(self.file_path,'w',encoding='utf-8') as f:
                json.dump(self.task_list,f,ensure_ascii=False,indent=2)
        except Exception as e:
            print(f"保存失败{e}")
    
    def add_task(self):
        conttext = input("输入你想完成的任务:").strip()
        new_task = {
            "id":len(self.task_list)+1,
            "content":conttext,
            "finished":False
        }
        self.task_list.append(new_task)
        self.save_file()

    def delete_task(self):
        idx = int(input("请输入你想删除的编号:"))
        for task in self.task_list:
            if idx == task["id"]:
                del self.task_list[idx]
        self.save_file()

    def finished_task(self):
        num = int(input("输入已经完成的任务编号:"))
        for task in self.task_list:
            if num == task["id"]:
                task["finished"] = True
        self.save_file()

    def show_task(self):
        print("所有任务的展示:")
        for task in self.task_list:
            print(task)
        
    def print_menu(self):
        print("待办事项管理器")
        print("1、添加任务")
        print("2、删除任务")
        print("3、查看任务")
        print("4、完成任务")
        print("0、退出程序")
    
    def run(self):
        self.load_path()
        self.print_menu()
        while True:
            choice = input("输入你想选择的业务:").strip()
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.delete_task()
            elif choice == "3":
                self.show_task()
            elif choice == "4":
                self.finished_task()
            elif choice == "0":
                print("数据已经进行了修改，已经保存")
                break

if __name__ == "__main__":
    t = task('todo.json')
    t.run()