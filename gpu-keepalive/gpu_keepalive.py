#!/usr/bin/env python3
"""GPU keep-alive: 목표 사용률 유지, 다른 작업이 GPU를 쓰면 자동으로 양보.

다른 작업 감지는 PID가 아니라 GPU 메모리 사용량으로 한다.
(컨테이너에서는 nvidia-smi의 PID가 호스트 기준이라 자기 자신과 구분이 안 됨)
시작 직후 메모리 사용량을 기준값으로 잡고, 그보다 --yield-gb 이상 늘면 다른 작업으로 보고 쉰다.
"""
import argparse
import subprocess
import time

import torch


def mem_used_mib(gpu: int):
    """nvidia-smi 기준 해당 GPU의 사용 중 메모리(MiB). 실패 시 None."""
    try:
        out = subprocess.run(
            ["nvidia-smi", f"--id={gpu}", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        return int(out.splitlines()[0])
    except Exception:
        return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gpu", type=int, default=0, help="GPU 번호 (nvidia-smi 번호와 같아야 함)")
    p.add_argument("--util", type=float, default=0.6, help="목표 사용률 (0~1)")
    p.add_argument("--size", type=int, default=8192, help="행렬 크기")
    p.add_argument("--mem-gb", type=float, default=0, help="추가로 잡아둘 VRAM(GB)")
    p.add_argument("--yield", dest="yield_", action=argparse.BooleanOptionalAction, default=True,
                   help="다른 작업이 GPU 메모리를 쓰면 쉼 (--no-yield로 끔)")
    p.add_argument("--yield-gb", type=float, default=1.0, help="기준보다 이만큼(GB) 늘면 다른 작업으로 판단")
    a = p.parse_args()

    dev = torch.device(f"cuda:{a.gpu}")
    x = torch.randn(a.size, a.size, device=dev, dtype=torch.float16)
    y = torch.randn_like(x)
    torch.matmul(x, y)  # cuBLAS 워크스페이스까지 미리 잡아 기준값에 포함
    hold = torch.empty(int(a.mem_gb * 2**30), dtype=torch.uint8, device=dev) if a.mem_gb > 0 else None  # noqa: F841
    torch.cuda.synchronize(dev)
    time.sleep(1)

    baseline = mem_used_mib(a.gpu)
    if a.yield_ and baseline is None:
        print("[keepalive] nvidia-smi로 메모리를 못 읽음 → 양보 기능 끔", flush=True)
        a.yield_ = False
    print(f"[keepalive] cuda:{a.gpu} ({torch.cuda.get_device_name(dev)}) target={a.util:.0%} "
          f"yield={a.yield_} baseline={baseline}MiB", flush=True)

    threshold = a.yield_gb * 1024
    period, last_check, paused = 1.0, 0.0, False
    while True:
        now = time.time()
        if a.yield_ and now - last_check > 10:
            used = mem_used_mib(a.gpu)
            new = used is not None and used - baseline > threshold
            if new != paused:
                msg = f"다른 작업 감지(used={used}MiB, baseline={baseline}MiB) → 일시정지" if new else "재개"
                print(f"[keepalive] {msg}", flush=True)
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
