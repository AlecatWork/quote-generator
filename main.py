

import random

# list of quotes
quotes = [
    ("Being alone is better than being with the wrong person.", "L lawliet"),
    ("As long as I'm alive, I have infinite chances", "Monkey D Luffy"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("In the middle of difficulty lies opportunity.", "Albert Einstein"),
    ("Life isn’t about finding yourself. Life is about creating yourself.", "George Bernard Shaw"),
    ("The unexamined life is not worth living.", "Socrates"),
    ("Stay hungry, stay foolish." ,"Steve Jobs"),
    ("Everything you’ve ever wanted is sitting on the other side of fear.", "George Addair"), 
    ("Do what you feel in your heart to be right — for you’ll be criticized anyway.", "Eleanor Roosevelt")
]

quote, author =random.choice(quotes)

print("-"*40)
print(f"{"Quote of the day!":^40}")
print("-"*40)

print(f"'{quote:<10}' \n- {author}")
print("-"*40)