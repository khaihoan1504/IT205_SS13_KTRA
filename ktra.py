employees = [
    {
        'id': 101,
        'name': 'Nguyen Van A',
        'salary': 10
    },

    {
        'id': 102,
        'name': 'Le Thi B',
        'salary': 15.5
    }
]

while True:
    print('''Quản lý nhân sự
1. Thêm nv mới
2. Ds nv
3. Tìm kiếm nv (theo mã)
4. Xóa nv khỏi hệ thống
5. Thoát chương trình''')
    while True:
        choice = input('Nhập lựa chọn (1-5): ').strip()
        if not choice:
            print('K đc để trống!')
            continue
        if not choice.isdigit():
            print('Phải là số')
            continue
        break
    print()
    match choice:
        case '1':
            while True:
                name = input('Nhập tên nv: ').strip()
                if not name:
                    print('Tên k đc để trống!')
                else:
                    break
            while True:
                salary = input('Nhập mức lương: ').strip()
                if not salary:
                    print('Không được để trống')
                    continue
                if salary.replace('.', '').isdigit():
                    salary = float(salary)
                else:
                    print('Phải là số!')
                    continue
                if salary <= 0:
                    print('Phải lớn hơn 0!')
                    continue
                break
            id = employees[len(employees)-1]['id'] + 1
            new_dict = {'id': id, 'name': name, 'salary': salary}
            employees.append(new_dict)
            print(f'Thêm nv thành công! ID: {id}')
            print()
        case '2':
            print(f'{"ID":<5} | {"Tên nv":<25} | {"Mức lương":<7}')
            for item in employees:
                print(f'{item['id']:<5} | {item['name']:<25} | {item['salary']:<7}')
            print()
        case '3':
            found = False
            while True:
                id = input('Nhập id nv cần tìm kiếm: ').strip()
                if not id:
                    print('Không đc để trống!')
                    continue
                if not id.isdigit():
                    print('Id là số nguyên!')
                    continue
                else:
                    id = int(id)
                break
            for item in employees:
                if item['id'] == id:
                    found = True
                    print(f'Thông tin nv: {item}')
            if not found:
                print('Không tìm thấy id!')
            print()
        case '4':
            found = False
            while True:
                id = input('Nhập id nv cần tìm kiếm: ').strip()
                if not id:
                    print('Không đc để trống!')
                    continue
                if not id.isdigit():
                    print('Id là số nguyên!')
                    continue
                else:
                    id = int(id)
                break
            for index, item in enumerate(employees):
                if item['id'] == id:
                    found = True
                    index_del = index
            if not found:
                print('Không tìm thấy id!')
            else:
                employees.pop(index_del)
                print('Xóa thành công!')
            print()
        case '5':
            print('Thầy cho em điểm cao ạ! Byebye thầy')
            print()
            break
        case _:
            print('Sai lựa chọn!')

                




