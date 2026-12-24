class Solution:

    def encode(self, strs: List[str]) -> str:

        sb = ""
        for str_ in strs:
            sb += "#"+str(len(str_))+"#"+str_
        return sb

    def decode(self, s: str) -> List[str]:

        words = []
        while len(s)> 1:
            # print (s, len(s), words)
            j = s[1:].index('#') + 1
            # print ('j:', j)
            len_ = int(s[1:j])
            # print ('len_', len_)
            word = s[j+1:j + 1 +len_]
            s = s[j + 1 + len_:]
            words.append(word)

        return words
