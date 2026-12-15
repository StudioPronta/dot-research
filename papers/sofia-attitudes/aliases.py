import re
import unicodedata

alphabet = dict(zip("абвгдежзийклмнопрстуфхцчшщъьюя", "a b v g d e zh z i y k l m n o p r s t u f h ts ch sh sht a y yu ya".split()))

def alias(label):
    if label == "NONE":
        return label
    value = unicodedata.normalize("NFC", label.casefold())
    value = re.sub(r"\s*\([^()]*\)$", "", value)
    value = "".join(alphabet.get(c, c) for c in value)
    value = re.sub(r"['’]s\b", "", value)
    value = re.sub(r"[^a-z0-9]+", " ", value).strip()
    value = re.sub(r"^(restaurant|restorant) ", "", value)
    value = re.sub(r"( (v |in )?sofi[ya]a?| restaurant| restorant)+$", "", value)
    value = value.replace("hadji", "hadzhi").replace("shtastliveca", "shtastlivetsa")
    value = value.replace("kushti", "kashti")
    return value or label.casefold()
