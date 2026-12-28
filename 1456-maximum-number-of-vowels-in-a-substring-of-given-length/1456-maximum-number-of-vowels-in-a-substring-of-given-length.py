class Solution(object):
    def maxVowels(self, s, k):
        vowels = set("aeiou")

        cnt = sum(ch in vowels for ch in s[:k])
        largest = cnt

        for r in range(k, len(s)):
            if s[r] in vowels:
                cnt += 1

            if s[r - k] in vowels:
                cnt -= 1

            largest = max(largest, cnt)

            if largest == k:
                return k

        return largest