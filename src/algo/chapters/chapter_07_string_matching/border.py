def main():
    string = "ABABABC"

    for i in range(len(string) + 1):
        max_val = 0
        for j in range(i):
            if string[:i][:j] == string[:i][-j:]:
                max_val = max(max_val, j)

        print(i, f"{string[:i] or '""':<7}", max_val)


if __name__ == "__main__":
    main()
