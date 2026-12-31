ALL = []
def R(id, cat, art, ar, en, time, serves, diff, ing, steps, tags=(), tip=None):
    ALL.append({"id": id, "cat": cat, "art": art, "t": {"ar": ar, "en": en}, "time": time, "serves": serves, "diff": diff,
                "ing": [list(i) for i in ing], "steps": [list(s) if len(s) == 3 and s[2] else [s[0], s[1]] for s in steps],
                "tags": list(tags), **({"tip": {"ar": tip[0], "en": tip[1]}} if tip else {})})
def S(ar, en, timer=None):
    return (ar, en, timer)
null = None
