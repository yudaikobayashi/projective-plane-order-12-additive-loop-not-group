# Glynn / Kaplan et al. arc polynomials (ordered counts). Integrality and sign at non-prime-power n.
from math import factorial
def P7(q): return (q*q+q+1)*(q*q+q)*q*q*(q-1)**2*(q-3)*(q-5)*(q**4-20*q**3+148*q*q-468*q+498)
def P8(q): return (q*q+q+1)*(q*q+q)*q*q*(q-1)**2*(q-5)*(q**7-43*q**6+788*q**5-7937*q**4+47097*q**3-162834*q*q+299280*q-222960)
c9=[1,-75,2529,-50392,655284,-5787888,34956422,-141107418,356715069,-477084077,143263449,237536370,52873326,-2811240,-588466080,389304720,0,0,0]
def P9(q): return sum(c*q**(18-i) for i,c in enumerate(c9))
def a7_8(q): return -8*(q*q-20*q+78)
def a7_9(q): return -36*q**4+1692*q**3-29052*q*q+212148*q-539784
def a8_9(q): return 9*q*q-243*q+1647
def v(p,x):
    if x==0: return 99
    k=0
    while x%p==0: x//=p; k+=1
    return k
print("n  P7 sign,P7%7!  P8 sign,P8%8!  P9 sign,P9%9!  | coefficients a7_8 a7_9 a8_9")
for n in range(2,41):
    p7,p8,p9=P7(n),P8(n),P9(n)
    print(n, (p7>0)-(p7<0), p7%5040, (p8>0)-(p8<0), p8%40320, (p9>0)-(p9<0), p9%362880, "|", a7_8(n), a7_9(n), a8_9(n))
print("P7(6)=",P7(6))
for n in (6,10,12,14,15,18,20):
    print(n, "P7/7!",P7(n)/5040, "P8/8!",P8(n)/40320,"P9/9!",P9(n)/362880)
