class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        if (s.length !== t.length)
            return false;
        
        let charMap = new Map();

        for (let char of s) {
            charMap.set(char, (charMap.get(char) || 0) + 1);
        }

        for (let char of t) {
            if (!charMap.has(char) || charMap.get(char) === 0) return false;
            charMap.set(char, charMap.get(char) - 1);
        }
        return [...charMap.values()].every(count => count === 0);
    }
}
