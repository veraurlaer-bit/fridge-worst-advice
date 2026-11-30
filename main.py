# Entry program for a make.fun one-line contest.
LINE = "It's 2 a.m. and you're sad. The cake is right here and it believes in you. One slice fixes nothing, but neither did the salad."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
