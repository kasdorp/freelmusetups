"""iRacing setup library: car catalog, folder scanner and setup-name reader.

Unlike a .svm, an iRacing .sto file is encrypted and says nothing about the
car or the track, so everything the menus show comes from where the file lies:

    setups_iracing/<Category>/<iRacing car folder>/<Track>/<When>/<Author>/file.sto
    setups_iracing/GT3/ferrari296gt3/Spa/2026 S4 W08/HYMO/HYMO_GTS_..._ER.sto

<iRacing car folder> is the exact name iRacing uses in Documents\\iRacing\\setups.
<When> is either a season week ("2026 S4 W08") or a special event
("2026 Daytona 24"). A folder or file starting with "_" is skipped.

Adding setups needs no code: new folders show up by themselves after /reload
or a restart. A new car only needs a line in CARS to get a pretty name.
"""
from __future__ import annotations

import hashlib
import os
import re
import time
from dataclasses import dataclass, field
from pathlib import Path

from config import BASE_DIR
from i18n import t

IRACING_DIR: Path = Path(os.getenv("IRACING_DIR", BASE_DIR / "setups_iracing"))
CACHE_TTL = 600  # tens of thousands of files: no need to walk them every 15 s

# category folder -> (emoji, EN name, RU name); menu order
CATEGORIES: dict[str, tuple[str, str, str]] = {
    "GT3": ("🏁", "GT3", "GT3"),
    "GTP": ("🚀", "GTP (Hypercars)", "GTP (гиперкары)"),
    "GT4": ("🏎", "GT4", "GT4"),
    "GTE": ("🔥", "GTE", "GTE"),
    "LMP": ("🛞", "LMP2 and LMP3", "LMP2 и LMP3"),
    "Cup": ("🏆", "One-make cups (MX-5, Porsche Cup...)", "Кубковые (MX-5, Porsche Cup...)"),
    "TCR": ("🚙", "TCR touring cars", "Туринг TCR"),
    "Formula": ("⚡", "Formula", "Формулы"),
    "NASCAR": ("🇺🇸", "NASCAR", "NASCAR"),
    "Supercars": ("🦘", "Australian Supercars", "Australian Supercars"),
    "Classic": ("🏺", "Legends (old GT1, GT2)", "Легенды (старые GT1, GT2)"),
}

