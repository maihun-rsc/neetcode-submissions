class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict = dict()
        for x in s:
            if x not in sdict.keys():
                sdict[x] = 1
            else:
                sdict[x] += 1
        tdict = dict() 
        for x in t:
            if x not in tdict.keys():
                tdict[x] = 1
            else:
                tdict[x] += 1
        if sdict == tdict:
            return True
        return False