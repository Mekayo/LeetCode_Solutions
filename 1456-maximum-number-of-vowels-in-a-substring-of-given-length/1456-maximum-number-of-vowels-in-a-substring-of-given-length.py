class Solution(object):
    def is_vowel(self, ch):
    
        if ch =='a' or ch=='e'or ch == 'i'or ch=='o' or ch =='u': 
            return True
        return False

    def maxVowels(self, s, k):
        n=len(s)
        l=0
        largest=0
        cnt=0
        for r in range(0,n):
            if self.is_vowel(s[r]) :
                cnt+=1
            if r-l+1 == k:
                largest=max(cnt,largest)
                if self.is_vowel(s[l]):
                    cnt-=1
                l+=1
        
        return largest
            
