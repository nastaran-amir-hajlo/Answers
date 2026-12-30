def main():
    try:
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("Study Python\n")
            file.write("Complete the computer workshop exercises\n")
            file.write("Review file handling\n")

        with open("notes.txt", "r", encoding="utf-8") as file:
            line_number = 1
            while True:
                line = file.readline()
                if line == "":
                    break
                print(f"{line_number}: {line.rstrip()}")
                line_number += 1

    except OSError as error:
        print("A file error occurred:", error)

if __name__ == "__main__":
    main()
