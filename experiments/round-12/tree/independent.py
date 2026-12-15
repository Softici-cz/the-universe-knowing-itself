"""Independent integer PGFs for the true frontier and for a noisy count test.
Python 3.10+ standard library. Run python3 -B independent.py. No simulation.
The exploratory threshold 8 was selected after checking 6 through 12 at depth 8.
"""
def frontier(depth, top, error_per_thousand):
    # Polynomial coefficients up to top. Higher powers never contribute downward.
    def mul(a,b):
        return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(top+1)]
    def mix(a,b):
        return [x+3*y for x,y in zip(a,b)]
    e=error_per_thousand
    a=[1000-e,e]+[0]*(top-1)   # inactive subtree
    b=c=[e,1000-e]+[0]*(top-1) # active subtree, even / odd
    den=1000
    for _ in range(depth):
        aa=mul(a,a)
        aaa=mul(aa,a)
        b=mix(aaa,mul(mul(a,b),b))
        c=mix(mul(mul(c,c),c),mul(aa,c))
        a=[4*x for x in aaa]
        den=4*den**3
    return b,c,den


if __name__=="__main__":
    for d in range(1,5):
        b,c,den=frontier(d,3**d,0)
        assert not any(b[1::2]) and not any(c[0::2])
        for p in (b,c):
            assert sum(p)==den
            assert sum(i*x for i,x in enumerate(p))*2**d==den*3**d
            assert sum(i*i*x for i,x in enumerate(p))*4**d==den*(2*9**d-6**d)
        if d==2:
            assert b[0]*64==19*den and c[0]==0
    print("Exact noiseless parity, moments and depth-two extinction verified.")
    b,c,den=frontier(8,8,1)
    # Equal prior. Predict even iff the observed positive count is at most 8.
    correct=den+sum(b)-sum(c)
    assert 58*(2*den)<correct*100<59*(2*den)
    print("P(count <= 8 | even), P(count <= 8 | odd), balanced accuracy")
    print(sum(b)/den,sum(c)/den,correct/(2*den))
