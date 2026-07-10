class Solution:
    def isAnagram( self ,s1 , s2):
        return sorted(s1) ==  sorted(s2)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        visited = [False]*len(strs)
        result = []

        for i in range(len(strs)):
            if visited[i]:
                continue
            
            group = [strs[i]]
            visited[i] = True

            for j in range(i+1, len(strs)):
                if not  visited[j] and self.isAnagram(strs[i], strs[j]):
                    group.append(strs[j])
                    visited[j] = True
            result.append(group)
            
        return result 
        