# iRacing car folder -> (display name, category)
CARS: dict[str, tuple[str, str]] = {
    "acuransxevo22gt3": ("Acura NSX GT3 Evo 22", "GT3"),
    "amvantageevogt3": ("Aston Martin Vantage GT3 Evo", "GT3"),
    "audir8lmsevo2gt3": ("Audi R8 LMS Evo II GT3", "GT3"),
    "bmwm4gt3": ("BMW M4 GT3", "GT3"),
    "chevyvettez06rgt3": ("Corvette Z06 GT3.R", "GT3"),
    "ferrari296gt3": ("Ferrari 296 GT3", "GT3"),
    "fordmustanggt3": ("Ford Mustang GT3", "GT3"),
    "lamborghinievogt3": ("Lamborghini Huracan GT3 Evo", "GT3"),
    "mclaren720sgt3": ("McLaren 720S GT3 Evo", "GT3"),
    "mercedesamgevogt3": ("Mercedes-AMG GT3", "GT3"),
    "porsche992rgt3": ("Porsche 911 GT3 R (992)", "GT3"),
    "acuraarx06gtp": ("Acura ARX-06", "GTP"),
    "amvalkyriegtp": ("Aston Martin Valkyrie", "GTP"),
    "bmwlmdh": ("BMW M Hybrid V8", "GTP"),
    "cadillacvseriesrgtp": ("Cadillac V-Series.R", "GTP"),
    "ferrari499p": ("Ferrari 499P", "GTP"),
    "porsche963gtp": ("Porsche 963", "GTP"),
    "amvantagegt4": ("Aston Martin Vantage GT4", "GT4"),
    "bmwm4evogt4": ("BMW M4 GT4 Evo", "GT4"),
    "fordmustanggt4": ("Ford Mustang GT4", "GT4"),
    "mclaren570sgt4": ("McLaren 570S GT4", "GT4"),
    "mercedesamggt4": ("Mercedes-AMG GT4", "GT4"),
    "porsche718gt4": ("Porsche 718 Cayman GT4", "GT4"),
    "bmwm8gte": ("BMW M8 GTE", "GTE"),
    "c8rvettegte": ("Corvette C8.R GTE", "GTE"),
    "ferrari488gte": ("Ferrari 488 GTE", "GTE"),
    "fordgt2017": ("Ford GT GTE", "GTE"),
    "porsche991rsr": ("Porsche 911 RSR", "GTE"),
    "dallarap217": ("Dallara P217 (LMP2)", "LMP"),
    "ligierjsp320": ("Ligier JS P320 (LMP3)", "LMP"),
    "mx5 mx52016": ("Mazda MX-5 Cup", "Cup"),
    "toyotagr86": ("Toyota GR86", "Cup"),
    "porsche9922cup": ("Porsche 911 Cup (992.2)", "Cup"),
    "bmwm2g87": ("BMW M2 Racing (G87)", "Cup"),
    "bmwm2csr": ("BMW M2 CS Racing", "Cup"),
    "renaultcliocup": ("Renault Clio Cup", "Cup"),
    "caterham caterham420r": ("Caterham Seven 420R", "Cup"),
    "caterham caterhamacademy": ("Caterham Academy", "Cup"),
    "audirs3lmsgen2": ("Audi RS 3 LMS Gen 2", "TCR"),
    "audirs3lms": ("Audi RS 3 LMS", "TCR"),
    "hondacivictyper": ("Honda Civic Type R", "TCR"),
    "hyundaielantracn7": ("Hyundai Elantra N", "TCR"),
    "hyundaivelostern": ("Hyundai Veloster N", "TCR"),
    "dallaraf3": ("Dallara F3", "Formula"),
    "superformulalights324": ("Super Formula Lights", "Formula"),
    "superformulasf23 honda": ("Super Formula SF23 (Honda)", "Formula"),
    "superformulasf23 toyota": ("Super Formula SF23 (Toyota)", "Formula"),
    "dallarair18": ("Dallara IR-18 (IndyCar)", "Formula"),
    "dallarail15": ("Dallara IL-15 (Indy NXT)", "Formula"),
    "raygr22": ("Ray FF1600", "Formula"),
    "stockcars chevycamarozl12022": ("NASCAR Cup: Chevrolet Camaro", "NASCAR"),
    "stockcars fordmustang2022": ("NASCAR Cup: Ford Mustang", "NASCAR"),
    "stockcars toyotacamry2022": ("NASCAR Cup: Toyota Camry", "NASCAR"),
    "stockcars2 camaro2019": ("NASCAR Xfinity: Camaro", "NASCAR"),
    "stockcars2 mustang2019": ("NASCAR Xfinity: Mustang", "NASCAR"),
    "stockcars2 supra2019": ("NASCAR Xfinity: Supra", "NASCAR"),
    "trucks fordf150": ("NASCAR Truck: Ford F-150", "NASCAR"),
    "trucks ram2026": ("NASCAR Truck: Ram", "NASCAR"),
    "trucks silverado2019": ("NASCAR Truck: Chevrolet Silverado", "NASCAR"),
    "trucks toyotatundra2022": ("NASCAR Truck: Toyota Tundra", "NASCAR"),
    "supercars chevycamarogen3": ("Chevrolet Camaro Gen3", "Supercars"),
    "supercars fordmustanggen3": ("Ford Mustang Gen3", "Supercars"),
    "astonmartin dbr9": ("Aston Martin DBR9 (GT1)", "Classic"),
    "c6r": ("Corvette C6.R (GT1)", "Classic"),
    "fordgt": ("Ford GT (GT2)", "Classic"),
    "hpdarx01c": ("HPD ARX-01c (LMP2)", "Classic"),
}

_WEEK_RE = re.compile(r"^(\d{4}) S(\d)(?: W(\d+))?$")


# ---- reading setup names ---------------------------------------------------

@dataclass(frozen=True)
class Kind:
    session: str = ""   # "Q", "R", "E" (endurance) or ""
    safe: bool = False
    wet: bool = False
    oval: str = ""      # "loose", "tight", "balanced"


