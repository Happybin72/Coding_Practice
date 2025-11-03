#Question is
#Good morning! Here's your coding interview problem for today.

#This problem was recently asked by Google.

#Given a list of numbers and a number k, return whether any two numbers from the list add up to k.

#For example, given [10, 15, 3, 7] and k of 17, return true since 10 + 7 is 17.

#Bonus: Can you do this in one pass?

#My answer
array = []
k = 0
answer_question = 0

def answer(array, k){
    for i in range(len(array)){
        for j in range(i+1,len(array)){
            if k == array[i] + array[j]
                return answer_question = 1
        }
    }
}

input(array,k)

#GPT answer
def two_sum_bruteforce(nums, k):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == k:
                return True
    return False

# 예시
print(two_sum_bruteforce([10, 15, 3, 7], 17))  # True

#장점: 구현이 매우 단순, 모든 케이스 확실.
#단점: O(n²) 시간.

#패턴 2: 해시셋(보너스: 원패스, O(n) 시간 / O(n) 공간)

def two_sum_onepass_set(nums, k):
    seen = set()
    for x in nums:                 # 원패스
        need = k - x
        if need in seen:           # 이미 본 값 중 보수가 있다면 OK
            return True
        seen.add(x)
    return False

# 예시
print(two_sum_onepass_set([10, 15, 3, 7], 17))  # True

#장점: 보너스 조건 충족(원패스), 평균 O(n).
#단점: 추가 메모리 O(n).
#참고: k가 짝수이고 k/2가 여러 번 등장하는 케이스도 이 방식은 자연스럽게 처리됩니다(예: k=10, 배열에 5가 2개).

#패턴 3: 정렬 + 투 포인터(O(n log n) 시간 / O(1) 추가공간)

def two_sum_two_pointers(nums, k):
    nums = sorted(nums)
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == k:
            return True
        if s < k:
            i += 1
        else:
            j -= 1
    return False

# 예시
print(two_sum_two_pointers([10, 15, 3, 7], 17))  # True
