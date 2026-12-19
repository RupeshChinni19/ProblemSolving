class Solution 
{
    public String reverseParentheses(String s) 
    {
        int n = s.length();
        int[] p = new int[n];
        int[] st = new int[n];
        int t = 0;
        for (int i = 0; i < n; i++) 
        {
            char c = s.charAt(i);
            if (c == '(') 
            {
                st[t++] = i;
            } 
            else if (c == ')') 
            {
                int j = st[--t];
                p[i] = j;
                p[j] = i;
            }
        }
        StringBuilder r = new StringBuilder();
        int i = 0;
        int d = 1;
        while (i < n) 
        {
            char c = s.charAt(i);
            if (c == '(' || c == ')') 
            {
                i = p[i];
                d = -d;
            } 
            else 
            {
                r.append(c);
            }
            i += d;
        }
        return r.toString();
    }
}