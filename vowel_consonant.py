ch=input("enter a character:")
if len(ch)==1 and ch.isalpha():
   if ch.lower() in "aeiou":
      print("vowel")
else:
    print("consonant")