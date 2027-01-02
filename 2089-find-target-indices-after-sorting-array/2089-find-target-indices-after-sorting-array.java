class Solution 
{
    public List<Integer> targetIndices(int[] nums, int target) 
    {
        int less = 0;
        int eq = 0;
        for (int n : nums) 
        {
            if (n < target) 
            {
                less++;
            } else if (n == target) 
            {
                eq++;
            }
        }
        List<Integer> r = new ArrayList<>();
        for (int i = 0; i < eq; i++) 
        {
            r.add(less + i);
        }
        return r;
    }
}