# Password strength checker: password kitna strong hai, ye check karta hai
password = input("Password likho: ")

# Har achhi condition par 1 point milega
score = 0
if len(password) >= 8:          # kam se kam 8 character
    score += 1
if any(ch.isdigit() for ch in password):   # ek number hona chahiye
    score += 1
if any(ch.isupper() for ch in password):   # ek bada letter hona chahiye
    score += 1

# Total score se result decide hoga
if score == 3:
    print("Strong password")
elif score == 2:
    print("Medium password")
else:
    print("Weak password")
