# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

import pandas
data = pandas.read_csv(r"K:\2 My phython Projects\Nato Alphabat list\nato_phonetic_alphabet.csv")
a = {row.letter:row.code for(index, row) in data.iterrows()}
def generate_phonetic():
    word = input("Enter a word: ").upper()
    try:
        # This is where the KeyError will happen if a character isn't in the dict
        output_list = [a[letter] for letter in word]
    except KeyError:
        print("Sorry, only letters in the alphabet please.")
        generate_phonetic() # This lets the user try again
    else:
        print(output_list)

generate_phonetic()
