class Stack:
    def __init__(self):
        self.items = []  # внутренний список для хранения элементов

    def push(self, item):
        """Добавить элемент в стек"""
        self.items.append(item)

    def pop(self):
        """Удалить элемент из стека (последний добавленный)"""
        if not self.is_empty():
            return self.items.pop()
        return None  # если стек пустой

    def peek(self):
        """Посмотреть верхний элемент стека"""
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        """Проверка, пустой ли стек"""
        return len(self.items) == 0

    def size(self):
        """Количество элементов в стеке"""
        return len(self.items)


class Queue:
    def __init__(self):
        self.items = []  # внутренний список для хранения элементов

    def enqueue(self, item):
        """Добавить элемент в очередь (в конец)"""
        self.items.append(item)

    def dequeue(self):
        """Удалить элемент из очереди (первый добавленный)"""
        if not self.is_empty():
            return self.items.pop(0)
        return None  # если очередь пустая

    def peek(self):
        """Посмотреть первый элемент в очереди"""
        if not self.is_empty():
            return self.items[0]
        return None

    def is_empty(self):
        """Проверка, пустая ли очередь"""
        return len(self.items) == 0

    def size(self):
        """Количество элементов в очереди"""
        return len(self.items)

# Работа со стеком
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print("Верх стека:", stack.peek())   # 30
print("Удалили:", stack.pop())       # 30
print("Размер стека:", stack.size()) # 2

# Работа с очередью
queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("Первый в очереди:", queue.peek())   # 10
print("Удалили:", queue.dequeue())         # 10
print("Размер очереди:", queue.size())     # 2
