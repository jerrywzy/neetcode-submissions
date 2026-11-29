class Solution:

    def encode(self, strs: List[str]) -> str:
        # we need a delimiter, and an integer to record length of the word
        res = ""
        for s in strs:
            res += str(len(s)) + "$" + s
        return res

    def decode(self, s: str) -> List[str]:
        # we need to traverse the string, stop at #, record the int, and store the word by using the int as length
        # this needs a first pointer to traverse, and a second pointer to get the word
        i = 0 # first pointer
        res = []  # back to List

        # example 5$Hello5$World
        while i < len(s):
            j = i # second pointer to act as END boundary
            while s[j] != "$":
                j += 1
            print(i,j)
            length = int(s[i:j])
            # now set i and j to the word START and END positions
            i = j + 1 # if j is at #, we add 1
            j = i + length # if j is at #, we add the length (non inclusive of end)
            word = s[i:j]
            res.append(word)
            i = j # set i to next start position
        return res