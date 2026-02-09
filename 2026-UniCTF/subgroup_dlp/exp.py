from Crypto.Util.number import *
from sage.all import *



# flag = b'UniCTF{Th1s_DLP_probl3m_i5_v3ry_s1mpl3_f0r_y0u!!!}\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
# m = bytes_to_long(flag)
# # print(m.bit_length())
# n = 2**5 * 3**2 * 10711086940911733573 * 188455199626845780197**3 * 988854958862525695246052320176260067587096611000882853771819829938377275059
# # print(n)
# # print(pow(7,m,n))
# # n = 2**5 * 3**2 * 10711086940911733573 * 188455199626845780197**3 * 988854958862525695246052320176260067587096611000882853771819829938377275059
c = 8195229101228793312160531614487746122056220479081491148455134171051226604632289610379779462628287749120056961207013231802759766535835599450864667728106141697

k = [(10711086940911733573,1),(188455199626845780197,3),(988854958862525695246052320176260067587096611000882853771819829938377275059,1)]
# print(factor(4378855613818011376141288878156766871971334481473702827071271540348479410))
# print(isPrime(4378855613818011376141288878156766871971334481473702827071271540348479411))
ps = []
ord_p = []
for p,exp in k:
    Fp = GF(p)
    ord = discrete_log(Fp(c), Fp(7))
    g = Fp(7)
    order = g.multiplicative_order()
    ps.append(order)
    ord_p.append(ord)
    if exp != 1:
        R = Zp(p, prec=exp)
        xa1 = (R(c).log() / R(7).log()).lift()
        ps.append(p**2)
        ord_p.append(xa1)


x = crt(ord_p, ps)

l = 1
for i in ps:
    l = lcm(l,i)
for i in range(2**10):
    x = x + i * l
    flag = long_to_bytes(x)
    # print(x.bit_length())
    if b'UniCTF{' in flag:
        print(x.bit_length())
        print(flag)

# print(a.bit_length())
# print(long_to_bytes(x+9*l))















