class Solution 
{
    public String smallestSubsequence(String s) 
    {
        int[] last = new int[26];
        int n = s.length();
        for (int i = 0; i < n; i++) 
        {
            last[s.charAt(i) - 'a'] = i;
        }
        boolean[] seen = new boolean[26];
        StringBuilder r = new StringBuilder();
        for (int i = 0; i < n; i++) 
        {
            char c = s.charAt(i);
            if (seen[c - 'a']) 
            {
                continue;
            }
            while (r.length() > 0) 
            {
                char t = r.charAt(r.length() - 1);
                if (t > c && last[t - 'a'] > i) 
                {
                    seen[t - 'a'] = false;
                    r.deleteCharAt(r.length() - 1);
                } else {
                    break;
                }
            }
            r.append(c);
            seen[c - 'a'] = true;
        }
        return r.toString();
    }
}