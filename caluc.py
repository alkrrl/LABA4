def menu():
    print('Стандартные операции алгебры логики')
    print('1) Объединение')
    print('2) Пересечение')
    print('3) Вычитание (А-В)')
    print('4) Вычитание (В-А)')
    print('5) Симметрическая разность')
    print('=======================================')
    out = input("Выберите операцию или 0 (для выхода)").strip().lower()
    return out

def operation(choice, setA, setB):
    if choice == '0':
        print("Выход")
    if choice == '1':
        res = setA.union(setB)
        return f"Объединение: {sorted(res)}"
    elif choice == '2':
        res = setA.intersection(setB)
        return f"Пересечение: {sorted(res)}"
    elif choice == '3':
        res = setA.difference(setB)
        return f"Разность (A - B): {sorted(res)}"
    elif choice == '4':
        res = setB.difference(setA)
        return f"Разность (B - A): {sorted(res)}"
    elif choice == '5':
        res = setA.symmetric_difference(setB)
        return f"Симметрическая разность: {sorted(res)}"
    else:
        print("Повторите еще раз выбор 1-5")



a = set(list(str(open('A.txt','r').read()).split()))
b = set(list(str(open('B.txt','r').read()).split()))
print(a)
print(b)
while True:
    user = menu()
    if user == '0':
        print("Выход")
        break
    if user in ['1', '2', '3', '4', '5']:
        print(operation(user, a, b))
    else:
        print('not found')
