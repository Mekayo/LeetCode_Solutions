class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> adj(numCourses);
        
        vector<int> ans;
        vector<int> inDeg(numCourses,0);

        for(auto &e:prerequisites) {
            adj[e[1]].push_back(e[0]);
            inDeg[e[0]]++;
        }
        
        queue<int> q;
        for(int i=0;i<numCourses;i++){
            if(!inDeg[i]) q.push(i);
        }
        
        while(!q.empty()){
            int node=q.front();
            q.pop();
            ans.push_back(node);
            
            for(int j=0;j<adj[node].size();j++){
                inDeg[adj[node][j]]--;
                if(inDeg[adj[node][j]]==0){
                    q.push(adj[node][j]);
                }
            }
        }
        
        if(ans.size()==numCourses) return ans;
        return {};
    }
};