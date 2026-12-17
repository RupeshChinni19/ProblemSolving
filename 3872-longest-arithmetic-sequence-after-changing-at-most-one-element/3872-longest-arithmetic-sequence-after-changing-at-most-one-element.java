class Solution 
{
    public int longestArithmetic(int[] nums) 
    {
        int n = nums.length;
        int[] l = new int[n];
        int[] p = new int[n];
        l[0] = 1;
        l[1] = 2;
        for (int i = 2; i < n; i++) 
        {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) 
            {
                l[i] = l[i - 1] + 1;
            } else 
            {
                l[i] = 2;
            }
        }
        p[n - 1] = 1;
        p[n - 2] = 2;
        for (int i = n - 3; i >= 0; i--) 
        {
            if (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) 
            {
                p[i] = p[i + 1] + 1;
            } else {
                p[i] = 2;
            }
        }
        int r = 2;
        for (int i = 0; i < n; i++) 
        {
            r = Math.max(r, l[i]);
            if (i > 0) 
            {
                r = Math.max(r, l[i - 1] + 1);
            }
            if (i < n - 1) 
            {
                r = Math.max(r, p[i + 1] + 1);
            }
            if (i > 0 && i < n - 1) 
            {
                int s = nums[i + 1] - nums[i - 1];
                if (s % 2 == 0) {
                    int d = s / 2;
                    int a = 1;
                    if (i >= 2 && nums[i - 1] - nums[i - 2] == d) 
                    {
                        a = l[i - 1];
                    }
                    int b = 1;
                    if (i + 2 < n && nums[i + 2] - nums[i + 1] == d) 
                    {
                        b = p[i + 1];
                    }
                    r = Math.max(r, a + 1 + b);
                }
            }
        }
        return r;
    }
}