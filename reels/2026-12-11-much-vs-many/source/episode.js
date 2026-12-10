// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B6-much-vs-many",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "me",    "t": 0.30, "text": "I don't have many money 😭"},
      {"typing": [0.95, 1.75]},
      {"from": "other", "t": 1.80, "text": "Many money? One money, two money…? 😅"}
    ]
  },
  "wrong":  {"text": "I don't have many money.", "strike": "many", "point": "money"},
  "why": [
    {"t": 6.0,  "text": "money = you can't count it", "style": "red"},
    {"t": 7.8,  "text": "can't count → much",         "style": "red"},
    {"t": 10.2, "text": "can count → many",           "style": "kz"}
  ],
  "right": {"text": "I don't have much money.", "em": "much"},
  "count": {"t": 15.3, "y": 1000,
    "left":  {"q": "How many coins?", "n": 3},
    "right": {"q": "How much money?"}},
  "examples": [
    {"t": 19.8, "text": "We don't have much water.",               "sub": "much + water"},
    {"t": 22.2, "text": "Were there many people at the concert?", "sub": "many + people"}
  ],
  "note": {"t": 24.0, "text": "(+) I have a lot of money", "mark": "tick"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) Do you have many free time?", "b": "B) Do you have much free time?"},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
