#!/usr/bin/env python3
"""GPU keep-alive: 목표 사용률 유지, 다른 작업이 GPU를 쓰면 자동으로 양보."""
import argparse
import os
import subprocess
import time

import torch


def other_procs_running(gpu: int) -> bool:
    out = subprocess.run(
        ["nvidia-smi", f"--id={gpu}", "--query-compute-apps=pid", "--format=csv,noheader"],
        capture_output=True, text=True,
    ).stdout
    pids = {int(p) for p in out.split() if p.strip().isdigit()}
    pids.discard(os.getpid())
    return bool(pids)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gpu", type=int, default=0)
    p.add_argument("--util", type=float, default=0.6, help="목표 사용률 (0~1)")
    p.add_argument("--size", type=int, default=8192, help="행렬 크기")
    p.add_argument("--mem-gb", type=float, default=0, help="추가로 잡아둘 VRAM(GB)")
    p.add_argument("--yield", dest="yield_", action=argparse.BooleanOptionalAction, default=True,
                   help="다른 프로세스가 GPU를 쓰면 쉼 (--no-yield로 끔)")
    a = p.parse_args()

    dev = torch.device(f"cuda:{a.gpu}")
    x = torch.randn(a.size, a.size, device=dev, dtype=torch.float16)
    y = torch.randn_like(x)
    hold = torch.empty(int(a.mem_gb * 2**30), dtype=torch.uint8, device=dev) if a.mem_gb > 0 else None  # noqa: F841

    period, last_check, paused = 1.0, 0.0, False
    print(f"[keepalive] cuda:{a.gpu} target={a.util:.0%} yield={a.yield_}", flush=True)
    while True:
        now = time.time()
        if a.yield_ and now - last_check > 10:
            new = other_procs_running(a.gpu)
            if new != paused:
                print(f"[keepalive] {'다른 작업 감지 → 일시정지' if new else '재개'}", flush=True)
            paused, last_check = new, now
        if paused:
            time.sleep(1)
            continue
        start = time.time()
        while time.time() - start < period * a.util:
            torch.matmul(x, y)
            torch.cuda.synchronize(dev)
        time.sleep(max(0.0, period - (time.time() - start)))


if __name__ == "__main__":
    main()
