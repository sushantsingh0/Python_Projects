questions= [
  ["1. What is the capital of India?", "A) Mumbai", "B) New Delhi", "C) Kolkata", "D) Chennai", 2],
  ["2. Which animal is known as the King of the Jungle?", "A) Tiger", "B) Elephant", "C) Lion", "D) Leopard", 3],
  ["3. How many days are there in a week?", "A) 5", "B) 6", "C) 7", "D) 8", 3],
  ["4. Which color is made by mixing red and white?", "A) Purple", "B) Pink", "C) Orange", "D) Brown", 2],
  ["5. Who wrote the Indian national anthem?", "A) Bankim Chandra Chatterjee", "B) Rabindranath Tagore", "C) Sarojini Naidu", "D) Subhash Chandra Bose", 2],
  ["6. Which planet is known as the Red Planet?", "A) Venus", "B) Jupiter", "C) Mars", "D) Saturn", 3],
  ["7. What is the chemical symbol for Gold?", "A) Gd", "B) Au", "C) Ag", "D) Go", 2],
  ["8. Which sport uses the term Love for zero score?", "A) Cricket", "B) Football", "C) Tennis", "D) Hockey", 3],
]

prize = [10, 20, 30, 60, 100, 200, 500, 1000, 10000, 50000, 100000, 250000, 500000, 1000000, 5000000]

i=0
sum=0
for question in questions :
    print (question [0])
    print(f"{question[1]}")
    print(f"{question[2]}")
    print(f"{question[3]}")
    print(f"{question[4]}")

    '''
    
    checking whether the answer is correct or not

    '''

    a= int (input ("Enter your answer:- 1 for a, 2 for b, 3 for c, 4 for d:- "))
    if (question [5]==a):
        print ("Correct! You Choosed The Correct Answer")
    else:
        print ("Incorrect! You choosed Wrong Answer")
        print ("!!! You are a fool !!!\n")
        break 
    print (f"You Won {prize [i]}")
    i=i+1