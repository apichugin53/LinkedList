if __name__ == "__main__":
    ll = ExtendedLinkedList()
    
    # Заполняем список элементами
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.append(4)
    ll.append(5)
    
    # Показываем оригинальный порядок
    print("Исходный порядок:")
    ll.print_list()  # Output: 1 → 2 → 3 → 4 → 5
    
    # Выводим список от хвоста к голове
    print("\nОт хвоста к голове:")
    ll.print_ll_from_tail()  # Output: 5 ← 4 ← 3 ← 2 ← 1
    
    # Добавляем элемент по индексу
    ll.insert_at_index(2, 'A')
    print("\nСписок после добавления A на второй индекс:")
    ll.print_list()  # Output: 1 → 2 → A → 3 → 4 → 5
    
    # Получаем длину списка
    print("\nДлина списка:", ll.len_ll())  # Output: Длина списка: 6
    
    # Удаляем элемент по индексу
    ll.remove_node_index(2)
    print("\nУдалили элемент на втором индексе:")
    ll.print_list()  # Output: 1 → 2 → 3 → 4 → 5
    
    # Проверяем наличие элементов с головы и с хвоста
    print("\nПроверка на наличие элемента 3 с головы:", ll.contains_from_head(3))  # Output: True
    print("Проверка на наличие элемента 3 с хвоста:", ll.contains_from_tail(3))  # Output: True
    
    # Используем универсальную проверку
    print("\nУниверсальная проверка (с головы):", ll.contains_from('B'))  # Output: False
    print("Универсальная проверка (с хвоста):", ll.contains_from('B', from_head=False))  # Output: False
    
    # Удаляем элемент по значению
    try:
        ll.remove_node_data(4)
        print("\nУдалили элемент со значением 4:")
        ll.print_list()  # Output: 1 → 2 → 3 → 5
    except ValueError as e:
        print(e)