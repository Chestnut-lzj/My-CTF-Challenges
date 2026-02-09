import os
import random
import sys
import signal

def banner():
    print(r"""
  _    _       _  _____ _____ ______ 
 | |  | |     (_) / ____|_   _|  ____|
 | |  | |_ __  _ | |      | | | |__   
 | |  | | '_ \| | |      | | |  __|  
 | |__| | | | | | |____  | | | |     
  \____/|_| |_|_|\_____| |_| |_|     
    """)
    print("Welcome to the UniCTF Random Challenge!")
    print("-" * 50)


if __name__ == "__main__":
    banner()
    signal.alarm(60)

    FLAG = os.environ.get("FLAG", "UniCTF{fake_flag}")
    secret = os.urandom(32)
    rng = random.Random(int.from_bytes(secret, 'big'))

    outputs = [rng.getrandbits(b'\x1e\x40\x20'[i % 3]) for i in range(300)]
    print(outputs)


    try:
        guess_hex = input("secret (hex): ").strip()
        guess = bytes.fromhex(guess_hex)
        if guess == secret:
            print(f"Correct! Here is your flag: {FLAG}")
        else:
            print("Wrong secret!")
    except Exception:
        print("Invalid input format.")