a = [1,3,5,70,23]

def max(b):
    n = len(b);
    max = -222;

    for i in range(0,n):
        # if(a[i]>max):
        #     max = a[i];
        #     return max;
        if(a[i]> max):
        max = a[i]
    return max;


ans = max(a);
print(ans);
