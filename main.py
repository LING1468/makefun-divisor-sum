import sys,os,math,random
sys.setrecursionlimit(10000)
def is_prob_prime(n):
    if n<2:return False
    small=[2,3,5,7,11,13,17,19,23,29,31,37]
    for p in small:
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    # deterministic for 64-bit
    for a in [2,325,9375,28178,450775,9780504,1795265022]:
        if a%n==0:continue
        x=pow(a,d,n)
        if x==1 or x==n-1:continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def pollard(n):
    if n%2==0:return 2
    if n%3==0:return 3
    # Brent variant with batched gcd: far fewer gcd calls on hard semiprimes
    while True:
        y=random.randrange(1,n);c=random.randrange(1,n);m=128
        g=r=q=1
        while g==1:
            x=y
            for _ in range(r):y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n;q=q*abs(x-y)%n
                g=math.gcd(q,n);k+=m
            r*=2
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
        if g!=n:return g
def factor(n,res):
    if n==1:return
    if is_prob_prime(n):res.append(n);return
    d=pollard(n);factor(d,res);factor(n//d,res)
_cache={}
def sigma(n):
    if n in _cache:return _cache[n]
    if n==1:return 1
    fs=[];factor(n,fs);fs.sort()
    ans=1;i=0
    while i<len(fs):
        j=i
        while j<len(fs) and fs[j]==fs[i]:j+=1
        p=fs[i];e=j-i
        ans*= (pow(p,e+1)-1)//(p-1)
        i=j
    _cache[n]=ans
    return ans
def solve(data):
    nums=list(map(int,data.split()))
    if not nums:return ""
    n=nums[0];xs=nums[1:1+n]
    return "\n".join(str(sigma(x)) for x in xs)
def main():
    # platform paths
    inp=None;out=None
    if os.path.isdir("/input"):
        files=[f for f in os.listdir("/input") if f.endswith(".in")]
        if files:
            inp=os.path.join("/input",files[0])
            os.makedirs("/output",exist_ok=True)
            out=os.path.join("/output",files[0][:-3]+".out")
    if inp:
        data=open(inp).read();res=solve(data);open(out,"w").write(res+"\n")
    else:
        sys.stdout.write(solve(sys.stdin.read())+"\n")
if __name__=="__main__":main()
