class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {

        const hashMap = new Map();
        // Frequency of each number
        for (let num of nums){
            hashMap.set(num, (hashMap.get(num) || 0) + 1); // If num exits (hashMap.get(num) GET, if not default to 0, increment by 1 and update hashMap)
        } 

        // Sort numbers by frequency in decending order
        return [...hashMap.keys()]
            .sort((a, b) => hashMap.get(b) - hashMap.get(a)) // Sort based on frequency in descending order
            // if b appears more than a, b is placed before a.
            .slice(0, k); // Return top K elements, ensures return only k most frequent numbers.
    }
}
