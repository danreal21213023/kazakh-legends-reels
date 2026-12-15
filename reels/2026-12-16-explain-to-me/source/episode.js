// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B7-explain-to-me",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "me",    "t": 0.30, "text": "Can you explain me this? 🙏"},
      {"typing": [0.95, 1.75]},
      {"from": "other", "t": 1.80, "text": "Explain YOU? 😅 That's a big job!"}
    ]
  },
  "wrong":  {"text": "Can you explain me this?", "strike": "me", "point": "me"},
  "why": [
    {"t": 6.0,  "text": "the person needs TO",     "style": "red"},
    {"t": 7.8,  "text": "explain + it + TO + me",  "style": "red"},
    {"t": 10.2, "text": "маған = to me",           "style": "kz"}
  ],
  "right": {"text": "Can you explain this to me?", "em": "to me"},
  "puzzle": {"t": 15.3, "y": 950},
  "examples": [
    {"t": 19.8, "text": "She explained the plan to me very carefully.", "sub": "the plan + to me"},
    {"t": 22.2, "text": "I'll explain to you why I like it.",          "sub": "to you + why…"}
  ],
  "note": {"t": 24.0, "text": "not: I'll explain you why"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) Please explain me the homework.", "b": "B) Please explain the homework to me."},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
