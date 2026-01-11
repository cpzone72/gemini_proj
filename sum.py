import sys

def main():
    try:
        # 사용자로부터 두 숫자를 입력받음
        num1 = float(input("첫 번째 숫자를 입력하세요: "))
        num2 = float(input("두 번째 숫자를 입력하세요: "))
        
        # 합계 계산
        total = num1 + num2
        
        # 결과 출력 (소수점 이하가 .0이면 정수로 표시)
        if total.is_integer():
            print(f"두 숫자의 합은 {int(total)}입니다.")
        else:
            print(f"두 숫자의 합은 {total}입니다.")
            
    except ValueError:
        print("오류: 유효한 숫자를 입력해 주세요.")

if __name__ == "__main__":
    main()
