# gpu-keepalive

할당받은 GPU(RTX 6000 등)가 유휴 상태로 회수되지 않도록 사용률을 일정 수준으로 유지하는 스크립트.

- 1초 주기로 `--util` 비율만큼만 행렬곱을 돌리고 나머지는 쉼 → 목표 사용률 유지
- 다른 작업이 같은 GPU 메모리를 쓰기 시작하면(시작 시 기준보다 `--yield-gb` 이상 증가) 자동 일시정지, 끝나면 재개 (`--no-yield`로 끔)
- 필요하면 `--mem-gb`로 VRAM도 잡아둠

## 요구사항

- CUDA 지원 PyTorch, `nvidia-smi`

## 실행

```bash
nohup python gpu_keepalive.py --gpu 0 --util 0.6 > keepalive.log 2>&1 &
watch -n 1 nvidia-smi        # 사용률 확인
pkill -f gpu_keepalive.py    # 종료
```

## 옵션

| 옵션 | 기본값 | 설명 |
|---|---|---|
| `--gpu` | 0 | 사용할 GPU 번호 |
| `--util` | 0.6 | 목표 사용률 (0~1) |
| `--size` | 8192 | 행렬 크기 (부하가 부족하면 키움) |
| `--mem-gb` | 0 | 추가로 점유할 VRAM(GB) |
| `--yield` / `--no-yield` | on | 다른 작업 감지 시 양보 |
| `--yield-gb` | 1.0 | 기준 대비 이만큼(GB) 메모리가 늘면 다른 작업으로 판단 |

## 주의

- `CUDA_VISIBLE_DEVICES`를 쓰면 `--gpu` 번호와 `nvidia-smi` 번호가 다를 수 있어, 사용률이 엉뚱한 GPU에 찍히거나 감지가 어긋날 수 있음.
- 로그(`keepalive.log`)의 시작 줄에서 GPU 이름과 baseline을 확인할 것.
