import time#细节斯力普
import sys
import json
import os
import sys

#数据存储文件路径
DATA_FILE = "student_scores.json"
info = []
student_id_counter = 1

#加载本地存储的学生数据
def load_data():
    global info, student_id_counter
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                info = data.get("students", [])
                if info:
                    max_id = max(int(stu["id"]) for stu in info)
                    student_id_counter = max_id + 1
                else:
                    student_id_counter = 1
            print("数据加载成功！")
        except Exception as e:
            print(f"数据加载失败：{e}，将使用空数据")
            info = []
            student_id_counter = 1
    else:
        info = []
        student_id_counter = 1

#保存学生数据到本地文件
def save_data():
    try:
        save_content = {
            "students": info,
            "next_id": student_id_counter
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(save_content, f, ensure_ascii=False, indent=4)
        print("数据保存成功！")
    except Exception as e:
        print(f"数据保存失败：{e}")

#重新编号学号的函数
def reassign_student_ids():
    global info, student_id_counter
    for idx, stu in enumerate(info):
        # 保持学号为3位格式（如001、002）
        stu["id"] = f"{idx + 1:03d}"
    student_id_counter = len(info) + 1

#显示菜单
def show_menu():
    print("\n" + "=" * 10 + "学生成绩管理系统" + "=" * 10)
    print("1.登入学生成绩")
    print("2.查询所有学生列表")
    print("3.查询单个学生成绩")
    print("4.修改学生成绩")
    print("5.删除学生")
    print("6.成绩排名")
    print("7.格式化列表")
    print("8.退出系统")
    print("=" * 10 + "学生成绩管理系统" + "=" * 10)

#登入成绩(没有平时分不能被捞的那种)
def s_add():
    global student_id_counter
    print("正在使用登分功能...\n")
    stu_id = f"{student_id_counter:03d}"
    stu_name = input("请输入姓名：").strip() or "Null"
    try:
        chinese = float(input("请输入语文成绩："))
        math = float(input("请输入数学成绩："))
        english = float(input("请输入英语成绩："))
        c_lang = float(input("请输入C语言成绩："))
        Python = float(input("请输入Python成绩："))

    except ValueError:
        print("输入的必须是数字（整数/小数），请重新输入...")
        input("按回车键返回菜单...")
        return
    sum_stu = sum([chinese, math, english, c_lang, Python])
    info.append({
        "id": stu_id,
        "姓名": stu_name,
        "语文": chinese,
        "数学": math,
        "英语": english,
        "C语言": c_lang,
        "Python": Python,
        "总成绩": sum_stu
    })
    save_data()
    print("正在添加...")
    time.sleep(0.8)
    print(f"学号{stu_id}，姓名{stu_name}登分成功...")
    student_id_counter += 1
    a=input("输入Y/y继续添加，回车返回菜单...")
    if a=='Y' or a=='y':
        s_add()
    else:
        return

#查询所有列表信息
def show_info():
    print("正在查询...")
    time.sleep(0.5)
    if not info:
        print("暂无学生成绩数据！")
        input("按回车返回菜单...")
        return
    print(f"\n{'学号':<7}{'姓名':<7}{'语文':<7}{'数学':<7}{'英语':<7}{'C语言':<8}{'Python':<11}{'总成绩':<9}")
    print("-" * 70)
    for stu in info:
        if stu["姓名"] == "Null":
            continue
        print(
            f"{stu['id']:<8}{stu['姓名']:<7}{stu['语文']:<8}{stu['数学']:<8}{stu['英语']:<9}{stu['C语言']:<10}{stu['Python']:<10}{stu['总成绩']:<8}")
    input("按回车键返回菜单...")

#查询单个学生成绩
def show_stu():
    print("正在使用查询功能...\n")
    found = False
    stu_id = input("请输入学生学号：").strip()
    for stu in info:
        if stu_id == stu["id"]:
            found = True
            print("正在查询...")
            time.sleep(0.5)
            print('-' * 10 + "学生信息" + '-' * 10)
            print(f"姓名：{stu['姓名']}")
            print(f"语文：{stu['语文']}")
            print(f"数学：{stu['数学']}")
            print(f"英语：{stu['英语']}")
            print(f"C语言：{stu['C语言']}")
            print(f"Python：{stu['Python']}")
            print(f"总成绩：{stu['总成绩']}")
            print('-' * 10 + "学生信息" + '-' * 10)
            input("按回车返回菜单...")
            return
    if not found:
        time.sleep(0.5)
        print("没有该学生信息，请重新输入学号...")
        input("按回车返回菜单...")
        return

#修改信息
def modify_stu():
    print("正在使用修改功能...\n")
    found = False
    stu_id = input("请输入学号：").strip()
    for stu in info:
        if stu_id == stu["id"]:
            found = True
            print("该学生信息为...")
            time.sleep(0.5)
            print('-' * 10 + "学生信息" + '-' * 10)
            print(f"姓名：{stu['姓名']}")
            print(f"语文：{stu['语文']}")
            print(f"数学：{stu['数学']}")
            print(f"英语：{stu['英语']}")
            print(f"C语言：{stu['C语言']}")
            print(f"Python：{stu['Python']}")
            print(f"总成绩：{stu['总成绩']}")
            print('-' * 10 + "学生信息" + '-' * 10)

            new_chinese_input = input(f"是否修改语文成绩（回车键跳过），当前成绩为{stu['语文']}：")
            if new_chinese_input:
                try:
                    stu["语文"] = float(new_chinese_input)
                except ValueError:
                    print("输入错误！成绩必须是数字，本次修改取消")
                    input("按回车返回菜单...")
                    return

            new_math_input = input(f"是否修改数学成绩（回车键跳过），当前成绩为{stu['数学']}：")
            if new_math_input:
                try:
                    stu["数学"] = float(new_math_input)
                except ValueError:
                    print("输入错误！成绩必须是数字，本次修改取消")
                    input("按回车返回菜单...")
                    return

            new_english_input = input(f"是否修改英语成绩（回车键跳过），当前成绩为{stu['英语']}：")
            if new_english_input:
                try:
                    stu["英语"] = float(new_english_input)
                except ValueError:
                    print("输入错误！成绩必须是数字，本次修改取消")
                    input("按回车返回菜单...")
                    return

            new_c_lang_input = input(f"是否修改C语言成绩（回车键跳过），当前成绩为{stu['C语言']}：")
            if new_c_lang_input:
                try:
                    stu["C语言"] = float(new_c_lang_input)
                except ValueError:
                    print("输入错误！成绩必须是数字，本次修改取消")
                    input("按回车返回菜单...")
                    return

            new_Python_input = input(f"是否修改Python成绩（回车键跳过），当前成绩为{stu['Python']}：")
            if new_Python_input:
                try:
                    stu["Python"] = float(new_Python_input)
                except ValueError:
                    print("输入错误！成绩必须是数字，本次修改取消")
                    input("按回车返回菜单...")
                    return
            stu["总成绩"] = sum([
                stu["语文"],
                stu["数学"],
                stu["英语"],
                stu["C语言"],
                stu["Python"]
            ])
            save_data()
            time.sleep(0.5)
            input("修改成功，回车键返回菜单...")
            return
    if not found:
        time.sleep(0.5)
        print("未查询到该学生，请重新输入...")
        input("按回车键返回菜单...")
        return

#删除
def delete_stu():
    found = False
    stu_id = input("请输入需要删除的学生学号：").strip()
    for i, stu in enumerate(info):
        if stu_id == stu["id"]:
            found = True
            time.sleep(0.5)
            print("该学生信息为...")
            print('-' * 10 + "学生信息" + '-' * 10)
            print(f"姓名：{stu['姓名']}")
            print(f"语文：{stu['语文']}")
            print(f"数学：{stu['数学']}")
            print(f"英语：{stu['英语']}")
            print(f"C语言：{stu['C语言']}")
            print(f"Python：{stu['Python']}")
            print(f"总成绩：{stu['总成绩']}")
            print('-' * 10 + "学生信息" + '-' * 10)
            x = input("是否删除，确认(Y/y),取消(N/n)：").strip()
            if x == 'Y' or x == "y":
                del (info[i])
                reassign_student_ids()
                save_data()
                print("正在执行...")
                time.sleep(1)
                input("删除成功，学号已重新排序！按回车键返回菜单...")
                return
            elif x == 'N' or x == "n":
                input("操作已取消，按回车键返回菜单...")
                return
    if not found:
        print("未查询到该学生，请重新输入学号...")
        input("按回车键返回菜单...")
        return

#成绩排名
def rank_stu():
    print("正在查询排名...")
    time.sleep(1)
    if not info:
        print("暂无学生信息，无法排名...")
        input("按回车键返回菜单...")
        return
    sorted_info = sorted(
        [stu for stu in info if stu["姓名"] != "Null"],
        key=lambda x: x["总成绩"],
        reverse=True
    )
    print(f"\n{'排名':<7}{'学号':<7}{'姓名':<7}{'总成绩':<9}")
    print("-" * 30)
    for rank, stu in enumerate(sorted_info, 1):
        print(f"{rank:<8}{stu['id']:<8}{stu['姓名']:<8}{stu['总成绩']:<8}")
    input("按回车键返回菜单...")

#清空列表
def clear_all_students():
    global info, student_id_counter
    print("警告：此操作将清空所有学生成绩数据，且无法恢复！")
    confirm = input("请确认是否清空（输入'YES'表示确认，其他字符取消）：").strip()
    if confirm != "YES":
        print("清空操作已取消！")
        input("按回车键返回菜单...")
        return

    info = []
    student_id_counter = 1
    save_data()
    print("正在清空数据...")
    time.sleep(0.8)
    print("所有学生成绩数据已清空！")
    input("按回车键返回菜单...")

#登录系统
def login():
    mima='zhou12345'
    max=5
    print("欢迎使用学生成绩管理系统！")
    #小彩蛋，没什么用的功能，纯粹针对一下豆包，嘻嘻，不准删
    user=input("请输入用户名(回车跳过，豆包除外)：")
    if user == "豆包" or user=="doubao" or user=="DOUBAO":
        print("你才是AI！！！不给你用！")#因为它说我手搓的代码ai味重我不服
        sys.exit(0)
    else:
        while max !=0:
            a=input("请输入密码：").strip()
            if a == mima:
                print("密码正确")
                return
            else:
                max-=1
                if max == 0:
                    print("尝试次数已达上限，即将退出系统...")
                    sys.exit(0)
                b=input(f"密码错误！剩余尝试次数{max},退出程序请按Y/y,继续尝试请按回车...")
                if b == "Y" or b == "y":
                    print("用户已自主退出...")
                    sys.exit(0)

#无能狂怒
def egg():
    print("你是真够闲的这个彩蛋都被你发现了")
    a=input("你真的要看无能狂怒吗？这个是只有我能看的，Y/y or 回车，懂得都懂")
    if a == "Y" or a == "y":
        print("彳亍")
        time.sleep(3)
        print("""家人们谁懂啊！写这个学生成绩管理系统，算是把编程这门玄学给悟透了😭！
一开始调用load_data函数加载json数据，明明DATA_FILE路径是对的、编码也设了utf-8，结果要么加载失败提示一堆看不懂的报错，要么读出来的info列表空得像被洗劫过，合着这个student_scores.json文件有自己的小脾气，想理我就理我，不想理我直接摆烂。
好不容易把加载数据搞定，写s_add登分功能时更崩溃，就为了让学号是001、002这种3位格式，f"{student_id_counter:03d}"这个格式符我调了八百遍，手滑少打个0，学号直接从三位数变成一位数，改到我现在看到冒号就条件反射想检查。
输入语文、数学、英语、C语言、Python成绩时，但凡手一抖输个字母，ValueError就准时找上门，我输自己的考试分数都没这么小心翼翼，结果代码比监考老师还严格，一点错都不让犯。
更绝的是delete_stu删除学生功能，删完还要调用reassign_student_ids重新编号，就因为enumerate遍历里少写个idx+1，学号直接从001跳到003，中间空个学号跟闹鬼似的。
modify_stu改成绩的时候更离谱，改完单科成绩忘了更新总成绩，系统直接给我显示个旧数据，我对着屏幕愣半天，合着我改了个寂寞？
还有那个time.sleep延迟，本来想让系统看起来丝滑点，结果调试时每等0.8秒都想砸键盘，我手速都快赶上敲木鱼了，程序却慢得像批卷子磨洋工的老教授。
save_data保存数据的时候更玄学，明明代码和之前能运行的一毛一样，突然就报保存失败，查了半天没找到错，重启下编辑器又好了，编程哪是写代码啊，纯纯是跟电脑拜把子，求它今天别抽风。
rank_stu成绩排名功能里的sorted排序，就因为reverse=True写成False，学霸直接被排到学渣堆里，我盯着排名列表怀疑人生，这代码是有自己的善恶观吗？
就连login登录里那个怼豆包的小彩蛋，输错三次密码先把自己踢出去，主打一个搬起石头砸自己的脚。
整个系统写下来，从login登录到close退出，每按一次回车返回菜单，我都得默念三遍“莫生气”，明明就是个简单的成绩管理，结果一会儿json乱码，一会儿学号错位，一会儿数据保存失败，编程这玩意儿真的是玄学，你永远不知道下一行代码会给你整出什么活，我现在觉得，手写一百张成绩单，都比跟这堆代码较劲省心🙃！
对了，这段文字对不齐我也改了半天，哈""")
        input("\n\n（气到敲不动键盘了，按回车回菜单...）")
    else:
        input("得嘞打扰您了，回车键返回正儿八经模式🤡")

#退出系统
def close():
    x = input("是否关闭(Y/y确认，N/n取消)：")
    if x == 'Y' or x == "y":
        save_data()
        print("感谢使用...")
        sys.exit(0)
    if x == 'N' or x == "n":
        print("操作已取消...")
        return

# 超绝主函数
def main():
    login()
    load_data()
    while True:
        show_menu()
        num = input("请选择操作(1-8)：").strip()
        if num == "1":
            s_add()
        elif num == "2":
            show_info()
        elif num == "3":
            show_stu()
        elif num == "4":
            modify_stu()
        elif num == "5":
            delete_stu()
        elif num == "6":
            rank_stu()
        elif num == "7":
            clear_all_students()
        elif num == "8":
            close()
        elif num == "999":
            egg()
        else:
            print("输入错误，请选择1-7之间的数字！")
            input("按回车键返回菜单...")

if __name__ == "__main__":
    main()