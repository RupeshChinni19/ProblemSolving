class Solution 
{
    public String kthDistinct(String[] arr, int k) 
    {
        java.util.HashMap<String, Integer> c = new java.util.HashMap<>();
        for (String s : arr) 
        {
            c.put(s, c.getOrDefault(s, 0) + 1);
        }
        for (String s : arr) 
        {
            if (c.get(s) == 1) 
            {
                k--;
                if (k == 0) 
                {
                    return s;
                }
            }
        }
        return "";
    }
}