// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B3-listen-to",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "me",    "t": 0.30, "text": "I listen music every evening 🎧"},
      {"typing": [0.95, 1.75]},
      {"from": "other", "t": 1.80, "text": "You listen TO music? Me too! 😄"}
    ]
  },
  "wrong":  {"text": "I listen music.", "strike": "", "point": "", "gapAt": 8, "gapW": 120},
  "why": [
    {"t": 6.0,  "text": "listen + TO + something",   "style": "red"},
    {"t": 7.8,  "text": "no object? Just: Listen!",   "style": "red"},
    {"t": 10.2, "text": "тыңдау → listen TO",       "style": "kz"}
  ],
  "right": {"text": "I listen to music.", "em": "to"},
  "phones": {"t": 15.6, "x": -250, "y": 830},
  "examples": [
    {"t": 19.8, "text": "Listen to me, please!",            "sub": "TO + a person"},
    {"t": 22.2, "text": "We listen to the radio in the car.", "sub": "TO + a thing"}
  ],
  "note": {"t": 24.0, "text": "not: Listen me!"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) Listen this song!", "b": "B) Listen to this song!"},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
