def check(text):
    n = text.lower()
    otp_words = ["otp", "ओटीपी", "pin", "password"]
    warning_words = ["never share", "do not share"]

    reasons = []
    verdict = "unsure"

    asks_for_otp = any(w in n for w in otp_words)
    has_warning = any(w in n for w in warning_words)

    if asks_for_otp and not has_warning:
        verdict = "scam"
        reasons.append("asks you to give an OTP, PIN or password")

    return {"verdict": verdict, "reasons": reasons}


print(check("abhi OTP bata do"))
print(check("Your OTP is 4821. Never share this OTP with anyone."))
print(check("Hello, how are you"))