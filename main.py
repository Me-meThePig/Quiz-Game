questions = ['What is 144 divided by 12?', 'What is 20 precent of 40?', 'What is 60 mod 15?']
options = [['(a) 2', '(b) 6', '(c) 12'],
           ['(a) 8', '(b) 10', '(c) 4'],
           ['(a) 0', '(b) 3', '(c) 5']]
answers = ['c', 'a', 'a']

correct = 0

for i in range(len(questions)):
    # print questions and options
    print(questions[i])
    for j in range(len(options)):
        print(options[i][j])
    
    # handle user guesses
    while True:
        guess = input('Type your answer (a/b/c): ')
        if guess == 'a' or guess =='b' or guess == 'c':
            if guess.lower() == answers[i]:
                print('Correct!\n')
                correct += 1
            else:
                print('Sorry, that was incorrect.\n')
            break
        else:
            print('Please enter a valid guess (a/b/c).')

print(f'The quiz is over. You got {correct}/3 questions correct!')