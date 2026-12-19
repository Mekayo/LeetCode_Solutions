class Solution {
public:
    int hIndex(vector<int>& citations) {
        int n=citations.size();
        vector<int> P_cnt(n+1,0);
        
        for(int i=0;i<n;i++){
            P_cnt[min(n,citations[i])]++;
        }
        
        int h=n;
        int p=P_cnt[n];
        while(p<h){
            h-=1;
            p+=P_cnt[h];
        }
    return h;
    }
};