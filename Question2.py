#Good morning! Here's your coding interview problem for today.
#This problem was asked by Uber.
#Given an array of integers, return a new array such that each element at index i of the new array is the product of all the numbers in the original array except the one at i.
#For example, if our input was [1, 2, 3, 4, 5], the expected output would be [120, 60, 40, 30, 24]. If our input was [3, 2, 1], the expected output would be [2, 3, 6].
#Follow-up: what if you can't use division?


#My answer
def Cross_Array(array[]):
    cross = 1
    for i in range(len(array[])):
        cross = cross*array[i]
    for j in range(array[]):
        array[j] = cross/array[j]

    return array[]

print(Cross_Array([1,2,3,4,5]))    

#문법/구조 오류
#def Cross_Array(array[]): 파이썬에서 매개변수에 [] 사용 불가 → def cross_array(array):
#len(array[]), for j in range(array[]), return array[] : 모두 잘못된 구문 → 각각 len(array), range(len(array)), return array
#대문자 함수명 Cross_Array 보다는 snake_case 권장 → cross_array
#나눗셈 /은 파이썬 3에서 float 반환 → 정수 배열 기대 시 타입 맞지 않을 수 있음
#알고리즘적 문제
#0(제로) 원소 처리 없음: 곱 전체를 나누는 방식은 0이 하나/여러 개 있을 때 오답 또는 ZeroDivisionError.
#입력 배열 변형: 통상 새 배열을 반환하는 형태가 안전(return new_array).
#예외 케이스: 빈 배열/길이 1 처리 없음.

def cross_array(nums):
    total = 1
    for x in nums:
        total *= x
    return [total // x for x in nums]  # 정수 몫, 0 미대응(권장 X)


#1) 정답 패턴 A — 나눗셈 허용 + 제로 안전 처리 (O(n), O(1) extra)
#규칙
#0이 2개 이상: 결과는 전부 0
#0이 1개: 0이 있는 자리만 “그 자리 제외 전체 곱”, 나머지는 0
#0이 0개: 전체 곱을 각 원소로 나눔

def product_except_self_division(nums):
    n = len(nums)
    if n == 0:
        return []
    zero_cnt = nums.count(0)
    if zero_cnt >= 2:
        return [0] * n
    if zero_cnt == 1:
        total = 1
        zero_idx = -1
        for i, x in enumerate(nums):
            if x == 0:
                zero_idx = i
            else:
                total *= x
        ans = [0] * n
        ans[zero_idx] = total
        return ans
    # zero_cnt == 0
    total = 1
    for x in nums:
        total *= x
    # 정수 문제면 //, 부동소수 허용이면 /
    return [total // x for x in nums]


#장점: 간단, 제로까지 정확히 처리
#단점: “나눗셈 불가” 조건엔 사용할 수 없음

#2) 정답 패턴 B — 나눗셈 없이: 접두(prefix)·접미(suffix) 곱 배열 (O(n) 시간, O(n) 공간)
#아이디어
#prefix[i] = i 왼쪽의 곱, suffix[i] = i 오른쪽의 곱
#정답 = prefix[i] * suffix[i]
#0 개수도 자연스럽게 처리됨

def product_except_self_prefix_suffix(nums):
    n = len(nums)
    if n == 0:
        return []
    prefix = [1] * n
    suffix = [1] * n

    for i in range(1, n):
        prefix[i] = prefix[i - 1] * nums[i - 1]

    for i in range(n - 2, -1, -1):
        suffix[i] = suffix[i + 1] * nums[i + 1]

    return [prefix[i] * suffix[i] for i in range(n)]


#장점: 나눗셈 없이 O(n), 구현 직관적
#단점: O(n) 추가 공간(prefix/suffix)

#3) 정답 패턴 C — 나눗셈 없이: O(1) 추가공간(출력 배열 재사용) (LeetCode 238 표준)
#아이디어
#1차 루프: ans[i]에 왼쪽 곱(prefix) 누적
#2차 루프: right로 오른쪽 곱 누적하며 ans[i] *= right

def product_except_self_inplace(nums):
    n = len(nums)
    if n == 0:
        return []
    ans = [1] * n

    # 왼쪽 곱
    left = 1
    for i in range(n):
        ans[i] = left
        left *= nums[i]

    # 오른쪽 곱
    right = 1
    for i in range(n - 1, -1, -1):
        ans[i] *= right
        right *= nums[i]

    return ans

#장점: 나눗셈 없이 O(n), 추가공간 O(1) (출력 제외)
#단점: 초기화/루프 순서 주의 필요

4) 빠른 테스트
print(product_except_self_division([1,2,3,4,5]))        # [120, 60, 40, 30, 24]
print(product_except_self_division([3,2,1]))            # [2, 3, 6]
print(product_except_self_division([0,1,2,3]))          # [6, 0, 0, 0]
print(product_except_self_division([0,1,0,3]))          # [0, 0, 0, 0]

print(product_except_self_prefix_suffix([1,2,3,4,5]))   # [120, 60, 40, 30, 24]
print(product_except_self_prefix_suffix([3,2,1]))       # [2, 3, 6]

print(product_except_self_inplace([1,2,3,4,5]))         # [120, 60, 40, 30, 24]
print(product_except_self_inplace([3,2,1]))             # [2, 3, 6]
print(product_except_self_inplace([0,1,2,3]))           # [6, 0, 0, 0]

#어떤 패턴을 쓰면 좋나요?

#면접에서 “나눗셈 금지”가 일반적 → 패턴 C가 가장 평가가 좋습니다(O(n) / O(1)).
#제로 처리까지 쉽게 보이고 싶다면 패턴 B도 명확합니다.
#빠르게 통과만 하려면(나눗셈 허용 & 제로 처리 필요) 패턴 A.