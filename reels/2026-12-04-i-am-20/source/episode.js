// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B4-i-am-20",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "me",    "t": 0.30, "text": "I have 20 years today! 🎂"},
      {"typing": [0.95, 1.75]},
      {"from": "other", "t": 1.80, "text": "20 years of what? 😄 Happy birthday!"}
    ]
  },
  "wrong":  {"text": "I have 20 years.", "strike": "have", "point": "have"},
  "why": [
    {"t": 6.0,  "text": "age → BE + number",              "style": "red"},
    {"t": 7.8,  "text": "How old are you? → I'm 20.",     "style": "red"},
    {"t": 10.2, "text": "I'm 20 = I'm 20 years old",      "style": "kz"}
  ],
  "right": {"text": "I am 20.", "em": "am"},
  "cake": {"t": 15.6, "x": -235, "y": 985, "label": "happy 20th!"},
  "examples": [
    {"t": 19.8, "text": "How old are you? — I'm 18.",       "sub": "ask and answer with BE"},
    {"t": 22.2, "text": "My sister is five years old.",     "sub": "BE + age + years old"}
  ],
  "note": {"t": 24.0, "text": "not: She has five years!"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) My dad has 45 years.", "b": "B) My dad is 45."},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
