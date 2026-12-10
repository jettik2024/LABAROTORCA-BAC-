phone_book = {
    "Анна": "+7-900-111-22-33",
    "Иван": "+7-900-444-55-66",
    "Мария": "+7-900-777-88-99"
}

while True:
    print("\nВыберите действие:")
    print("1 - показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    
    choice = input("Ваш выбор: ")
    
    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")
            
    elif choice == "2":
        name = input("Введите имя: ")
        if name in phone_book:
            print("Контакт с подобным именем уже существует.")
        else:
            phone = input("Введите номер телефона: ")
            phone_book[name] = phone
            print("Контакт добавлен.")
            
    elif choice == "3":
        name = input("Введите имя для удаления: ")
        if name in phone_book:
            del phone_book[name]
            print("Контакт удалён.")
        else:
            print("Такого контакта не существует.")
            
    elif choice == "4":
        exit()
        
    else:
        print("Неверный ввод, выберите пункт от 1 до 4.")
