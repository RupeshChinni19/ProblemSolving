class Solution 
{
    public int longestMonotonicSubarray(int[] nums) 
    {
        int r = 1;
        int u = 1;
        int d = 1;
        for (int i = 1; i < nums.length; i++) 
        {
            if (nums[i] > nums[i - 1]) 
            {
                u++;
                d = 1;
            } else if (nums[i] < nums[i - 1]) 
            {
                d++;
                u = 1;
            } else 
            {
                u = 1;
                d = 1;
            }
            r = Math.max(r, Math.max(u, d));
        }
        return r;
    }
}