from Log_anlyze import log_file
from Log_anlyze import os
path = 'server.log'
log = log_file(path)
print(log.for_log())
print(log.count_log())
keyword = input("请输入你想要查询的关键字：")
log.keyword_search(keyword)
print(log.errorlog)