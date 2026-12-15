class Solution 
{
    public int maxActiveSectionsAfterTrade(String s) 
    {
        int n = s.length();
        int r = 0;
        int m = 0;
        int p = 0;
        int c = 0;
        int i = 0;
        while (i < n) 
        {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) 
            {
                j++;
            }
            int len = j - i;
            if (s.charAt(i) == '1') 
            {
                r += len;
            } else 
            {
                if (p > 0 && len > 0) 
                {
                    m = Math.max(m, p + len);
                }
                p = len;
            }
            i = j;
        }
        return r + m;
    }
}