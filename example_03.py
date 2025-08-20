from numpy import arange, sqrt, log10, log2
import matplotlib.pyplot as plt

fn_values=[]

def f_n(n):
    return 2**n

for i in arange(1, 1000, 0.1):
    fn_values.append(f_n(i))

plt.figure()
plt.plot(arange(1,1000,0.1),fn_values,'b--',label=r'$2^n$')
plt.legend(loc='lower right')


gn_values=[]

def g_n(n):
    return n**3

for i in arange(1, 1000, 0.1):
    gn_values.append(g_n(i))

plt.plot(arange(1,1000,0.1),gn_values,'r--',label=r'$n^3$')
plt.legend(loc='lower right')


hn_values=[]

def h_n(n):
    return n**2

for i in arange(1, 1000, 0.1):
    hn_values.append(h_n(i))

plt.plot(arange(1,1000,0.1),hn_values,'b--',label=r'$n^2$')
plt.legend(loc='lower right')


in_values=[]

def i_n(n):
    return n*log2(n)

for i in arange(1, 1000, 0.1):
    in_values.append(i_n(i))

plt.plot(arange(1,1000,0.1), in_values,'g--',label=r'$n*log2(n)$')
plt.legend(loc='lower right')


jn_values=[]

def j_n(n):
    return n

for i in arange(1, 1000, 0.1):
    jn_values.append(j_n(i))

plt.plot(arange(1,1000,0.1),jn_values,'m--',label=r'$n$')
plt.legend(loc='lower right')


kn_values=[]

def k_n(n):
    return log2(n)

for i in arange(1, 1000, 0.1):
    kn_values.append(k_n(i))

plt.plot(arange(1,1000,0.1),kn_values,'c--',label=r'$log2(n)$')
plt.legend(loc='lower right')
plt.ylim(0,1000)
plt.xlim(0,1000)
plt.savefig('example_03.png', dpi=300)