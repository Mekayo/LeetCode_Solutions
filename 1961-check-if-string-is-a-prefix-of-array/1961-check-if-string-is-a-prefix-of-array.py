class Solution(object):
    def isPrefixString(self, s, words):
        n=len(s)
        new_word=""
        for w in words:
            new_word+=w
            if new_word==s:
                return True
            if len(new_word)>=n:
                return False

        return False
        