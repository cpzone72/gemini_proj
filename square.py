import sys

def main():
    try:
        # 사용자로부터 숫자를 입력받습니다.
        user_input = input("숫자를 입력하세요: ")
        number = float(user_input)
        
        # 제곱을 계산합니다.
        square = number ** 2
        
        # 결과를 출력합니다.
        if number.is_integer():
            print(f"{int(number)}의 제곱은 {int(square)}입니다.")
        else:
            print(f"{number}의 제곱은 {square}입니다.")
            
    except ValueError:
        print("유효한 숫자를 입력해 주세요.")

if __name__ == "__main__":
    main()
