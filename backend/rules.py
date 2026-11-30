import re


def has_word(word, text):
    # short English words must match as whole words,
    # so "pin" does not match inside "shopping"
    if word.isascii() and word.isalpha() and len(word) <= 4:
        return re.search(r"\b" + word + r"\b", text) is not None
    return word in text


def has_any(words, text):
    return any(has_word(w, text) for w in words)


OTP_WORDS = ["otp", "ओटीपी", "pin", "पिन", "password", "पासवर्ड", "cvv"]
WARNING_WORDS = ["never share", "do not share", "don't share", "dont share",
                 "share na", "share mat", "शेयर न", "शेयर मत", "साझा न",
                 "शेअर करू नका", "शेयर करू नका"]
ASK_WORDS = ["bata do", "batao", "bataiye", "bhej do", "bhejo", "bhejiye",
             "send me", "tell me", "share kar", "बता दो", "बताओ", "बताइए",
             "भेज", "सांगा", "द्या", "bata dijiye", "give me", "bata dena", "बता दीजिए"]
MONEY_WORDS = ["paise", "पैसे", "rupaye", "रुपये", "money", "upi", "transfer", "रक्कम"]
SEND_WORDS = ["bhej do", "bhejo", "bhejiye", "send", "de do", "दे दो", "भेज", "पाठवा", "bhej dijiye", "भेजनी"]
AUTHORITY_WORDS = ["cbi", "police", "पुलिस", "सीबीआई", "customs", "कस्टम",
                   "court", "कोर्ट", "narcotics", "पोलीस", "सीबीआय", "न्यायालय",
                   "crime branch", "क्राइम ब्रांच"]
THREAT_WORDS = ["arrest", "गिरफ्तार", "warrant", "वारंट", "drugs", "ड्रग्स",
                "jail", "जेल", "अटक", "वॉरंट", "ड्रग्ज", "तुरुंग"]
VIDEO_WORDS = ["video call", "वीडियो कॉल", "व्हिडिओ कॉल", "व्हिडीओ कॉल"]
SECRET_WORDS = ["kisi ko mat", "kisi ko bhi mat", "किसी को मत", "किसी को भी मत",
                "don't tell", "dont tell", "do not tell", "tell no one",
                "कोणालाही सांगू नका", "कोणाला सांगू नका", "कुणालाही सांगू नका", "कुणाला सांगू नका"]
APP_WORDS = ["anydesk", "teamviewer", "quicksupport", "screen share",
             "screenshare", "install", "इंस्टॉल", "इन्स्टॉल", ".apk"]

SOFT_RULES = [
    ("urgency", "creates urgency",
     ["abhi", "अभी", "turant", "तुरंत", "aaj hi", "आज ही", "aaj raat", "आज रात",
      "immediately", "urgent", "warna", "वरना", "लगेच", "आत्ताच", "त्वरित"]),
    ("courier", "mentions a courier or parcel",
     ["courier", "कूरियर", "कुरिअर", "कुरियर", "parcel", "पार्सल", "delivery", "डिलीवरी"]),
    ("kyc", "mentions KYC or account blocking",
     ["kyc", "केवाईसी", "केवायसी", "account band", "account block", "खाता बंद", "खाते बंद"]),
    ("electricity", "mentions an electricity cut",
     ["bijli", "बिजली", "electricity", "connection kat", "कनेक्शन कट", "वीज"]),
    ("link", "contains a link", ["://", "www.", "bit.ly", "link", "लिंक"]),
    ("prize", "mentions a prize or easy job",
     ["lottery", "लॉटरी", "inaam", "इनाम", "prize", "work from home", "बक्षीस"]),
]

MESSAGES = {
    "scam": "यह स्कैम लगता है। फ़ोन काट दीजिए। कोई OTP या पैसे मत भेजिए, कोई ऐप इंस्टॉल मत कीजिए। चिंता हो तो खुद आधिकारिक नंबर पर कॉल कीजिए।",
    "suspicious": "यह संदिग्ध लगता है। कोई लिंक न खोलें, कुछ शेयर न करें। खुद आधिकारिक नंबर पर कॉल करके पूछिए।",
    "unsure": "पक्का पता नहीं चल रहा। कुछ भी बताने या भेजने से पहले खुद आधिकारिक नंबर पर कॉल करके पूछिए।",
}


def check(text):
    n = text.lower()

    has_otp = has_any(OTP_WORDS, n)
    warned = has_any(WARNING_WORDS, n)

    good_codes = []
    good_signs = []
    if has_otp and warned:
        good_codes.append("otp_warning")
        good_signs.append("it warns you not to share the OTP, which genuine banks do")

    strong_hits = []
    if has_otp and has_any(ASK_WORDS, n) and not warned:
        strong_hits.append(("otp", "asks you to give an OTP, PIN or password"))
    if has_any(MONEY_WORDS, n) and has_any(SEND_WORDS, n) and not warned:
        strong_hits.append(("money", "asks you to send money"))
    if has_any(AUTHORITY_WORDS, n) and has_any(THREAT_WORDS, n):
        strong_hits.append(("authority", "claims to be police or an agency and threatens arrest"))
    if has_any(AUTHORITY_WORDS, n) and has_any(VIDEO_WORDS, n):
        strong_hits.append(("video", "wants you on a video call"))
    if has_any(SECRET_WORDS, n) and not has_otp:
        strong_hits.append(("secret", "tells you to keep it secret"))
    if has_any(APP_WORDS, n):
        strong_hits.append(("app", "asks you to install an app or share your screen"))

    soft_hits = []
    for code, reason, words in SOFT_RULES:
        if has_any(words, n):
            soft_hits.append((code, reason))

    if len(strong_hits) > 0:
        verdict = "scam"
    elif len(soft_hits) >= 2:
        verdict = "suspicious"
    else:
        verdict = "unsure"

    all_hits = strong_hits + soft_hits
    return {
        "verdict": verdict,
        "message": MESSAGES[verdict],
        "codes": [code for code, reason in all_hits],
        "reasons": [reason for code, reason in all_hits],
        "good_codes": good_codes,
        "good_signs": good_signs,
    }