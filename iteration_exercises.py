# iteration_exercises.py
# Python Iteration Practice – Tasks 1–20

#TASK 1 – BASIC WHILE LOOP
def task1_basic_while():
    i = 1
    while i <= 10:
        print(i)
        i += 1

#TASK 2 – COUNTDOWN WHILE LOOP
def task2_countdown():
    count = 10
    while count >= 0:
        print(count)
        count -= 1
    print("Blast off!")

#TASK 3 – WHILE LOOP USER INPUT SUM
def task3_while_sum():
    # simulated user input
    numbers_to_enter = [5, 3, 7, 0]  # 0 means stop
    index = 0
    total = 0

    while True:
        number = numbers_to_enter[index]
        index += 1

        if number == 0:
            break
        total += number

    print("Sum of numbers (excluding zero):", total)

#TASK 4 – WHILE LOOP PASSWORD CHECK
def task4_password_check():
    correct_password = "python123"
    attempts = ["wrong", "1234", "python123"]
    idx = 0

    while True:
        attempt = attempts[idx]
        idx += 1

        if attempt == correct_password:
            print("Access granted")
            break
        else:
            print("Wrong password, try again")

#TASK 5 – BASIC FOR LOOP
def task5_basic_for():
    fruits = ["apple", "banana", "cherry", "orange"]
    for fruit in fruits:
        print(fruit)

#TASK 6 – FOR LOOP WITH RANGE
def task6_for_range_even():
    for n in range(2, 21, 2):
        print(n)

#TASK 7 – STRING ITERATION
def task7_string_iteration():
    text = "Python"
    for ch in text:
        print(ch)

#TASK 8 – LOOP + IF CONDITION
def task8_loop_if_condition():
    numbers = [3, 10, 6, 15, 2, 9]
    for n in numbers:
        if n > 5:
            print(n)

#TASK 9 – TOTAL WITH LOOP
def task9_total_with_loop():
    numbers = [5, 12, 18, 3, 9]
    total = 0
    for n in numbers:
        total += n
    print("Total:", total)

#TASK 10 – PRINT A 3×3 SQUARE
def task10_print_square():
    # 3x3
    for _ in range(3):
        line = ""
        for _ in range(3):
            line += "*"
        print(line)

#TASK 11 – LOOP WITH BREAK
def task11_loop_with_break():
    # simulated input list
    entries = [5, 3, 0, -2]
    idx = 0

    while True:
        number = entries[idx]
        idx += 1

        if number < 0:
            print("Stopped")
            break
        else:
            print("Read:", number)

#TASK 12 – LOOP WITH CONTINUE
def task12_loop_with_continue():
    for n in range(1, 21):
        if n % 4 == 0:
            continue
        print(n)

#TASK 13 – REWRITE WHILE LOOP AS FOR LOOP
def task13_rewrite_while_as_for():
    for i in range(1, 6):
        print(i)

#TASK 14 – MENU WITH WHILE LOOP
def task14_menu_while():
    # simulate user menu choices: 1, 2, 3
    choices = [1, 2, 3]
    idx = 0
    running = True

    while running:
        choice = choices[idx]
        idx += 1

        if choice == 1:
            print("Hello!")
        elif choice == 2:
            print("The number is 42")
        elif choice == 3:
            print("Exiting menu")
            running = False
        else:
            print("Invalid option")

#TASK 15 – FILTER NAMES
def task15_filter_names():
    students = ["Ali", "Burak", "Sofia", "Aisha", "Tom"]
    for name in students:
        if name.startswith("A"):
            print(name)

#TASK 16 – SUM + AVERAGE
def task16_sum_average():
    scores = [70, 80, 85, 90, 75]
    total = 0
    for s in scores:
        total += s
    average = total / len(scores)
    print("Total:", total)
    print("Average:", average)

#TASK 17 – COUNT LETTERS
def task17_count_letters():
    sentence = "Banana is an amazing fruit"
    count_a = 0
    for ch in sentence.lower():
        if ch == "a":
            count_a += 1
    print("Number of 'a':", count_a)

#TASK 18 – AGE FILTER
def task18_age_filter():
    ages = [12, 25, 17, 30, 18, 14]
    for age in ages:
        if age >= 18:
            print(age)

#TASK 19 – BUILD VOWEL STRING
def task19_build_vowel_string():
    word = "developer"
    vowels = "aeiou"
    result = ""
    for ch in word:
        if ch in vowels:
            result += ch
    print("Vowels string:", result)

#TASK 20 – MINI PROJECT
def task20_mini_project():
    # simulate user-entered numbers
    numbers = [10, 5, 8, 20, 7]
    highest = max(numbers)
    lowest = min(numbers)
    total = sum(numbers)
    average = total / len(numbers)
    greater_than_avg = [n for n in numbers if n > average]

    print("Numbers:", numbers)
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Sum:", total)
    print("Average:", average)
    print("Greater than average:", greater_than_avg)


# ========== CHOOSE WHICH TASK TO RUN ==========

if __name__ == "__main__":

    # task1_basic_while()
    # task2_countdown()
    # task3_while_sum()
    # task4_password_check()
    # task5_basic_for()
    # task6_for_range_even()
    # task7_string_iteration()
    # task8_loop_if_condition()
    # task9_total_with_loop()
    # task10_print_square()
    # task11_loop_with_break()
    # task12_loop_with_continue()
    # task13_rewrite_while_as_for()
    # task14_menu_while()
    # task15_filter_names()
    # task16_sum_average()
    # task17_count_letters()
    # task18_age_filter()
    # task19_build_vowel_string()
    task20_mini_project()

    pass
