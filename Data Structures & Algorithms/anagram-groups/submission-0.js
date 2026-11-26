class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        let anagramMap = new Map();

        for (let str of strs) {
            // sortedStr to zmienna w której przechowujemy np. "act" i dzielimy to po ''.sortujemy(). oraz łaczymy znakiem('')
            let sortedStr = str.split('').sort().join(''); // Sort the string to use as a key in map

            if (!anagramMap.has(sortedStr)) {
                anagramMap.set(sortedStr, []); // sprawdzamy czy w hasmapie jest dany string jeżeli nie to dodajemy
            }
            anagramMap.get(sortedStr).push(str); // Add the original word to the list
        }
        return Array.from(anagramMap.values()); // Return grouped anagrams
    }
}
