USD_RATE = 150.0


def input_yen():
    yen = float(input("値段（円）を入力してください: "))
    if yen < 0:
        raise ValueError("0以上の金額を入力してください")
    return yen


if __name__ == "__main__":
    print(input_yen())
