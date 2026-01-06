import random
word_bank = ["firetruck", "sandwhich", "pokemon", "lego", "avengers"]

word = random.choice(word_bank)

guessedWord = ["_"] * len(word)
attempts = 10

while 0 < attempts:
  print('\nCurrent word: ' + ' '.join(guessedWord))

  guess = input("Guess a letter: ").lower()

  if guess in word:
    for i in range(len(word)):
      if word[i] == guess:
        guessedWord[i] = guess
    print("Great guess!")

  else:
    attempts -= 1
    print('Wrong guess! Attempts left: ' + str(attempts))

  if "_" not in guessedWord:
    print("\nCongratulations you have guessed the word " + word)

if attempts == 0 and "_" in guessedWord:
  print('\nYou\'ve run out of attempts! The word was: ' + word)

