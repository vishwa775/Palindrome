import sys
if len(sys.argv) != 2:
    print("Usage: python palindrome.py <string>")
    sys.exit()

text = sys.argv[1]
cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
if cleaned == cleaned[::-1]:
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is NOT a palindrome")
