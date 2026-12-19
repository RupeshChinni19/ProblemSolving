class Solution 
{
    public boolean isPrefixString(String s, String[] words) 
    {
        StringBuilder r = new StringBuilder();
        for (String w : words) 
        {
            r.append(w);
            if (r.length() > s.length()) 
            {
                return false;
            }
            if (r.length() == s.length()) 
            {
                return r.toString().equals(s);
            }
        }
        return false;
    }
}