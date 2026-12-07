password = input("Придумайте пароль: ")
confirm = input("Подтвердите пароль: ")

if password != confirm:
    print("Пароли не совпадают!")
else:
    login_password = input("Введите пароль для входа: ")
    if login_password == password:
        print("Access")
    else:
        print("Denied")
