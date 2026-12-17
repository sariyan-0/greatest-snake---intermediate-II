############################ Box ############################


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.height = 0
        self.top = None

    def __str__(self):
        result = '\n'
        current = self.top
        for i in range(self.height):
            result += f'| {current.value} |\n'
            current = current.next
        return result + '^^^^^^'

    def push(self, data):
        new_node = Node(data)
        if self.height != 0:
            new_node.next = self.top
        self.top = new_node
        self.height += 1

    def pop(self):
        if self.height == 0:
            print('ERROR: nothing left to be removed!')
        elif self.height == 1:
            self.top = None
            self.height -= 1
        else:
            temp = self.top
            self.top = self.top.next
            temp.next = None
            self.height -= 1


# --------------------------------------------------
b_1 = Stack()
b_1.push(10)
b_1.push(20)
b_1.push(30)
b_1.push(40)

# print(b_1.top.value)
# print(b_1.top.next.value)
# print(b_1.top.next.next.value)
# print(b_1.top.next.next.next.value)
# print(b_1.top.next.next.next.next)

b_1.pop()
b_1.pop()

print(b_1)
