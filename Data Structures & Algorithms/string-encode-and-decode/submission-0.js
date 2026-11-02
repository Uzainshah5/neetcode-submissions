class Solution {
    encode(strs) {
        let result = "";

        for (let str of strs) {
            result += str.length + "#" + str;
        }

        return result;
    }

    decode(str) {
        let result = [];
        let i = 0;

        while (i < str.length) {
            let j = i;

            // Find #
            while (str[j] !== "#") {
                j++;
            }

            // Get length
            let length = Number(str.slice(i, j));

            // Get string
            let word = str.slice(j + 1, j + 1 + length);

            result.push(word);

            // Move to next encoded string
            i = j + 1 + length;
        }

        return result;
    }
}