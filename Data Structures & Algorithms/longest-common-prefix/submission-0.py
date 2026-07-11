class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefix = ""

        # Loop through each character of the first string
        for i in range(len(strs[0])):

            ch = strs[0][i]

            # Compare this character with all other strings
            for j in range(1, len(strs)):

                # If index is out of range or characters don't match
                if i >= len(strs[j]) or strs[j][i] != ch:
                    return prefix

            # Character matched in every string
            prefix += ch

        return prefix