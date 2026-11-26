class Solution {
    /**
     * @param {string[]} strs
     * @returns {string}
     */
    encode(strs) {
        let encodedStr = "";
        for (let str of strs) {
            encodedStr += str.length + "#" + str;
        }
        return encodedStr;
    }

    /**
     * @param {string} str
     * @returns {string[]}
     */
    decode(s) {
        let result = [];
        let i = 0;

        while (i < s.length) {
            let j = i;

            // Find the position of the delimeter '#'
            while (s[j] !== "#") j++;

            let length = parseInt(s.substring(i, j)); // Extract length
            let str = s.substring(j + 1, j + 1 + length); // Extract string
            result.push(str);

            i = j + 1 + length; // Move to the next encoded segment
        }

        return result;
    }
}
