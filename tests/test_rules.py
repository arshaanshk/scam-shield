from backend.rules import check


def test_otp_request_is_scam():
    assert check("abhi OTP bata do")["verdict"] == "scam"


def test_hindi_otp_request_is_scam():
    assert check("आपका ओटीपी बताइए")["verdict"] == "scam"


def test_bank_warning_is_not_scam():
    result = check("Your OTP is 4821. Never share this OTP with anyone.")
    assert result["verdict"] == "unsure"
    assert result["good_signs"]


def test_shopping_does_not_match_pin():
    assert check("I went shopping today")["verdict"] == "unsure"


def test_cbi_arrest_call_is_scam():
    text = "कोई CBI से बोल रहा है, कह रहा है मेरे नाम पर पार्सल में ड्रग्स मिले हैं, अभी वीडियो कॉल पर आओ और किसी को मत बताना"
    assert check(text)["verdict"] == "scam"


def test_courier_link_is_suspicious():
    text = "Courier ka message aaya hai, parcel atka hai, is link par click karo, parcel aaj hi deliver hoga"
    assert check(text)["verdict"] == "suspicious"


def test_hello_is_unsure():
    assert check("Hello, how are you")["verdict"] == "unsure"


def test_marathi_otp_request_is_scam():
    assert check("तुमचा ओटीपी सांगा")["verdict"] == "scam"


def test_marathi_police_arrest_is_scam():
    assert check("पोलीस बोलतोय, तुमच्यावर अटक वॉरंट आहे")["verdict"] == "scam"


def test_marathi_genuine_otp_message_is_unsure():
    text = "तुमचा ओटीपी 4821 आहे. हा ओटीपी कोणालाही सांगू नका."
    assert check(text)["verdict"] == "unsure"

def test_marathi_account_threat_shows_both_reasons():
    result = check("बँकेतून बोलतोय, तुमचा ओटीपी सांगा नाहीतर खाते बंद होईल")
    assert "otp" in result["codes"]
    assert "kyc" in result["codes"]