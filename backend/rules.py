import re


def has_word(word, text):
    # short English words must match as whole words,
    # so "pin" does not match inside "shopping"
    if word.isascii() and word.isalpha() and len(word) <= 4:
        return re.search(r"\b" + word + r"\b", text) is not None
    return word in text


def has_any(words, text):
    return any(has_word(w, text) for w in words)


OTP_WORDS = ["otp", "ओटीपी", "pin", "password", "cvv"]
WARNING_WORDS = ["never share", "do not share", "don't share", "dont share",
                 "kisi ko na", "share na", "share mat", "किसी को न", "किसी को नहीं"]
ASK_WORDS = ["bata do", "batao", "bataiye", "bhej do", "bhejo", "bhejiye",
             "send me", "tell me", "share kar", "बता दो", "बताओ", "बताइए", "भेज"]
MONEY_WORDS = ["paise", "पैसे", "rupaye", "रुपये", "money", "upi", "transfer"]
SEND_WORDS = ["bhej do", "bhejo", "bhejiye", "send", "de do", "दे दो", "भेज"]
AUTHORITY_WORDS = ["cbi", "police", "पुलिस", "सीबीआई", "customs", "कस्टम",
                   "court", "कोर्ट", "narcotics"]
THREAT_WORDS = ["arrest", "गिरफ्तार", "warrant", "वारंट", "drugs", "ड्रग्स", "jail", "जेल"]
VIDEO_WORDS = ["video call", "वीडियो कॉल"]
SECRET_WORDS = ["kisi ko mat", "kisi ko bhi mat", "किसी को मत", "किसी को भी मत",
                "don't tell", "dont tell", "do not tell", "tell no one"]
APP_WORDS = ["anydesk", "teamviewer", "quicksupport", "screen share",
             "screenshare", "install", "इंस्टॉल", ".apk"]

SOFT_RULES = [
    ("creates urgency", ["abhi", "अभी", "turant", "तुरंत", "aaj hi", "आज ही",
                         "aaj raat", "आज रात", "immediately", "urgent", "warna", "वरना"]),
    ("mentions a courier or parcel", ["courier", "कूरियर", "parcel", "पार्सल", "delivery", "डिलीवरी"]),
    ("mentions KYC or account blocking", ["kyc", "केवाईसी", "account band", "account block", "खाता बंद"]),
    ("mentions an electricity cut", ["bijli", "बिजली", "electricity", "connection kat", "कनेक्शन कट"]),
    ("contains a link", ["://", "www.", "bit.ly", "link", "लिंक"]),
    ("mentions a prize or easy job", ["lottery", "लॉटरी", "inaam", "इनाम", "prize", "work from home"]),
]

MESSAGES = {
    "scam": "यह स्कैम लगता है। फ़ोन काट दीजिए। कोई OTP या पैसे मत भेजिए, कोई ऐप इंस्टॉल मत कीजिए। चिंता हो तो खुद आधिकारिक नंबर पर कॉल कीजिए।",
    "suspicious": "यह संदिग्ध लगता है। कोई लिंक न खोलें, कुछ शेयर न करें। खुद आधिकारिक नंबर पर कॉल करके पूछिए।",
    "unsure": "पक्का पता नहीं चल रहा। कुछ भी बताने या भेजने से पहले खुद आधिकारिक नंबर पर कॉल करके पूछिए।",
}


def check(text):
    n = text.lower()
    reasons = []
    good_signs = []
    strong = 0
    soft = 0

    warned = has_any(WARNING_WORDS, n)

    if has_any(OTP_WORDS, n) and warned:
        good_signs.append("it warns you not to share the OTP, which genuine banks do")

    if has_any(OTP_WORDS, n) and has_any(ASK_WORDS, n) and not warned:
        strong += 1
        reasons.append("asks you to give an OTP, PIN or password")

    if has_any(MONEY_WORDS, n) and has_any(SEND_WORDS, n) and not warned:
        strong += 1
        reasons.append("asks you to send money")

    if has_any(AUTHORITY_WORDS, n) and has_any(THREAT_WORDS, n):
        strong += 1
        reasons.append("claims to be police or an agency and threatens arrest")

    if has_any(AUTHORITY_WORDS, n) and has_any(VIDEO_WORDS, n):
        strong += 1
        reasons.append("wants you on a video call")

    if has_any(SECRET_WORDS, n) and not warned:
        strong += 1
        reasons.append("tells you to keep it secret")

    if has_any(APP_WORDS, n):
        strong += 1
        reasons.append("asks you to install an app or share your screen")

    for reason, words in SOFT_RULES:
        if has_any(words, n):
            soft += 1
            reasons.append(reason)

    if strong > 0:
        verdict = "scam"
    elif soft >= 2:
        verdict = "suspicious"
    else:
        verdict = "unsure"

    return {
        "verdict": verdict,
        "message": MESSAGES[verdict],
        "reasons": reasons,
        "good_signs": good_signs,
    }