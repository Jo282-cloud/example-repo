sentence = "The!quick!brown!fox!jumps!over!the!lazy!dog" # This is a string

rep_sentence = sentence.replace("!", " ") # This will replace the esclamation mark with a space to ake the sentence more readable

print(rep_sentence)


# The same sentence as above will be used below

upper_sentence = sentence.upper().replace("!", " ") # Convert the sentence to uppercase and replace exclamation marks with spaces

print(upper_sentence)


# The same sentence as above will be used below but it will be in reverse

sentence = "The quick brown fox jumps over the lazy dog"

reverse = sentence[::-1] # The sentence will be in reverse using backwards indexing

print(reverse)





