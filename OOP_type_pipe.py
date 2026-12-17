############################ Pipe ############################


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.length = 0
        self.head = None  # front
        self.tail = None  # back

    def __str__(self):
        result = ''
        # ...
        return result

    def enqueue(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.tail
            self.tail = new_node
        self.length += 1

    def exit(self):
        pass
    