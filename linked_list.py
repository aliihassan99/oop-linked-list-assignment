class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next

    def search(self, data):
        current = self.head

        while current:
            if current.data == data:
                print(data, "found")
                return
            current = current.next

        print(data, "not found")


my_list = LinkedList()

my_list.append(10)
my_list.append(20)
my_list.append(30)

my_list.display()

my_list.search(20)
my_list.search(50)