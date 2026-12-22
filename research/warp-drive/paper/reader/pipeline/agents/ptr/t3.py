exec(open('poly.py').read())
D=sp.simplify(sp.expand((U+EE).subs({x:h*k,eta:h/e})-P))
print('decomposition residual:',D)