_OVAL = {"looser": "loose", "tighter": "tight", "balanced": "balanced"}
# "esikarsinta" / "kisa": Finnish for qualifying / race, GnG has a few of those
_QUALI = {"q", "preq", "qual", "quali", "qualy", "qualifying", "esikarsinta"}
_RACE = {"r", "rr", "race", "kisa"}
_ENDU = {"endu", "endurance", "end", "rend"}


def _tokens(stem: str) -> list[str]:
    return [w for w in re.split(r"[-_ .]+", stem) if w]


def _read_token(tok: str, author: str) -> tuple[str, bool, bool] | None:
    """(session, safe, wet) if the token is a session code, else None."""
    low = tok.lower()
    # a version or event glued in front: "V2Q3LAP", "24hQv2safe"
    low = re.sub(r"^(?:v\d|24h)(?=[qr])", "", low)
    if low in _QUALI:
        return "Q", False, False
    if low in _RACE:
        return "R", False, False
    if low in _ENDU or re.fullmatch(r"(?:endur?|endurance)(?:v?\d)?", low):
        return "E", False, False
    # "Qsafe", "Rwet", "safeR", "Q1Lap", "Rv2", "R1", "Q2LapWet"
    m = re.fullmatch(r"(safe|wet)?(q|rr|r|e|endu)(?:\d?laps?)?(s?safe|wet)?(?:v?\d)?(safe|wet)?", low)
    if m and (m.group(2) != "e" or author == "P1Doks"):
        mods = {m.group(1), m.group(3), m.group(4)}
        return {"q": "Q", "r": "R", "rr": "R"}.get(m.group(2), "E"), bool(mods & {"safe", "ssafe"}), "wet" in mods
    if author == "HYMO":
        # E = esports (fast), C = consistent, S = safe, W = wet; Q / R / END
        m = re.fullmatch(r"(w?)([ecs]?)(q|r|end)(?:v?\d)?", low)
        if m:
            return {"q": "Q", "r": "R"}.get(m.group(3), "E"), m.group(2) in ("c", "s"), bool(m.group(1))
    return None


def read_kind(stem: str, author: str) -> Kind:
    """What a setup is for, from its file name, in any of the makers' styles:
    HYMO "..._CQ", GO "... R Safe" / "... S R", GnG "...-Q-Safe-WET",
    P1Doks "..._Rsafe_26S4W1"."""
    toks = _tokens(stem)
    low = [w.lower() for w in toks]
    session, safe, wet, oval = "", False, False, ""
    for i, tok in enumerate(toks):
        if low[i] in _OVAL:
            oval = _OVAL[low[i]]
            session = session or "R"
            continue
        got = _read_token(tok, author)
        if got:
            # "Endu-Q" is qualifying for a long race, "R Endu" is the long race itself
            session = max(session, got[0], key=" REQ".index) if session else got[0]
            safe, wet = safe or got[1], wet or got[2]
            if author == "GO" and i and toks[i - 1] == "S":
                safe = True         # "S R" = safe race, "E R" = esport race
    safe = safe or "safe" in low
    wet = wet or any(w in ("wet", "rain", "wetq", "wetr", "wetstart", "wrs") for w in low)
    if not session and ("wetstart" in low or "wrs" in low):
        session = "R"               # a race that starts on a wet track
    return Kind(session, safe, wet, oval)


def _is_kind_token(tok: str, author: str) -> bool:
    low = tok.lower()
    return (_read_token(tok, author) is not None and not re.search(r"\d", low)) or low in _OVAL or low in {
        "safe", "wet", "rain", "wetq", "wetr", "esport", "esports"} or (author == "GO" and tok in ("E", "S"))


# ---- the library as a tree -------------------------------------------------

@dataclass
class Setup:
    id: str
    path: Path
    name: str
    kind: Kind
    extra: str = ""     # what tells it apart from setups of the same kind


@dataclass
class Node:
    """One menu screen. level: root, cat, car, track, when, author."""
    id: str
    level: str
    key: str
    parent: "Node | None" = None
    children: list["Node"] = field(default_factory=list)
    setups: list[Setup] = field(default_factory=list)
    count: int = 0


