"""Test implementation of building border."""


def main() -> None:
    """Entrypoint of experiment of building border."""
    string = "ABABABC"

    for i in range(len(string) + 1):
        max_val = 0
        # Pythonにおいては0 == -0であって，j = 0のとき，stringは以下のようになる（簡単のためi = 4）
        # "ABAB"[:0] == "ABAB"[-0:]
        # つまり
        # "" == "ABAB"
        # となって，max_val = max(max_val, i)がスキップされる
        # 本来期待するのは，このif文が真になって，max_val = 0となることだが，max_valの初期値は0なので
        # 結果的に無問題ということになる．
        # だがちょっと気持ち悪いので，対策を考える．
        # そもそも長さ0の一致を調べる必要がないので
        # 1 <= j < i
        # とするのが最も自然であろう．ということで以下の実装
        for j in range(1, i):
            if string[:i][:j] == string[:i][-j:]:
                max_val = max(max_val, j)

        print(i, f"{string[:i] or '""':<7}", max_val)


if __name__ == "__main__":
    main()
