class Solution(object):
    def hIndex(self, citations):

        n=len(citations)
        paper_cnt=[0]*(n+1)

        for c in citations:
            paper_cnt[min(n,c)]+=1

        h_index = n
        num_paper=paper_cnt[n]
        while num_paper<h_index:
            h_index-=1
            num_paper+=paper_cnt[h_index]
        
        return h_index
        