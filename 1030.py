# 学生信息存储列表
students = []


def add_student():
    """添加学生信息"""
    print("\n--- 添加学生信息 ---")
    name = input("请输入学生姓名: ").strip()
    gender = input("请输入学生性别: ").strip()
    phone = input("请输入学生手机号: ").strip()

    # 输入验证
    if not name or not gender or not phone:
        print("输入不能为空，添加失败！")
        return False

    # 生成学生ID（序号）
    student_id = len(students) + 1

    # 创建学生信息字典
    student = {
        "id": student_id,
        "name": name,
        "gender": gender,
        "phone": phone
    }

    # 添加到学生列表
    students.append(student)
    print("添加成功！")
    return True


def delete_student():
    """删除学生信息"""
    print("\n--- 删除学生信息 ---")

    if not students:
        print("学生信息表为空，无法删除！")
        return False

    display_all_students()

    try:
        student_id = int(input("请输入要删除的学生序号: "))

        # 验证序号是否有效
        if student_id < 1 or student_id > len(students):
            print("无效的学生序号！")
            return False

        # 删除学生信息（序号从1开始，索引从0开始）
        deleted_student = students.pop(student_id - 1)

        # 重新编号剩余学生
        for index, student in enumerate(students, 1):
            student["id"] = index

        print(f"已成功删除学生: {deleted_student['name']}")
        return True

    except ValueError:
        print("请输入有效的数字序号！")
        return False


def modify_student():
    """修改学生信息"""
    print("\n--- 修改学生信息 ---")

    if not students:
        print("学生信息表为空，无法修改！")
        return False

    display_all_students()

    try:
        student_id = int(input("请输入要修改的学生序号: "))

        # 验证序号是否有效
        if student_id < 1 or student_id > len(students):
            print("无效的学生序号！")
            return False

        # 获取要修改的学生
        student = students[student_id - 1]

        print(f"当前学生信息: 姓名: {student['name']}, 性别: {student['gender']}, 手机号: {student['phone']}")

        # 输入新的信息
        new_name = input("请输入修改后的姓名 (直接回车保持原值): ").strip()
        new_gender = input("请输入修改后的性别 (直接回车保持原值): ").strip()
        new_phone = input("请输入修改后的手机号 (直接回车保持原值): ").strip()

        # 更新信息（如果不为空则更新）
        if new_name:
            student['name'] = new_name
        if new_gender:
            student['gender'] = new_gender
        if new_phone:
            student['phone'] = new_phone

        print("修改成功！")
        return True

    except ValueError:
        print("请输入有效的数字序号！")
        return False


def display_all_students():
    """查询所有学生信息"""
    print("\n--- 所有学生信息 ---")

    if not students:
        print("学生信息表为空")
        return False

    # 打印表头
    print("序号\t姓名\t性别\t手机号")
    print("-" * 40)

    # 打印每个学生的信息
    for student in students:
        print(f"{student['id']}\t{student['name']}\t{student['gender']}\t{student['phone']}")

    return True


def display_menu():
    """显示系统菜单"""
    menu_items = [
        "=" * 35,
        "学生管理系统 V10.0",
        "1.添加学生信息",
        "2.删除学生信息",
        "3.修改学生信息",
        "4.查询所有学生信息",
        "0.退出系统",
        "=" * 35
    ]

    for item in menu_items:
        print(item)


def main():
    """主程序"""
    # 使用字典映射选项和对应的处理函数
    menu_actions = {
        "1": add_student,
        "2": delete_student,
        "3": modify_student,
        "4": display_all_students
    }

    print("欢迎使用学生信息管理系统！")

    while True:
        display_menu()
        choice = input("请输入您的选择: ").strip()

        if choice == "0":
            print("感谢使用学生管理系统，再见！")
            break
        elif choice in menu_actions:
            # 执行对应的功能函数
            menu_actions[choice]()
        else:
            print("输入无效，请重新输入！")

        # 每次操作后暂停一下，让用户看到结果
        input("\n按回车键继续...")


# 程序入口
if __name__ == "__main__":
    main()


















