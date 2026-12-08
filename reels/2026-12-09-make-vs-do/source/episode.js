// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B5-make-vs-do",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "me",    "t": 0.30, "text": "Help! I did 3 mistakes in my test 😭"},
      {"typing": [0.95, 1.75]},
      {"from": "other", "t": 1.80, "text": "You DID them? Like homework? 😅"}
    ]
  },
  "wrong":  {"text": "I did 3 mistakes.", "strike": "did", "point": "did"},
  "why": [
    {"t": 6.0,  "text": "make = create",           "style": "red"},
    {"t": 7.8,  "text": "do = a task / activity",  "style": "red"},
    {"t": 10.2, "text": "so: make a mistake",      "style": "kz"}
  ],
  "right": {"text": "I made 3 mistakes.", "em": "made"},
  "sort": {"t": 15.3, "y": 920,
    "chips": [["make","a mistake"],["do","homework"],["make","a cake"],["do","the dishes"],["make","breakfast"],["do","the shopping"]]},
  "examples": [
    {"t": 19.8, "text": "Don't worry, we all make mistakes.", "sub": "make + mistakes"},
    {"t": 22.2, "text": "I do my homework after school.",     "sub": "do + homework"}
  ],
  "note": {"t": 24.0, "text": "not: I make my homework!"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) I did a decision.", "b": "B) I made a decision."},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
