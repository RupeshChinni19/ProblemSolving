class Solution 
{
    public int countDaysTogether(String arriveAlice, String leaveAlice, String arriveBob, String leaveBob) 
    {
        int[] m = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int[] p = new int[13];
        for (int i = 0; i < 12; i++) 
        {
            p[i + 1] = p[i] + m[i];
        }
        int a = day(arriveAlice, p);
        int b = day(leaveAlice, p);
        int c = day(arriveBob, p);
        int d = day(leaveBob, p);
        int r = Math.min(b, d) - Math.max(a, c) + 1;
        return Math.max(0, r);
    }

    private int day(String s, int[] p) 
    {
        int mo = Integer.parseInt(s.substring(0, 2));
        int da = Integer.parseInt(s.substring(3, 5));
        return p[mo - 1] + da;
    }
}