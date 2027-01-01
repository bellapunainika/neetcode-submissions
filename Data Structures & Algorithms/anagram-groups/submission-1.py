class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grps = {}
        for i in range(len(strs)):
            n = "".join(sorted(strs[i]))
            if n in grps:
                grps[n].append(strs[i])
            else:
                grps[n] = [(strs[i])]

        return list(grps.values())











