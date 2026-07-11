import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv('student.csv')
score_list = df['score'].tolist()
name_list = df['name'].tolist()
count =0
jige = 0
print(max(score_list),min(score_list),sum(score_list)/len(score_list))
for score in score_list:
    if score >=90:
        count+=1
    if score >=60:
        jige+=1
print(f'优秀人数:{count}')
print(f'及格率:{jige/len(score_list)*100}%')
print(name_list)
request = input('请输入你想要的图的类型：')
if request == '折线图':
    plt.plot(name_list,score_list)
    plt.xlabel('Student Name')
    plt.ylabel('Score')
    plt.title('折线图')
    plt.show()
elif request == '柱状图':
    plt.bar(name_list,score_list)
    plt.xlabel("Student_name")
    plt.ylabel("Score")
    plt.title("柱状图")
    plt.show()
elif request == '散点图':
    plt.scatter(name_list,score_list)
    plt.xlabel("Student_name")
    plt.ylabel("Score")
    plt.title("散点图")
    plt.show()
elif request == '直方图':
    plt.hist(score_list,bins=4,color='#457b9d',edgecolor="white")
    plt.xlabel("score")
    plt.ylabel("num")
    plt.title("直方图")
    plt.show()