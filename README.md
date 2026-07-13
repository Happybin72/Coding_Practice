# 💻 Coding Practice

Python을 활용한 코딩 인터뷰 문제 풀이 및 알고리즘 구현 연습 저장소입니다.

## 🛠️ Tech Stack & Badges
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 문제 목록 및 해결 전략

| 번호 | 출처 / 문제명 | 핵심 요구사항 및 제약 조건 | 적용 알고리즘 및 해결 방식 | 파일 링크 |
|:---:|:---|:---|:---|:---|
| **Q1** | **Google**<br>Two Sum | 리스트 원소 중 두 수의 합이 $k$가 되는지 판별 (One-pass 권장) | Hash Set (평균 $O(N)$ 시간 / $O(N)$ 공간)<br>Two Pointer ($O(N \log N)$ 시간 / $O(1)$ 공간) | [Question1.py](file:///C:/Users/SebinKim/Desktop/Coding/Practice/Question1.py) |
| **Q2** | **Uber**<br>Product of Array Except Self | 나를 제외한 모든 원소의 곱 배열 반환 (나눗셈 사용 금지) | Prefix/Suffix 곱 누적 ($O(N)$ 시간 / $O(N)$ 공간)<br>출력 배열 재사용 inplace ($O(N)$ 시간 / $O(1)$ 공간) | [Question2.py](file:///C:/Users/SebinKim/Desktop/Coding/Practice/Question2.py) |
| **Q3** | **Apple**<br>Fibonacci Sequence | 피보나치 수열의 $n$번째 값 반환 (공간 복잡도 $O(1)$ 제한) | Iterative Loop & 변수 스와핑 ($O(N)$ 시간 / $O(1)$ 공간) | [Question3.py](file:///C:/Users/SebinKim/Desktop/Coding/Practice/Question3.py) |
| **Q4** | **Google**<br>Efficient Sorting | 10억 범위의 100만 개 난수 정렬 (10억 크기 배열 메모리 적재 불가) | 파이썬 Timsort ($O(N \log N)$ 시간 / $O(N)$ 공간)<br>기수 정렬 (Radix Sort) ($O(d \cdot N)$ 시간 / $O(N)$ 공간) | [Question4.py](file:///C:/Users/SebinKim/Desktop/Coding/Practice/Question4.py) |

## 💡 Trouble Shooting & Lessons Learned

개발을 진행하며 겪은 문제들과 피드백은 [로컬 오답 노트](file:///C:/Users/SebinKim/Desktop/Coding/Practice/local_lessons_learned.md)에 체계적으로 기록하여 관리하고 있습니다.

1. **Python Syntax 실수 방지**
   - C/C++ 등 타 언어의 습관으로 리스트 매개변수나 선언 시 `array[]` 형태를 사용하는 문법 오류 방지 (`array`로 단일화).
   - `else` 뒤에는 조건을 기술할 수 없으므로 다중 분기는 `elif`를 사용.
2. **나눗셈 연산 반환 타입 유의**
   - 파이썬 3에서 `/` 연산자는 항상 float를 반환하므로 정수 몫 연산 시 `//` 연산자 명시적 사용.
3. **메모리 제한 제약 우회**
   - 10억 개의 카운팅용 배열 생성 불가 제약을 우회하기 위해 **기수 정렬(Radix Sort)**의 자릿수 분할(Counting Sort) 테이블을 10 크기로 한정하여 $O(1)$의 공간으로 연산 속도 $O(N)$을 달성.
