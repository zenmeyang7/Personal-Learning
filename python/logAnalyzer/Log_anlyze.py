import os
import re
class log_file:
    def __init__(self,file_path):
        self.file_path = file_path
        self.logs = []
        self.infor_dict = {"ERROR":0,"WARNING":0,"IFNO":0}
        self.count_sum = 0
        self.errorlog = {}
    def for_log(self):
        with open(self.file_path,'r',encoding='utf-8') as f:
            text = f.readlines()
            for line in text:
                self.logs.append(line.strip())
        return self.logs
    def count_log(self):
        for log in self.logs:
            self.count_sum+=1
            if "ERROR" in log:
                self.infor_dict["ERROR"]+=1
                error_pattern = re.compile(r"ERROR\s+.+")
                result =error_pattern.search(log)
                if result.group() in self.errorlog:
                    self.errorlog[result.group()] +=1
                else:
                    self.errorlog[result.group()] = 1
            elif "WARNING" in log:
                self.infor_dict["WARNING"]+=1
            elif "IFNO" in log:
                self.infor_dict["INFO"] +=1
        self.errorlog = dict(sorted(self.errorlog.items(),key= lambda x:x[1]))
        return self.infor_dict
    def keyword_search(self,keyword):
        for log in self.logs:
            if keyword in log:
                print(log)