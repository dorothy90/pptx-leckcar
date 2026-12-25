# AI slop 없는 UI 원칙 10가지

- 출처: [율무커피(@yulmu_coffee)의 X 글, 2026-12-24](https://x.com/yulmu_coffee/status/2136066910429364588) "마음이 편안해지는 Non AI Slop 디자인"
- 원본 영상: gokhan(@gkurttech), "How to unslop your UI, Part 1" (약 1분 3초)
- 다루는 범위: 글쓰기가 아니라 **앱·웹 화면(UI)**

영상은 원칙 제목과 전후 예시 화면만 보여 주고, 이유를 설명하는 글이나 자막은 없습니다. "수정 전 / 수정 후"는 화면에서 본 내용이고, "정리자 해석"은 영상에 없는 설명입니다. 소리는 듣지 못해서, 음성 설명이 있다면 빠져 있습니다.

## 한눈에 보기

| # | 원문 | 뜻 |
|---|---|---|
| 1 | No colored left borders | 카드 왼쪽에 색 띠를 넣지 않는다 |
| 2 | Delete extra text | 없어도 되는 설명 글을 지운다 |
| 3 | Never nest modals | 모달 위에 모달을 띄우지 않는다 |
| 4 | Write plain copy | 문구는 있는 그대로 쓴다 |
| 5 | Critique it, then delete more | 다시 따져 보고 더 지운다 |
| 6 | Badges are for exceptions | 배지는 예외 상황에만 쓴다 |
| 7 | No layout shift | 로딩 중에 화면이 밀리지 않게 한다 |
| 8 | Make the full row clickable | 행 전체를 누를 수 있게 한다 |
| 9 | Study real apps | 실제 앱을 보고 배운다 |
| 10 | Use one skeleton | 로딩 스켈레톤은 하나만 쓴다 |

## 1. No colored left borders (0:02쯤)

예시: 빵집 주문 목록 "Today's orders"

- **수정 전:** 주문 카드 5개의 왼쪽에 파랑, 주황, 초록, 보라, 빨강 띠가 하나씩 붙어 있다.
- **수정 후:** 띠를 모두 없앴다. 회색 카드에 품목, 주문자, 금액, 시간만 남고, 글자가 띠 자리만큼 왼쪽으로 당겨진다.
- **정리자 해석:** 색에 뜻이 없으면 장식일 뿐이다.

## 2. Delete extra text (0:08쯤)

예시: 거래 내역 내보내기 폼 "Export transactions"

- **수정 전:** 제목, 항목, 버튼마다 설명이 붙어 있다.
- **수정 후:** 아래 설명 5개를 모두 지우고 제목, 라벨, 입력칸, 버튼만 남겼다.

| 위치 | 지운 문구 |
|---|---|
| 제목 아래 | Exporting lets you take your transactions out of Fernway and save them to a file that you can open in other tools. |
| Account | Choose the account you would like to export transactions from. |
| Dates | Only transactions inside this range will be included in your file. |
| Format | CSV works best for spreadsheets. PDF works best for printing. |
| 버튼 아래 | Clicking this button will start your export. Your file will download automatically when it is ready. |

- **정리자 해석:** 라벨과 버튼 이름이 이미 말한 것을 되풀이하는 글이 먼저 지울 대상이다.

## 3. Never nest modals (0:12쯤)

예시: 캘린더 일정 만들기 "New event"

- **수정 전:** New event → Add guests → Create group → "Discard this group?" 순으로 모달 4개가 겹친다.
- **수정 후:** New event 모달 하나만 쓴다. Guests 칸에 "Le"를 치면 바로 아래에 Lena Ortiz, Leo Tan이 뜨고, 고른 사람은 칸 안에 칩으로 들어간다.
- **정리자 해석:** 하위 작업은 새 창 대신 그 자리에서(자동완성, 인라인 입력) 끝낸다.

## 4. Write plain copy (0:19쯤)

예시: 파일 보관 앱 "Cove"

| 수정 전 | 수정 후 |
|---|---|
| Your files, finally free | Files |
| Let's go! (버튼) | Upload files |
| Room to breathe | Storage |
| Sleep well tonight | Backups |
| Better together, not apart | Shared folders |
| Goodbye, clutter! | Deleted files |

- 그대로 둔 것: "42 GB of 100 GB used" 같은 사실 정보와 Add storage, Back up now, Share folder, Delete forever 버튼
- **정리자 해석:** 제목은 그 안에 든 것의 이름, 버튼은 누르면 일어나는 일로 쓴다.

## 5. Critique it, then delete more (0:24쯤)

예시: 숙소 예약 목록 "Bookings". 영상 속 제목에서도 "more"에 줄이 그어지고 사라진다.

- **1차로 지운 것:** 인사말 "Welcome back, Sam. Here is what is happening today."와 통계 카드 3개(128 Bookings, 94% Occupancy, 4.8 Rating)
- **2차로 지운 것:** 필터 버튼(All, Upcoming, Past, Canceled)과 행마다 있던 "Booked 3 days ago on the website" 같은 줄
- **남은 것:** 제목, Add booking 버튼, 예약자, 객실, 날짜
- **정리자 해석:** 한 번 지우고 멈추지 말고, 남은 요소를 같은 기준으로 한 번 더 본다. 필터나 통계를 실제로 쓰는 화면이라면 남겨야 한다.

## 6. Badges are for exceptions (0:30쯤)

예시: 화물 배송 목록 "Shipments"

- **수정 전:** 6개 행 모두에 배지가 있다. Delivered 2개, On time 3개, Delayed 1개.
- **수정 후:** Delayed 배지 하나만 남는다. 나머지 상태는 원래 있던 "Delivered Dec 18", "Arrives Dec 23" 글로 충분하다.
- **정리자 해석:** 정상 상태에는 배지를 달지 않아야 문제가 있는 행이 바로 보인다.

## 7. No layout shift (0:35쯤)

예시: 호텔 객실 예약 "Double room, sea view"

- **수정 전:** 사진 자리가 비어 있다가 사진이 늦게 뜨면서 아래 내용이 밀린다. Book room 버튼이 있던 자리에 사진이 온다.
- **수정 후:** 처음부터 사진 크기만 한 회색 자리를 잡아 둔다. 사진이 떠도 버튼은 움직이지 않는다.
- **정리자 해석:** 웹에서는 이미지에 `width`/`height`나 `aspect-ratio`를 지정하면 된다.

## 8. Make the full row clickable (0:40쯤)

예시: 병원 환자 목록 "Patients"

- **수정 전:** 행 오른쪽 끝의 작은 "View" 링크로 들어간다.
- **수정 후:** "View"를 꺾쇠(›)로 바꾸고, 행 전체가 강조되며 눌린다.

## 9. Study real apps (0:46쯤)

예시: 꽃 배달 결제 화면 "Checkout"

- **수정 전:** Total $64.00이 맨 위, 제목 바로 아래에 있고 Place order 버튼과 떨어져 있다.
- **중간 장면:** 앱 화면 윤곽 3개를 나란히 놓고, 셋 다 맨 아래에 합계 줄과 버튼이 붙어 있다는 공통점을 점선으로 표시한다.
- **수정 후:** Total을 Place order 버튼 바로 위로 옮긴다.
- 어떤 앱을 참고했는지는 영상에 이름이 나오지 않는다.
- **정리자 해석:** 같은 종류의 화면을 여러 개 비교해 공통된 배치를 찾고, 그것을 따른다.

## 10. Use one skeleton (0:52쯤)

예시: 과외 앱 메시지 목록 "Messages"

- **수정 전:** 큰 네모 4개 → "No messages yet" → 가로 막대 여러 줄 → 실제 목록 순으로 화면이 세 번 바뀐다.
- **수정 후:** 실제 목록과 같은 모양(동그란 프로필, 글 두 줄, 시간)의 스켈레톤 하나만 보인 뒤 바로 목록이 뜬다.
- **정리자 해석:** 로딩이 끝나기 전에 "비어 있음" 문구를 보여 주지 않는다.

영상은 10가지 목록과 "Follow for part 2"로 끝납니다.

---

## 부록: 코딩 에이전트에 붙여 넣을 규칙

영상에 있는 글이 아니라, 위 10가지를 지시문으로 바꿔 쓴 것입니다.

```text
UI를 만들거나 고칠 때 아래 규칙을 지켜라.
1. 카드, 행, 콜아웃의 왼쪽에 색 띠를 넣지 마라.
2. 라벨이나 버튼이 이미 말한 내용을 되풀이하는 설명 글을 넣지 마라.
3. 모달 안에서 다른 모달을 열지 마라. 하위 작업은 그 자리에서 처리하라.
4. 제목은 내용의 이름으로, 버튼은 실행되는 동작으로 써라. 홍보 문구를 쓰지 마라.
5. 완성한 뒤 요소를 하나씩 따져 보고, 이 화면의 할 일에 필요 없는 것을 지워라. 이 과정을 한 번 더 하라.
6. 배지는 사용자가 조치해야 하는 예외 상태에만 써라.
7. 늦게 뜨는 이미지와 데이터의 자리를 미리 잡아 화면이 밀리지 않게 하라.
8. 목록의 행이 상세로 이어지면 행 전체를 누를 수 있게 하라.
9. 배치를 정하기 전에 같은 종류의 실제 앱 화면을 여러 개 비교하고 공통된 배치를 따라라.
10. 로딩 스켈레톤은 실제 화면과 같은 모양으로 하나만 써라. 로딩 중에 빈 상태를 보여 주지 마라.
```