@dataclass
class Library:
    root: Node
    nodes: dict[str, Node] = field(default_factory=dict)
    setups: dict[str, tuple[Setup, Node]] = field(default_factory=dict)
    scanned_at: float = 0.0

    @property
    def n_setups(self) -> int:
        return len(self.setups)

    def keys(self, level: str) -> set[str]:
        return {n.key for n in self.nodes.values() if n.level == level}


_LEVELS = ("cat", "car", "track", "when", "author")
_SESSION_ORDER = {"Q": 0, "R": 1, "E": 2, "": 3}


def _id(rel: str) -> str:
    return hashlib.sha1(rel.encode("utf-8", "replace")).hexdigest()[:12]


def when_sort_key(key: str) -> tuple:
    """Newest season week first, special events after the weeks."""
    m = _WEEK_RE.match(key)
    if m:
        return 0, -int(m.group(1)), -int(m.group(2)), -int(m.group(3) or 0), ""
    year = int(key[:4]) if key[:4].isdigit() else 0
    return 1, -year, 0, 0, key.lower()


def _sort_children(node: Node) -> None:
    if node.level == "root":
        order = {c: i for i, c in enumerate(CATEGORIES)}
        node.children.sort(key=lambda n: (order.get(n.key, 99), n.key.lower()))
    elif node.level == "track":
        node.children.sort(key=lambda n: when_sort_key(n.key))
    elif node.level == "cat":
        node.children.sort(key=lambda n: car_name(n.key).lower())
    else:
        node.children.sort(key=lambda n: n.key.lower())


_NICE = {"gts": "GT Sprint", "gtsprint": "GT Sprint", "alternative": "ALT", "wrs": "wet start", "wetstart": "wet start"}
_NOISE_RE = re.compile(r"\d\ds\d(?:w\d+)?|w\d+|hymo|p1doks|gng|go|.*(?:gt3|gt4|gte|gtp|lmp\d)|r(?:oad)?amer(?:ica)?|ratl(?:anta)?", re.I)


# what usually tells two setups of one kind apart; enough on its own if it does
_KEY_RE = re.compile(r"GT Sprint|IMSA|ALT|wet start|bop\d?|nobop|v\d|\d?laps?|fix|tc|on|off", re.I)


def _note(tok: str, track: str, author: str) -> str:
    """A word of the file name worth showing next to the label, or ""."""
    low = tok.lower()
    if low in _NICE:
        return _NICE[low]
    if _read_token(tok, author):    # "Rsafev2" -> "v2", "Q2Lap" -> "2lap"
        return " ".join(re.findall(r"\d?laps?|v\d", low))
    letters = re.sub(r"[^a-z]", "", low)
    if _is_kind_token(tok, author) or _NOISE_RE.fullmatch(tok) or (
            len(letters) >= 3 and letters == low and (letters in track or track.startswith(letters[:6]))):
        return ""
    return tok


def _finish_author(node: Node) -> None:
    """Order the files and find out what distinguishes same-kind ones."""
    track = re.sub(r"[^a-z]", "", node.parent.parent.key.lower())
    words = {s.id: _tokens(s.name) for s in node.setups}
    common = set.intersection(*(set(w) for w in words.values())) if len(words) > 1 else set()
    notes: dict[str, list[str]] = {}
    same: dict[Kind, list[Setup]] = {}
    for s in node.setups:
        same.setdefault(s.kind, []).append(s)
    for kind, group in same.items():
        if len(group) == 1 and kind.session:
            continue
        for s in group:
            notes[s.id] = [n for w in words[s.id] if w not in common and (n := _note(w, track, node.key))]
            s.extra = " ".join(dict.fromkeys(n for n in notes[s.id] if _KEY_RE.fullmatch(n)))
        if len({s.extra for s in group}) < len(group):
            for s in group:
                s.extra = " ".join(dict.fromkeys(notes[s.id]))
        if len({s.extra for s in group}) < len(group):
            # still alike: show every word they don't share
            shared = set.intersection(*(set(words[s.id]) for s in group))
            for s in group:
                s.extra = " ".join(w for w in words[s.id] if w not in shared)
    node.setups.sort(key=lambda s: (s.kind.wet, _SESSION_ORDER[s.kind.session], s.kind.safe,
                                    s.kind.oval, s.name.lower()))


