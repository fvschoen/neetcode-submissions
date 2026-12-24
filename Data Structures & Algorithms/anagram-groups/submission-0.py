class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagroup = dict()

        for w in strs:
            key_ = ''.join(sorted(w))
            if key_ in anagroup.keys():
                anagroup[key_].append(w)
            else:
                anagroup[key_] = [w]

        return [v for w, v in anagroup.items()]