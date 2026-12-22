class Solution 
{
    public int minDeletion(String s, int k) 
    {
        int[] f = new int[26];
        for (int i = 0; i < s.length(); i++) 
        {
            f[s.charAt(i) - 'a']++;
        }
        java.util.Arrays.sort(f);
        int r = 0;
        int d = 0;
        for (int i = 0; i < 26; i++) 
        {
            if (f[i] > 0) 
            {
                d++;
            }
        }
        int i = 0;
        while (d > k) 
        {
            if (f[i] > 0) 
            {
                r += f[i];
                d--;
            }
            i++;
        }
        return r;
    }
}