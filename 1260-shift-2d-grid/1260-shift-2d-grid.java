class Solution 
{
    public List<List<Integer>> shiftGrid(int[][] grid, int k) 
    {
        int m = grid.length;
        int n = grid[0].length;
        int t = m * n;
        k %= t;
        int[][] a = new int[m][n];
        for (int i = 0; i < m; i++) 
        {
            for (int j = 0; j < n; j++) 
            {
                int p = (i * n + j + k) % t;
                a[p / n][p % n] = grid[i][j];
            }
        }
        List<List<Integer>> r = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            List<Integer> row = new ArrayList<>();
            for (int j = 0; j < n; j++) {
                row.add(a[i][j]);
            }
            r.add(row);
        }
        return r;
    }
}