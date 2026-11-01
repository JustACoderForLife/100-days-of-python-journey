import pandas

dataframe = pandas.read_csv("nato_phonetic_alphabet.csv")
alphabet_dict = {row.letter: row.code for (index, row) in dataframe.iterrows()}


def encode():
    user_word = input("Enter your word: ").upper()
    try:
        coded_list = [alphabet_dict[letter] for letter in user_word]
    except KeyError:
        print("Hey, we only accept letters in the 26 lettered alphabet.")
        encode()
    else:
        print(coded_list)


encode()
