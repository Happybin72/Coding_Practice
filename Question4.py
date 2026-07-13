#Given an array of a million integers between zero and a billion, 
# out of order, 
# how can you efficiently sort it? 
# Assume that you cannot store an array of a billion elements in memory
# 
# my answer

#나라면 반을 나눠서 비교하고, 또 반을 나눠서 비교하고, 또 반을 나눠서 비교할 것 같아.

# [사용자 작성 코드 (실행 에러 방지를 위해 주석 처리)]
# from os import O_RANDOM
# array[] = for i in range(O_RANDOM(1,1000000)):
# 
# for i in range(array[]):
#     if array[i] > array[i+1]:
#         array[i] = array[i]
#     else array[i] < array[i+1]:
#         array[i] = array[i+1] 

# ==========================================
# 🎓 사수의 친절한 멘토링 & 코드 리뷰
# ==========================================

# 1. 🔍 사용자 아이디어 및 코드 분석
# ------------------------------------------
# ① "반을 나누고 비교한다"는 생각은 대단히 훌륭한 통찰입니다!
#    - 이는 알고리즘 기법 중 '분할 정복(Divide and Conquer)'에 해당하며, 대표적으로 '병합 정렬(Merge Sort)'과 '퀵 정렬(Quick Sort)'의 모태가 되는 아이디어입니다.
#    - 100만 개의 데이터를 이 방식으로 정렬하면 O(N log N) 시간 복잡도로 매우 빠르게 해결할 수 있습니다.
#
# ② 문법적/구조적 오류 피드백 (로컬 오답노트 [Python-01] 반영)
#    - `from os import O_RANDOM`: `os.O_RANDOM`은 파일 열기 플래그 상수입니다. 난수 생성에는 `random` 모듈을 사용해야 합니다.
#    - `array[]`: 파이썬에서는 배열/리스트를 선언하거나 매개변수로 지정할 때 이름 뒤에 대괄호를 붙이지 않습니다 (`array = ...`).
#    - `array[] = for i in range(...)`: 리스트 컴프리헨션 문법 오류입니다. 파이썬에서는 리스트를 채울 때 `[i for i in range(...)]` 형태를 사용합니다.
#    - `for i in range(array[])`: `range()` 내부에는 정수값이 들어가야 합니다. 리스트 크기만큼 순회하려면 `len(array)`를 넘겨주어야 합니다.
#    - `else array[i] < array[i+1]:`: `else` 뒤에는 조건식이 올 수 없습니다. 조건 분기가 더 필요하다면 `elif`를 사용해야 합니다.
#    - `array[i] = array[i+1]`: 이 로직은 두 값의 순서를 바꾸지 못하고 덮어쓰기만 하여 데이터가 소실됩니다. swap을 하려면 `array[i], array[i+1] = array[i+1], array[i]`와 같은 파이썬 튜플 언패킹을 사용해야 합니다.
#    - 또한 인접한 원소만 한 번 비교하는 단일 루프는 배열을 완전히 정렬할 수 없으며(버블 정렬의 1패스에 불과), 이를 완전히 정렬하기 위해 이중 루프를 돌리면 O(N^2)의 복잡도가 되어 100만 개의 원소 정렬 시 시간 초과(연산 1조 번)가 발생합니다.

# 2. 💡 핵심 문제 분석 & 해결 전략
# ------------------------------------------
# 이 문제의 핵심 제약은 "10억(a billion) 크기의 배열을 메모리에 올릴 수 없다"는 점입니다.
#
# ① 메모리 크기 가늠하기
#    - 10억 개의 정수를 기록하기 위한 카운팅 정렬용 빈도 배열(Frequency Array)을 만들면 약 4GB 이상의 메모리가 필요해 제한을 초과합니다. (조건 위배)
#    - 반면, 정렬해야 하는 입력값인 100만 개의 정수 배열 자체는 32비트 정수 기준 약 4MB로 매우 가볍습니다. 즉, **입력 배열 자체는 메모리에 전부 올려도 아무런 문제가 없습니다.**
#
# ② 해결 전략
#    - **방안 A. 파이썬 기본 Timsort (내장 sorted / .sort())**
#      - 시간 복잡도 O(N log N)으로 100만 개의 데이터를 정렬하는 가장 단순하고 확실한 방법입니다.
#      - 추가 메모리도 입력 크기에 비례하는 O(N)으로 매우 적습니다.
#    - **방안 B. 기수 정렬 (Radix Sort)**
#      - 10억이라는 크기의 카운트 배열을 만드는 대신, 자릿수별(1의 자리, 10의 자리, 100의 자리...)로 카운팅 정렬을 반복하는 기수 정렬을 사용합니다.
#      - 10진수 기준 0~10억은 자릿수 $d \le 10$이므로, 고정 크기 10짜리 카운트 배열만 사용하여 O(d * N) 시간 복잡도로 O(N)에 가깝게 매우 빠르게 정렬할 수 있습니다. 메모리도 거의 먹지 않습니다.

