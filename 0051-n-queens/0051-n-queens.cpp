class Solution {
public:

    bool isSafe(vector<string>& board, int n, int row, int col) {
        
        for(int i=0; i<n; i++) {
            if(board[row][i]=='Q') {
                return false;
            }
        }

        for(int i=0; i<n; i++) {
            if(board[i][col]=='Q') {
                return false;
            }
        }

        for(int i=row, j=col; i>=0 && j>=0; i--, j--) {
            if(board[i][j] == 'Q') {
                return false;
            }
        }

        for(int i=row, j=col; i>=0 && j<n; i--, j++) {
            if(board[i][j] == 'Q') {
                return false;
            }
        }

        return true;
    }

    void getQueens(vector<string>& board, vector<vector<string>>& ans, int n, int row) {
        if(row==n) {
            ans.push_back(board);
            return;
        }

        for(int j=0; j<n; j++) {
            if(isSafe(board, n, row, j)) {
                board[row][j] = 'Q';
                getQueens(board, ans, n, row+1);
                board[row][j] = '.';
            }
        }
    }

    vector<vector<string>> solveNQueens(int n) {

        vector<string> board(n, string(n, '.'));
        vector<vector<string>>ans;

        getQueens(board, ans, n, 0);

        return ans;
    }
};