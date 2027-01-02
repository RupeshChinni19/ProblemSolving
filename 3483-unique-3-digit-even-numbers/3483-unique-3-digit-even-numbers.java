class Solution 
{
    public int totalNumbers(int[] digits) 
    {
        int[] c = new int[10];
        for (int d : digits) 
        {
            c[d]++;
        }
        int r = 0;
        for (int n = 100; n < 1000; n += 2) 
        {
            int a = n / 100;
            int b = n / 10 % 10;
            int e = n % 10;
            c[a]--;
            c[b]--;
            c[e]--;
            if (c[a] >= 0 && c[b] >= 0 && c[e] >= 0) 
            {
                r++;
            }
            c[a]++;
            c[b]++;
            c[e]++;
        }
        return r;
    }
}