contacts_input = [
    {"name": "Олег", "phone": "+38067111"},
    {"name": "Андрій", "phone": "+38067222"},
    {"name": "Ігор", "phone": "+38067333"},
    {"name": "Іван", "phone": "+38095444"},
    {"name": "Вероніка", "phone": "+38095555"},
    {"name": "Данило", "phone": "+38063666"},
    {"name": "Артем", "phone": "+38063777"}
]

hash_table = []
for i in range(10):
    hash_table.append([])


def get_index(name): #Хеш-функція
    sum_hash = 0
    for char in name:
        sum_hash += ord(char)
    index = sum_hash % len(hash_table)
    return index

# рехешування
def rehash(hash_table):
    
    print(f"\nУ таблиці зайнято більше 70% комірок. розмір збільшено до {len(hash_table) * 2} бакетів!")
    old_shafa = hash_table
    new_size = len(hash_table) * 2
    hash_table = []
    for i in range(new_size):
        hash_table.append([])
    for drawer in old_shafa:
        for contact in drawer:
            if contact['name'] != 'deleted':
                index = get_index(contact['name'])
                hash_table[index].append(contact)

# додавання
def add_new_contact():
    name = input("Введіть ім'я: ")
    phone = input("Введіть телефон: ")
    current_count = 0
    for drawer in hash_table:
        for contact in drawer:
            if contact['name'] != 'deleted':
                current_count += 1
                
    if current_count >= 7:
        rehash(hash_table)
        
    index = get_index(name)
    hash_table[index].append({"name": name, "phone": phone})
    print(f"Контакт {name} додано!")

for person in contacts_input:
    index = get_index(person['name'])
    hash_table[index].append(person)

# пошук
def search_name():
    name_to_find = input("Кого шукаємо? - ")
    index = get_index(name_to_find)
    list_array = hash_table[index]
    found = False
    for contact in list_array:
        if contact['name'] == name_to_find:
            print(f"такий контакт є. {contact['name']} має номер {contact['phone']}")
            found = True
    if found == False:
        print("Такого контакту в книзі немає.")

# видалення
def delete_name():
    name_to_del = input("Кого видалити? - ")
    index = get_index(name_to_del)
    list_array = hash_table[index]
    for contact in list_array:
        if contact['name'] == name_to_del:
            contact['name'], contact['phone'] = 'deleted', 'deleted'
            print(f"Контакт {name_to_del} видалено")
            return

while True:
    print("\n--- телефонна книга ---")
    print(f"Зараз у таблиці {len(hash_table)} бакетів")
    print("1. Подивитися всю таблицю")
    print("2. Додати контакт")
    print("3. Знайти контакт")
    print("4. Видалити контакт")
    print("5. Вихід")
    
    choice = input("яку операцію виконати? - ")
    if choice == "1":
        for i in range(len(hash_table)):
            print(f"Бакет {i}: {hash_table[i]}")
    elif choice == "2":
        add_new_contact()
    elif choice == "3":
        search_name()
    elif choice == "4":
        delete_name()
    elif choice == "5":
        print("Вихід!")
        break