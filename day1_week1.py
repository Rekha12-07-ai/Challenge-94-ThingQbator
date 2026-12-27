Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

print("===== DAY 1: BASELINE ASSESSMENT =====")

name = input("Enter your name: ")
score = 0

questions = [
    ("What is the brain of a computer?",
     ["A. Monitor", "B. CPU", "C. Keyboard", "D. Mouse"], "B"),

    ("Which of these is an operating system?",
     ["A. Windows", "B. Google", "C. Python", "D. HTML"], "A"),

    ("What does RAM stand for?",
     ["A. Read Access Memory", "B. Random Access Memory",
...       "C. Run All Memory", "D. Rapid Action Memory"], "B"),
... 
...     ("Which is a strong password practice?",
...      ["A. Use your name", "B. Share passwords",
...       "C. Use a unique complex password", "D. Use 123456"], "C"),
... 
...     ("What should you do with a suspicious email link?",
...      ["A. Click immediately", "B. Forward it",
...       "C. Ignore or report it", "D. Share your password"], "C"),
... 
...     ("Which device is used to store data permanently?",
...      ["A. RAM", "B. SSD", "C. Cache", "D. Register"], "B"),
... 
...     ("What is phishing?",
...      ["A. A computer game", "B. An online fraud technique",
...       "C. A programming language", "D. A storage device"], "B")
... ]
... 
... for question, options, answer in questions:
...     print("\n" + question)
... 
...     for option in options:
...         print(option)
... 
...     choice = input("Your answer (A/B/C/D): ").upper()
... 
...     if choice == answer:
...         print("Correct!")
...         score += 1
...     else:
...         print("Incorrect!")
... 
... print("\n===== BASELINE RESULTS =====")
... print("Student:", name)
... print("Total Questions:", len(questions))
... print("Correct Answers:", score)
... print("Percentage:", round(score / len(questions) * 100, 2), "%")
... 
... print("Day 1 assessment completed!")
