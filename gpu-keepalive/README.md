# gpu-keepalive

할당받은 GPU(RTX 6000 등)가 유휴 상태로 회수되지 않도록 사용률을 일정 수준으로 유지하는 스크립트.

- 1초 주기로 `--util` 비율만큼만 행렬곱을 돌리고 나머지는 쉼 → 목표 사용률 유지
- 다른 프로세스가 같은 GPU를 쓰기 시작하면 자동 일시정지, 끝나면 재개 (`--no-yield`로 끔)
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
| `--yield` / `--no-yield` | on | 다른 프로세스 감지 시 양보 |

## 주의

- `CUDA_VISIBLE_DEVICES`를 쓰면 `--gpu` 번호와 `nvidia-smi` 번호가 다를 수 있어 양보 감지가 어긋날 수 있음.
- 컨테이너 안에서는 다른 프로세스가 `nvidia-smi`에 안 보일 수 있음 → 실제 작업 전에 직접 종료.