# ==========================================
# 🛠️ 정답 패턴 A: 파이썬 내장 정렬 (Timsort)
# ==========================================
# 실무 및 코딩 테스트에서 가장 권장되는 안전하고 빠른 방법입니다.
def solve_via_timsort(nums):
    # 파이썬 내장 sort()는 하이브리드 정렬인 Timsort를 사용하여 매우 빠르고 안정적입니다.
    # 시간 복잡도: O(N log N) | 공간 복잡도: O(N) (100만 개 기준 약 4MB 이하)
    return sorted(nums)

# ==========================================
# 🛠️ 정답 패턴 B: 메모리 제약 극복형 기수 정렬 (Radix Sort)
# ==========================================
# 대규모 범위(10억)의 숫자를 O(N) 시간에 정렬하는 고전적이고 영리한 알고리즘입니다.
def radix_sort(nums):
    if not nums:
        return nums
        
    # 최대값의 자릿수를 구하기 위함
    max_num = max(nums)
    
    # 1의 자리(exp=1)부터 시작하여 자릿수를 올려가며 카운팅 정렬 수행
    exp = 1
    while max_num // exp > 0:
        nums = counting_sort_by_digit(nums, exp)
        exp *= 10
    return nums

def counting_sort_by_digit(nums, exp):
    n = len(nums)
    output = [0] * n
    count = [0] * 10  # 10진수 자릿수(0~9)를 위한 크기 10짜리 배열 (메모리 O(1) 수준으로 매우 안전)
    
    # 현재 자릿수(exp) 기준 빈도 계산
    for i in range(n):
        index = (nums[i] // exp) % 10
        count[index] += 1
        
    # 누적 빈도로 변환하여 정렬된 위치 계산
    for i in range(1, 10):
        count[i] += count[i - 1]
        
    # 역순으로 훑으며 결과 배열에 배치 (안정 정렬 유지)
    for i in range(n - 1, -1, -1):
        index = (nums[i] // exp) % 10
        output[count[index] - 1] = nums[i]
        count[index] -= 1
        
    return output

# - 시간 복잡도: O(d * N) (여기서 d는 자릿수 개수, 10억 이하이므로 d <= 10, 즉 사실상 O(N))
# - 공간 복잡도: O(N) (자릿수 배열 크기 10은 무시 가능하며, 결과 배열 4MB 정도만 사용)

# ==========================================
# 🧪 빠른 테스트 및 성능 비교
# ==========================================
if __name__ == "__main__":
    import random
    import time
    
    # 100만 개는 로컬 환경에 따라 몇 초 소요될 수 있으므로, 
    # 정합성 검증을 위해 100,000개 난수를 사용해 테스트해 봅니다.
    test_size = 100000
    print(f"--- {test_size:,}개 난수 정렬 테스트 (범위: 0 ~ 1,000,000,000) ---")
    
    # 0부터 10억 사이의 난수 생성
    random_array = [random.randint(0, 10**9) for _ in range(test_size)]
    
    # 1) Timsort 테스트
    start = time.time()
    res_timsort = solve_via_timsort(random_array)
    timsort_time = time.time() - start
    print(f"파이썬 내장 Timsort 소요 시간: {timsort_time:.5f}초 (정렬 확인: {res_timsort == sorted(random_array)})")
    
    # 2) Radix Sort 테스트
    start = time.time()
    res_radix = radix_sort(random_array)
    radix_time = time.time() - start
    print(f"기수 정렬(Radix Sort) 소요 시간: {radix_time:.5f}초 (정렬 확인: {res_radix == sorted(random_array)})")

    