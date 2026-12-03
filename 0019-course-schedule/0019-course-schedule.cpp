class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> adj(numCourses);
        for (auto &it : prerequisites)
            adj[it[0]].push_back(it[1]);

        vector<int> indegree(numCourses, 0);
        for (int i = 0; i < numCourses; i++)
            for (int j = 0; j < adj[i].size(); j++)
                indegree[adj[i][j]]++;

        vector<int> ans;
        queue<int> q;
        for (int i = 0; i < numCourses; i++)
            if (!indegree[i])
                q.push(i);

        while (!q.empty()) {
            int node = q.front();
            q.pop();
            ans.push_back(node);
            for (int it : adj[node]) {
                indegree[it]--;
                if (indegree[it] == 0)
                    q.push(it);
            }
        }
        return ans.size() == numCourses;
    }
};