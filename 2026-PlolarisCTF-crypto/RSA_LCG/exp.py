from sage.all import *
from sage.rings.generic import ProductTree
from Crypto.Util.number import *
from pwn import *


io = remote('nc1.ctfplus.cn',  21307)


io.recvuntil(b"N = ")
N = int(io.recvline().strip())
io.recvuntil(b"e = ")
e = int(io.recvline().strip())
io.recvuntil(b"[+] leak: (")
line = io.recvline().decode().strip()
a = int(line.split(',')[0])
leak_diff_e = int(line.split(',')[1].replace(')', ''))

io.recvuntil(b"[+] Output 1: ")
Out_1 = int(io.recvline().strip())
io.recvuntil(b"[+] Output 2: ")
Out_2 = int(io.recvline().strip())

Out_1_new = (Out_1 * pow(a, e, N)) % N

F.<x> = Zmod(N, is_field=True)[]

@parallel(ncpus=20)
def get_resultant(i):
    B = x ^ e - Out_1_new
    A = (x + i) ^ e - Out_2 - B
    t = 1
    while A.degree():
        t *= B.lc()
        A, B = B, A % B
    return F(i) ^ e, t ^ 2 * A[0] ^ B.degree()

arr = [a for _, a in get_resultant([0..e])]


xs = [item[0] for item in arr]
ys = [item[1] for item in arr]

poly = ProductTree([x - xi for xi in xs]).interpolation(ys)
expanded_poly = F([j for i in poly for j in [i] + [0] * (e - 1)])


r = -gcd(expanded_poly, (x - a) ^ e - leak_diff_e)[0]
s = -gcd(x ^ e - Out_1, (a*x +  r) ^ e - Out_2)[0]

seed = (s - r) * inverse(a,N)


io.sendline(long_to_bytes(int(seed)).hex().encode())
io.interactive()
