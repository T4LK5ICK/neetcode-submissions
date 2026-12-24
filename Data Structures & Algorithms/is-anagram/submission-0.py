class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = list(s)
        t_list = list(t)
        s_dic = {}
        t_dic = {}
        for i in s_list:
            if s_dic.get(i):
                s_dic[i]+=1
            else:
                s_dic[i]=1
        for i in t_list:
            if t_dic.get(i):
                t_dic[i]+=1
            else:
                t_dic[i]=1
        if s_dic==t_dic:
            return True
        return False
        

        