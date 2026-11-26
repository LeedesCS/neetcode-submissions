class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    // Definicja wewnątz klasy two sum biorący dwa argumenty
    // nums - array intigerów
    // target - intiger do znalezienia sumy
    twoSum(nums, target) {
        /***
         * Zakładamy że nums jest arrayem
         * Target jest integerem
         * Zwracamy indeksy I oraz J tak by były równe Target (Jak zwrócić indeks z arraya?)
         * Indeks I oraz J nie jest tym samym indeksem 
        */
        const map = new Map(); // Stores numbers and their indices

        // indeks i oraz indeks j nie są tą samą liczbą
        // Iteracja przez każdy element w "nums" używając indeksu "i"
        for (let i = 0; i < nums.length; i++) {

            // complement is the number we need to find in the array to get the sum "target"
            // complement = target - current number (nums[i])
            // if nums = [2,7,11,15] and target = 9
            // at i = 0 nums[i] = 2 so complement = 9 - 2 = 7
            // at i = 1 nums[i] = 7 so complement = 9 - 7 = 2
            let complement = target - nums[i]; // Find the number needed to reach target
            
            // check if complement is aleady in map
            // if it does we have found a valid pair (complement, nums[i]) that sums the target
            if (map.has(complement)) {
                // if complement exists in map we return
                // map.get(complement) - the stored index of the complement
                // i - the current index 
                return [map.get(complement), i]; // Return the stored index and current index
            }
            // if we havent found a pair yet we store nums[i] and its index in (map)
            // this ensures that future numbers can check against it
            map.set(nums[i], i); // Store the number and its index
            // On the first loop i = 0 we store 2 -> index 0
            // on the second loop i = 1 we check iof 7' complement (2) exists -> it does so we return [0,1]
       }   
       return []; // Should never reach here due to problem constraints
       // Just for safety of code
       // Given the problem constraints (exactly one solution) this case should never be reached.
    }
}
