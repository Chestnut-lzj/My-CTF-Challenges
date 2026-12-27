from pwn import *
import json
import time

# 设置日志级别为 error，避免干扰输出
context.log_level = 'error'


def parse_list(s):
    try:
        start = s.find(b'[')
        end = s.rfind(b']')
        if start == -1 or end == -1: return []
        content = s[start:end + 1]
        # 处理字节串并解析为列表
        return eval(content.decode())
    except:
        return []


def get_shuffled_keys():
    """获取 Option 1 泄露的乱序 Key Part A"""
    # io = process(["python3", "task.py"])
    io = remote('nc1.ctfplus.cn', 36428)
    io.recvuntil(b'option > ')
    io.sendline(b'1')
    io.recvuntil(b'Key Part A: ')
    key0 = parse_list(io.recvline())
    io.close()
    return key0


def solve():
    print("[*] 正在获取混淆后的 Key Part A...")
    shuffled_pool = get_shuffled_keys()
    print(f"[*] 成功获取 {len(shuffled_pool)} 个候选数字。")
    print(shuffled_pool)
    correct_order = []

    # 逐个确定正确位置的数字
    for i in range(len(shuffled_pool)):
        print(f"\n[第 {i + 1} 位] 正在匹配...", end="", flush=True)

        found_at_this_pos = False

        for candidate in shuffled_pool:

            # r = process(["python3", "task.py"])
            r = remote('nc1.ctfplus.cn', 36428)
            r.recvuntil(b'option > ')
            r.sendline(b'2')


            for known in correct_order:
                r.recvuntil(b'number: ')
                r.sendline(str(known).encode())
            if i == 35:
                # print(candidate)
                print(shuffled_pool)
                print(correct_order)
                r.interactive()

            r.recvuntil(b'number: ')

            start_t = time.time()
            r.sendline(str(candidate).encode())

            try:
                # 设置 0.5 秒超时。如果是正确的，服务器会立即返回下一个提示符
                # 如果是错误的，服务器会卡在 random_prime 计算中
                if i != 35:
                    r.recvuntil(b'number: ')
                else :
                    r.recvuntil(b'flag: ')
                duration = time.time() - start_t
                # print(duration)
                # 判断条件：时间短 且 成功收到了后续提示
                if duration < 0.5:
                    print(f" 找到匹配! -> {candidate}")
                    correct_order.append(candidate)
                    shuffled_pool.remove(candidate)
                    found_at_this_pos = True
                    r.close()
                    break
                else:
                    r.close()
            except:
                r.close()

        if not found_at_this_pos:
            print("\n[!] 匹配失败，请检查逻辑或 Seed 是否变化。")
            return

    # --- 最后一步：获取 Flag ---
    print("\n[+] 序列还原完成！正在领取 Flag...")
    # print(correct_order)
    # r = process(["python3", "task.py"])
    r = remote('nc1.ctfplus.cn', 36428)
    r.recvuntil(b'option > ')
    r.sendline(b'2')
    for val in correct_order:
        r.recvuntil(b'number: ')
        r.sendline(str(val).encode())

    r.recvuntil(b'Flag:')
    print(f"\n[!] 拿到 Flag: {r.recvline().strip().decode()}")


if __name__ == '__main__':
    solve()