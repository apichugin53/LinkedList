from double_linked_list import LinkedList, Node

class AdvancedLinkedList(LinkedList):
    def print_ll_from_tail(self):
        """Метод печати списка от хвоста к голове"""
        current_node = self.tail
        while current_node:
            print(current_node.data)
            current_node = current_node.prev_node

    def insert_at_index(self, index, data):
        """Метод вставки элемента по индексу"""
        if index < 0:
            raise ValueError("Отрицательные индексы недопустимы")
        elif index == 0:
            return self.insert_at_head(data)
        elif index >= self.len_ll():
            return self.insert_at_tail(data)
        
        current_node = self.head
        position = 0
        while position < index - 1:
            current_node = current_node.next_node
            position += 1
        
        new_node = Node(data)
        new_node.next_node = current_node.next_node
        new_node.prev_node = current_node
        current_node.next_node.prev_node = new_node
        current_node.next_node = new_node

    def remove_node_index(self, index):
        """Удаление узла по индексу"""
        if index < 0 or index >= self.len_ll():
            raise IndexError("Недопустимый индекс")
        elif index == 0:
            return self.remove_from_head()
        elif index == self.len_ll() - 1:
            return self.remove_from_tail()
        
        current_node = self.head
        position = 0
        while position < index:
            current_node = current_node.next_node
            position += 1
        
        previous_node = current_node.prev_node
        next_node = current_node.next_node
        previous_node.next_node = next_node
        if next_node:
            next_node.prev_node = previous_node
        del current_node

    def remove_node_data(self, target_data):
        """Удаление узла по значению"""
        current_node = self.head
        while current_node:
            if current_node.data == target_data:
                previous_node = current_node.prev_node
                next_node = current_node.next_node
                if previous_node:
                    previous_node.next_node = next_node
                else:
                    self.head = next_node
                if next_node:
                    next_node.prev_node = previous_node
                else:
                    self.tail = previous_node
                del current_node
                return
            current_node = current_node.next_node

    def len_ll(self):
        """Возвращает длину списка"""
        count = 0
        current_node = self.head
        while current_node:
            count += 1
            current_node = current_node.next_node
        return count

    def contains_from_head(self, value):
        """Проверка наличия элемента, начиная с головы"""
        current_node = self.head
        while current_node:
            if current_node.data == value:
                return True
            current_node = current_node.next_node
        return False

    def contains_from_tail(self, value):
        """Проверка наличия элемента, начиная с хвоста"""
        current_node = self.tail
        while current_node:
            if current_node.data == value:
                return True
            current_node = current_node.prev_node
        return False

    def contains_from(self, value, from_head=True):
        """Обобщенный метод проверки с выбором начального узла"""
        if from_head:
            return self.contains_from_head(value)
        else:
            return self.contains_from_tail(value)