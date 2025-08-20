from numpy import arange, sqrt, log10, log2
import matplotlib.pyplot as plt

fn_values=[]

def f_n(n):
    return 2*log2(n)

for i in arange(1, 200, 0.1):
    fn_values.append(f_n(i))

plt.figure()
plt.plot(arange(1,200,0.1),fn_values,'b--',label=r'$2*log2(n)$')
plt.yscale('log')
plt.legend(loc='lower right')


gn_values=[]

def g_n(n):
    return 3*log2(n**2) + 2

for i in arange(1, 200, 0.1):
    gn_values.append(g_n(i))

plt.plot(arange(1,200,0.1),gn_values,'r--',label=r'$3*log(n^2) + 2$')
plt.yscale('log')
plt.legend(loc='lower right')


hn_values=[]

def h_n(n):
    return 8*log2(n)

for i in arange(1, 200, 0.1):
    hn_values.append(h_n(i))

plt.plot(arange(1,200,0.1),hn_values,'y--',label=r'$8*log(n)$')
plt.yscale('log')
plt.legend(loc='lower right')

plt.savefig('deveres.png', dpi=300)