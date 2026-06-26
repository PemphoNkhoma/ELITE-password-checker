import math
import string
# please add common or know passwords to enhance this script #
COMMON_PASSWORD = [
    '123456', 'password', '12345qwerty', 'qwerty', '12345', 'letmein', '111111', 'monkey', 'dragon', 'trustno1', 'master', 'hello', '000000', 'admin'
]

def calculate_entropy(password: str) -> float:
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)
    if any(c.isspace() for c in password):
        charset += 1

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)

def score_password(password: str) -> dict:
    score = 0
    length = len(password)
    entropy = calculate_entropy(password)

    # Rule-base scoring #
    if length >= 8:
        score += 20
    if length >= 12:
        score += 10
    if any(c.islower() for c in password):
        score += 10
    if any(c.isupper() for c in password):
        score += 10
    if any(c.isdigit() for c in password):
        score += 10
    if any(c in string.punctuation for c in password):
        score += 10
    if entropy >= 50:
        score += 20

    if password.lower() in COMMON_PASSWORD:
        score += max(0, score-40)

    strength = ""
    if score < 40:
        strength = "low"
    elif score < 60:
        strength = "medium"
    elif score < 80:
        strength = "high"
    else:
        strength = "very high"

    return{
        "password": password,
        "length": length,
        "strength": strength,
        "score": score,
        "entropy": entropy,
    }

def main():
    print('Elite password strength checker')
    password = input('Enter password to check: ')

    result = score_password(password)
    print('\n--- Password Analysing---')
    print(f"Length: {result['length']}")
    print(f"Entropy: {result['entropy']} bits")
    print(f"Score: {result['score']} / 100")
    print(f"Strength: {result['strength']}")

if __name__ == '__main__':
    main()


