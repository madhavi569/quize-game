def quiz():
    print("Welcome to the Quiz Game..!")
    score=0
    answer=input("1.Which planet is known as the red planet?\n(a) Earth\n(b) Venus\n(c) Mars\n(d) Jupiter\nYour answer: ").lower()
    if answer=="c" or answer=="mars":
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer is Mars.")
    answer=input("2.Who wrote the national anthem of India?\n(a) Rabindranath Tagore\n(b) Mahatma Gandi\n(c) Jawaharlal Nehru\n(d) Subhash Chandra Bose\nYour answer:").lower()
    if answer=="a" or answer=="rabindranath tagore":
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer is Rabindranath Tagore.")
    answer=input("3.Which language is primarily used for Android app development?\n(a) Java\n(b) Pyhton\n(c) c#\n(d) Swift\nYour answer:").lower()
    if answer=="a" or answer=="java":
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer Java.")
    answer=input("4.What does CPU stand for?\n(a) Central Process Unit\n(b) Control Processing Unit\n(c) Central Processing Unit\n(d) Computer Personal Unit\nYour answer:").lower()
    if answer=="b" or answer=="control processing unit":
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer is Control Processing Unit .")
    answer=input("5.Which is largest ocean in the world?\n(a) Atlantic Ocean\n(b) Indain Ocean\n(c) Arctic Ocean\n(d) Pacific Ocean\nYour answer:").lower()
    if answer=="d" or answer=="pacific ocean":
        print("Correct!")
        score+=1
    else:
        print("Wrong! The correct answer Pacific Ocean.")
    print(f"\nYour Score: {score}/5")
quiz()