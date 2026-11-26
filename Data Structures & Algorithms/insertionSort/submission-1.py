from typing import List


# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"({self.key}, {self.value})"

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # Return empty list if pairs is empty
        if not pairs:
            return []

        intermediate_states = []

        # Record the initial state of pairs
        initial_state = []
        for p in pairs:
            initial_state.append(Pair(p.key, p.value))  # Create a copy of each Pair
        intermediate_states.append(initial_state)

        # Perform insertion sort on pairs
        for i in range(1, len(pairs)):
            current_pair = pairs[i]
            j = i - 1

            # Shift the elements to the right to make space for current_pair
            while j >= 0 and pairs[j].key > current_pair.key:
                pairs[j + 1] = pairs[j]
                j -= 1

            pairs[j + 1] = current_pair

            # Record the current state after this insertion by making a copy of the list
            current_state = []
            for p in pairs:
                current_state.append(Pair(p.key, p.value))

            intermediate_states.append(current_state)


        return intermediate_states