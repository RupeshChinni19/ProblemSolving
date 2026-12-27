class Solution 
{
    public int missingInteger(int[] nums) 
    {
        int s = nums[0];
        for (int i = 1; i < nums.length; i++) 
        {
            if (nums[i] == nums[i - 1] + 1) 
            {
                s += nums[i];
            } else 
            {
                break;
            }
        }
        boolean[] seen = new boolean[3000];
        for (int n : nums) 
        {
            seen[n] = true;
        }
        int x = s;
        while (x < 3000 && seen[x]) 
        {
            x++;
        }
        return x;
    }
}