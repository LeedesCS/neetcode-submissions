class DynamicArray:
    
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0")
        self._capacity = capacity # Initial capacity 
        self._size = 0 # Number of elements in the array
        self._array = [None] * capacity # Initialize an empty array with None values

    def get(self, i: int) -> int:
        if 0 <= i < self._size:
            return self._array[i]
        raise IndexError("Index out of bounds")

    def set(self, i: int, n: int) -> None:
        if 0 <= i < self._size:
            self._array[i] = n
        else:
            raise IndexError("Index out of bounds")

    def pushback(self, n: int) -> None:
        # If array is full, resize it to double the capacity
        if self._size == self._capacity:
            self.resize()
        # Add the new element at the end
        self._array[self._size] = n
        self._size += 1

    def popback(self) -> int:
        if self._size == 0:
            raise IndexError("Pop from empty array")
        #  Get the last element of the array and reduce it
        value = self._array[self._size - 1]
        self._array[self._size - 1] = None # Optional: Clear the reference
        self._size -= 1
        return value

    def resize(self) -> None:
        # Double the capacity
        self._capacity *= 2
        # Create new array with the doubled capacity
        new_array = [None] * self._capacity
        # Copy elements of the previous array to the new one
        for i in range(self._size):
            new_array[i] = self._array[i]
        self._array = new_array

    def getSize(self) -> int:
        return self._size
    
    def getCapacity(self) -> int:
        return self._capacity
