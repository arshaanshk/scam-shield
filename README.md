# Scam Shield

A voice-first website in Hindi and English. You say or type what a suspicious caller told you, and it gives one of three answers: looks like a scam, suspicious, or not sure. It never says "safe". It shows the reasons and speaks the advice.

Built for the India Runs on Voice hackathon (Scaler x Wispr Flow), Round 2.

## Run it

docker compose up --build

Then open http://localhost:8000 in Google Chrome. No API keys are needed.

## How it works

1. You speak (Chrome speech recognition) or type.
2. The text goes to a rules engine in backend/rules.py, which looks for known scam tricks: asking for an OTP or PIN, asking for money, fake police or CBI arrest threats, video call demands, secrecy, app install or screen share, plus softer signs like urgency, courier or KYC mentions and links.
3. The page shows the verdict and the reasons, and speaks the advice using the browser voice.
4. Buttons help if you already shared something, or want to tell family.

## What is simulated

- It cannot listen to live phone calls. The user says or types what the caller said.
- The family alert only shows a message. Nothing is sent.

## Results on my test set

50 sentences in Hindi, Hinglish and English: 20 scams, 10 suspicious, 20 genuine messages. The sentences were drafted with AI assistance and reviewed by me. File: examples.csv. Run: python measure.py.

- First run, before any tuning: 39 of 50 correct, 8 missed scams, 0 false alarms.
- After adding a few words to the word lists: 44 of 50 correct, 5 missed scams, 0 false alarms.

The second result is optimistic, because I adjusted the word lists using these same examples. The set has only 20 genuine messages, so zero false alarms here does not prove genuine messages are rarely flagged.

There are also 11 automated tests (python -m pytest).

## Known limits

- The rules only know the words in their lists. They can miss scams and can flag genuine messages.
- Missed on my test set: a "code on your phone" request without the word OTP, a fake refund link with no direct request, work-from-home fee scams, a vague lottery message, and an electricity threat that is rated only "suspicious".
- Chrome speech recognition sends audio to an online service. Accuracy depends on the voice and microphone, and I have not measured it.
- Spoken advice depends on the voices installed on the device.
- Only Hindi and English are supported in the page.

## Built with AI assistance

## Built with AI assistance

I built this project with AI assistance (Claude). The AI drafted much of the code and the page, and I worked through it step by step. I set up the repository and Docker, adapted a practice example into my own first version of the OTP check in backend/rules.py, edited the word lists, ran the tests, and measured the results on the test set. I reviewed the code and understand how it works.