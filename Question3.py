#Good morning! Here's your coding interview problem for today.
#This problem was asked by Apple.
#Implement the function fib(n), 
#which returns the nth number in the Fibonacci sequence, 
# using only O(1) space.

#my answer
def fib(n) : 
    if n <= 1:
        return 1
    else :
        return fib(n-1) + fib(n-2)

# ==========================================
# 🎓 사수의 친절한 멘토링 & 코드 리뷰
# ==========================================

# 1. 🔍 사용자 코드의 문제점 분석
# ------------------------------------------
# 후배님이 작성하신 코드는 재귀(Recursion)를 이용한 매우 직관적이고 전형적인 피보나치 구현입니다. 
# 하지만 이 코드는 애플의 면접 요건인 'O(1) 공간(Space)' 제약을 통과할 수 없습니다. 그 이유는 다음과 같습니다.
#
# ① 공간 복잡도가 O(n)입니다.
#    - 파이썬에서 재귀 호출을 수행하면, 컴퓨터는 함수가 끝날 때까지 실행 상태를 보존하기 위해 메모리의 '콜 스택(Call Stack)'을 쌓아 올립니다.
#    - fib(n)을 계산하기 위해 쌓이는 최대 스택의 깊이는 n에 비례합니다. 즉, 추가적인 공간 복잡도가 O(n)이 되어 문제의 O(1) 제약을 위반합니다.
#
# ② 시간 복잡도가 O(2^n)으로 극단적으로 비효율적입니다.
#    - fib(5)를 구하려면 fib(4)와 fib(3)을 호출해야 하고, fib(4)는 다시 fib(3)과 fib(2)를 호출하는 등, 동일한 값을 중복해서 여러 번 계산하게 됩니다.
#    - n이 40만 넘어가도 프로그램이 멈춘 것처럼 보일 정도로 연산량이 기하급수적으로 폭증합니다.
#
# ③ 피보나치 시작 인덱스의 정합성
#    - 후배님의 코드는 n이 0일 때 1, 1일 때 1, 2일 때 2를 반환합니다 (1, 1, 2, 3, 5, 8...).
#    - 수학적/표준적 피보나치 정의에선 보통 0번째 항을 0, 1번째 항을 1로 잡는 경우가 많습니다 (0, 1, 1, 2, 3, 5, 8...).
#    - 면접장에서는 구현 전에 "0번째 항이 0인지 1인지" 면접관에게 질문(Clarifying Question)하여 동의를 구하는 것이 아주 좋은 가점 포인트입니다!

# ------------------------------------------
# 💡 핵심 해결 아이디어: '반복문(Iteration)'과 '변수 스와핑'
# ------------------------------------------
# 공간 복잡도를 O(1)로 유지하기 위해서는 '재귀 콜 스택'을 전혀 사용하지 않는 반복문(Iterative) 방식을 써야 합니다.
# 피보나치는 결국 '이전의 두 수'만 기억하면 다음 수를 구할 수 있습니다. 
# 따라서 크기가 n인 배열을 다 만들 필요 없이, 단 2개의 변수만 가지고 슬라이딩 윈도우처럼 값을 한 칸씩 밀어주며 갱신(Swap)하면 됩니다.
#
# 파이썬에서는 임시 변수(temp) 없이 `a, b = b, a + b`와 같이 '다중 할당(Tuple Unpacking)'을 이용해 아주 우아하게 구현할 수 있습니다.

# ==========================================
# 🛠️ 정답 패턴 A: 후배님의 인덱스 기준 준수 (fib(0)=1, fib(1)=1)
# ==========================================
# 후배님이 작성하신 수열 흐름(1, 1, 2, 3, 5...)을 그대로 O(1) 공간으로 리팩토링한 코드입니다.

def fib_iterative_user(n):
    if n < 0:
        return 0 # 음수 예외 처리
    if n <= 1:
        return 1
    
    # a는 n-2번째 값, b는 n-1번째 값 역할을 합니다.
    a, b = 1, 1
    
    # 2번째 항부터 n번째 항까지 차례대로 구합니다.
    for _ in range(2, n + 1):
        a, b = b, a + b # 새로운 b는 이전 (a + b)가 되고, a는 이전 b가 됨
        
    return b

# - 시간 복잡도: O(n) (루프를 단 한 번만 돎)
# - 공간 복잡도: O(1) (a, b라는 2개의 변수 공간만 고정적으로 사용)


# ==========================================
# 🛠️ 정답 패턴 B: 표준 피보나치 기준 (fib(0)=0, fib(1)=1)
# ==========================================
# 일반적으로 알고리즘 테스트나 면접에서 가장 널리 쓰이는 표준 정의(0, 1, 1, 2, 3, 5...)에 맞춘 O(1) 구현입니다.

def fib_iterative_standard(n):
    if n < 0:
        return 0
    if n == 0:
        return 0
    if n == 1:
        return 1
        
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
        
    return b

# - 시간 복잡도: O(n)
# - 공간 복잡도: O(1)


# ==========================================
# 🧪 빠른 테스트 및 검증
# ==========================================
if __name__ == "__main__":
    print("--- 패턴 A (후배님 기준: fib(0)=1, fib(1)=1) 테스트 ---")
    print(f"fib_iterative_user(0) = {fib_iterative_user(0)}") # expected: 1
    print(f"fib_iterative_user(1) = {fib_iterative_user(1)}") # expected: 1
    print(f"fib_iterative_user(5) = {fib_iterative_user(5)}") # expected: 8
    print(f"fib_iterative_user(40) = {fib_iterative_user(40)}") # 재귀와 달리 눈 깜짝할 사이에 정답(165580141) 반환!
    
    print("\n--- 패턴 B (표준 기준: fib(0)=0, fib(1)=1) 테스트 ---")
    print(f"fib_iterative_standard(0) = {fib_iterative_standard(0)}") # expected: 0
    print(f"fib_iterative_standard(1) = {fib_iterative_standard(1)}") # expected: 1
    print(f"fib_iterative_standard(5) = {fib_iterative_standard(5)}") # expected: 5
    print(f"fib_iterative_standard(40) = {fib_iterative_standard(40)}") # expected: 102334155

