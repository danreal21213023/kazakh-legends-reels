// Episode data for the "English, explained" template (Chat → Notebook).
// Times are seconds. The template's scene timing is fixed; only texts change per episode.
window.EP = {
  "id": "B8-since-vs-for",
  "dur": 36.6,
  "chat": {
    "title": "Tom",
    "msgs": [
      {"from": "other", "t": 0.00, "text": "How long have you lived in Almaty?"},
      {"from": "me",    "t": 0.45, "text": "I've lived here since 3 years 😊"},
      {"typing": [1.05, 1.75]},
      {"from": "other", "t": 1.80, "text": "Since… the year 3? 😅 That's old!"}
    ]
  },
  "wrong":  {"text": "I've lived here since 3 years.", "strike": "since", "point": "3 years"},
  "why": [
    {"t": 6.0,  "text": "3 years = how long → FOR",  "style": "red"},
    {"t": 7.8,  "text": "since + a START: 2023, May", "style": "red"},
    {"t": 10.2, "text": "for 3 years = since 2023",   "style": "kz"}
  ],
  "right": {"text": "I've lived here for 3 years.", "em": "for 3 years"},
  "timeline": {"t": 15.3, "y": 1000},
  "examples": [
    {"t": 19.8, "text": "She has lived here for over 30 years.", "sub": "for + how long"},
    {"t": 22.2, "text": "I haven't seen Tom since Monday.",        "sub": "since + the start"}
  ],
  "note": {"t": 24.0, "text": "not: since six months"},
  "quiz": {"q": "Quiz time! 🤔 Which is right?", "a": "A) I've had this phone for two years.", "b": "B) I've had this phone since two years."},
  "end":  {"title": "English, explained", "kz": "Ағылшын тілі — қарапайым", "cta": "Save it"}
};
