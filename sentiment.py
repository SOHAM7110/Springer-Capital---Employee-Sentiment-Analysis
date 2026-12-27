"""Text cleaning and VADER-based sentiment labelling."""
import re, quopri
import numpy as np
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

_an = SentimentIntensityAnalyzer()

_NEUTRALISE = ["please","thanks","thank","energy","interest","share","shares","security","credit","gas","original","forward","attached","risk","risks","leave","alert"]
for w in _NEUTRALISE:
    if w not in ("thanks","thank"):
        _an.lexicon.pop(w, None)

def clean(subject, body):
    """Decode mail artefacts and drop quoted/forwarded history, so only the sender's words are scored."""
    t = str(body)
    if "=20" in t or "=\n" in t:
        t = quopri.decodestring(t.encode("utf-8", "ignore")).decode("utf-8", "ignore")
    t = re.split(r"-{3,}\s*(?:Original Message|Forwarded)|\n\s*From:\s|\n[^\n]{0,80}\son \d{2}/\d{2}/\d{4} \d{2}:\d{2}", t)[0]
    t = re.sub(r"https?://\S+|\S+@\S+", " ", t)
    t = re.split(r"The information transmitted is intended|Attachments are virus free|\*{8,}|This e-mail is the property of", t)[0]
    t = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith(">"))
    s = "" if subject == "(No Subject)" else re.sub(r"^(?:(?:RE|FW|FWD):\s*)+", "", str(subject), flags=re.I)
    return re.sub(r"\s+", " ", f"{s}. {t}").strip(" .")

def score(text):
    """Mean VADER compound over sentences (whole-mail compound saturates on long mails)."""
    sents = [x for x in re.split(r"(?<=[.!?])\s+", text) if re.search("[A-Za-z]", x)]
    return float(np.mean([_an.polarity_scores(x)["compound"] for x in sents])) if sents else 0.0

def label(s, t=0.05):
    return "Positive" if s >= t else "Negative" if s <= -t else "Neutral"
