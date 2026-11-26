class Node:
    def __init__(self, value: int):
        self.value = value
        self.next: Optional[Node] = None # Refernece to the next node in the list

class LinkedList:
    
    def __init__(self):
        self.head: Optional[Node] = None # Start with an empty list (No head node)
        self.size = 0 # Track the size of the linked list
    
    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1 # Returns -1 for out-of-bounds access, as expected by test

        current = self.head
        for _ in range(index):
            current = current.next
        return current.value if current else -1 # Return the value at the index

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head # Point new node to the current head
        self.head = new_node # Update head to the new node
        self.size += 1 # Increment size
        return None # Explicitly returning None

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        if not self.head: # If list is empty, new node becomes the head
            self.head = new_node
        else:
            current = self.head
            while current.next: # Traverse to the last node
                current = current.next
            current.next = new_node # Set the last node's next to the new node
        self.size += 1 # Increment size
        return None # Same

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.size:
            return False # Index out of bounds

        if index == 0: # Remove the head node
            self.head = self.head.next if self.head else None
        else:
            current = self.head
            for _ in range(index -1): # Traverse to the node before the targer
                current = current.next
            if current and current.next:
                current.next = current.next.next # Bypass the target node
            self.size -= 1 # Decrement size
        return True        

    def getValues(self) -> List[int]:
        values = []
        current = self.head
        while current:
            values.append(current.value)
            current = current.next
        return values