def _scan() -> Library:
    root = Node(id="root", level="root", key="")
    lib = Library(root=root, nodes={"root": root}, scanned_at=time.time())

    def walk(folder: str, rel: str, node: Node, depth: int) -> None:
        try:
            entries = sorted(os.scandir(folder), key=lambda e: e.name)
        except OSError:
            return
        for e in entries:
            if e.name.startswith("_"):
                continue
            sub = f"{rel}/{e.name}" if rel else e.name
            if depth < len(_LEVELS):
                if not e.is_dir():
                    continue
                child = Node(id=_id(sub), level=_LEVELS[depth], key=e.name, parent=node)
                walk(e.path, sub, child, depth + 1)
                if child.count:
                    node.children.append(child)
                    node.count += child.count
                    lib.nodes[child.id] = child
            elif e.name.lower().endswith(".sto"):
                stem = e.name[:-4]
                s = Setup(id=_id(sub), path=Path(e.path), name=stem, kind=read_kind(stem, node.key))
                node.setups.append(s)
                node.count += 1
                lib.setups[s.id] = (s, node)
        if node.setups:
            _finish_author(node)
        else:
            _sort_children(node)

    if IRACING_DIR.is_dir():
        walk(str(IRACING_DIR), "", root, 0)
    return lib


_library: Library | None = None


def get_library(force: bool = False) -> Library:
    global _library
    if force or _library is None or time.time() - _library.scanned_at > CACHE_TTL:
        _library = _scan()
    return _library


def skip_single(node: Node) -> Node:
    """Don't ask when there is nothing to choose: one week, one author..."""
    while node.level != "root" and len(node.children) == 1:
        node = node.children[0]
    return node


def back_target(node: Node) -> Node | None:
    """The previous screen that really had a choice on it."""
    p = node.parent
    while p is not None and p.level != "root" and len(p.children) == 1:
        p = p.parent
    return p


def trail(node: Node) -> dict[str, Node]:
    """level -> node for everything chosen on the way to this node."""
    out: dict[str, Node] = {}
    cur: Node | None = node
    while cur is not None and cur.level != "root":
        out[cur.level] = cur
        cur = cur.parent
    return out


# ---- names for people ------------------------------------------------------

def car_name(folder: str) -> str:
    return CARS.get(folder, (folder, ""))[0]


def category_name(key: str, lang: str) -> str:
    emoji, en, ru = CATEGORIES.get(key, ("🚗", key, key))
    return f"{emoji} {ru if lang == 'ru' else en}"


def when_name(key: str, lang: str) -> str:
    m = _WEEK_RE.match(key)
    if not m:
        return f"🏆 {key}"
    year, season, week = m.groups()
    if week is None:
        return "📅 " + t(lang, "ir_season", year=year, season=season)
    return "📅 " + t(lang, "ir_week", year=year, season=season, week=int(week))


def node_name(node: Node, lang: str) -> str:
    if node.level == "cat":
        return category_name(node.key, lang)
    if node.level == "car":
        return car_name(node.key)
    if node.level == "when":
        return when_name(node.key, lang)
    return node.key


def kind_name(kind: Kind, lang: str) -> str:
    """"🏁 Race · 🛡 stable", "🌧 Wet race"..."""
    if not kind.session:
        return "🌧 " + t(lang, "ir_wet") if kind.wet else ""
    if kind.wet:
        text = t(lang, f"ir_wet_{kind.session}")
        return f"{text} · {t(lang, 'ir_safe')}" if kind.safe else text
    text = t(lang, f"ir_kind_{kind.session}")
    if kind.oval:
        return f"{text} · {t(lang, 'ir_oval_' + kind.oval)}"
    return f"{text} · {t(lang, 'ir_safe' if kind.safe else 'ir_fast')}"


def setup_name(setup: Setup, lang: str) -> str:
    label = kind_name(setup.kind, lang)
    if not label:
        return f"📄 {setup.name}"
    return f"{label} ({setup.extra})" if setup.extra else label
