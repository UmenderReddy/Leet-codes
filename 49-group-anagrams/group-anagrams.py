class Solution(object):
    def groupAnagrams(self, strs):
        hash_map={}
        for s in strs:
            keys="".join(sorted(s))
            if keys in hash_map:
                hash_map[keys].append(s)
            else:
                hash_map[keys]=[s]
        return list(hash_map.values())