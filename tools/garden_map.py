"""Bản đồ hình theo lời đọc (video-map.json) cho Garden US: kiểm trước khi tìm footage, xuất nhu cầu footage và prompt clip AI.

Usage:
    python tools/garden_map.py check   scripts/<video>/video-map.json
    python tools/garden_map.py queries scripts/<video>/video-map.json          -> footage/queries.txt (cho tools/footage_search.py)
    python tools/garden_map.py prompts scripts/<video>/video-map.json          -> ai-clip-prompts.md (cảnh loại V chưa có file)

video-map.json: {"video", "script", "wpm", "style", "negative", "scenes": [...]}
Mỗi scene:
  a     câu mở, nguyên văn trong ## TTS SCRIPT; cảnh kéo dài tới câu mở của cảnh sau
  sec   tên phần (HOOK, M1...)
  t     S = stock thật · G = đồ họa dựng bằng code · V = clip AI do user tự render
  show  hình bắt buộc thấy (đối chiếu khi chọn clip; không khớp thì không dùng)
  q     từ khóa tìm stock (t=S)
  alt   hình dự phòng khi không có clip đúng nghĩa (t=S, thường là một id V hoặc G)
  p     prompt tiếng Anh, chỉ tả cảnh (t=V)
  text  chữ trên màn hình; số phải có trong lời đọc, trừ khi "num_ok": true
Trường thêm theo references/garden-doc-visual-bible.md (map có "bible": "garden-doc-v1" thì kiểm chặt):
  lock  "REAL" = ưu tiên hình thật (bible 13.1, sửa 30/11/2026): thiếu stock thì AI (t=V) được
  card  {"kind": ...} theo tools/garden_cards.py (bible mục 12); claim = mã C.. (bắt buộc trừ kind timeline/pages/zones)
  look  GD-Day-Natural | GD-Golden-Hour | GD-Holiday-Interior (mặc định lấy "look" ở đầu map) — garden_cut.py áp khi render
  amb   tiếng nền (_LIBRARY/sfx/amb_<amb>.mp3) · foley: ["pour", ...] (_LIBRARY/sfx/foley_<k>.mp3) — garden_cut.py trộn khi render
Không network, không tốn credit.
"""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
WPM_DEFAULT = 165
WORDS = {"12": "twelve", "13": "thirteen", "14": "fourteen", "15": "fifteen", "16": "sixteen", "17": "seventeen", "18": "eighteen", "19": "nineteen", "20": "twenty", "30": "thirty", "40": "forty", "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten", "11": "eleven",
         "50": "fifty", "60": "sixty", "70": "seventy"}


def load(path):
    p = pathlib.Path(path)
    m = json.loads(p.read_text(encoding="utf-8"))
    tts = (p.parent / m.get("script", "script.md")).read_text(encoding="utf-8").split("## TTS SCRIPT", 1)[1]
    return p, m, tts.strip()


def mmss(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def timed(m, tts):
    """Gắn vị trí và mốc ước tính; mốc thật lấy từ SRT sau khi có voice."""
    pos, bad = 0, []
    for s in m["scenes"]:
        i = tts.find(s["a"], pos)
        if i < 0:
            bad.append(s["a"])
            continue
        s["_i"] = i
        pos = i + len(s["a"])
    wpm = m.get("wpm", WPM_DEFAULT)
    ok = [s for s in m["scenes"] if "_i" in s]
    for k, s in enumerate(ok):
        end = ok[k + 1]["_i"] if k + 1 < len(ok) else len(tts)
        s["_w"] = len(tts[s["_i"]:end].split())
        s["_t"] = len(tts[:s["_i"]].split()) / wpm * 60
    return ok, bad


def cmd_check(path):
    p, m, tts = load(path)
    ok, bad = timed(m, tts)
    fails = [f"câu mở không khớp hoặc sai thứ tự: {a[:70]}" for a in bad]
    if ok and ok[0]["_i"] != 0:
        fails.append("cảnh đầu không bắt đầu từ câu đầu của lời đọc")
    low = tts.lower()
    for s in m["scenes"]:
        tag = s["a"][:40]
        if s.get("t") not in ("S", "G", "V"):
            fails.append(f"t không hợp lệ: {tag}")
        if not s.get("show"):
            fails.append(f"thiếu show: {tag}")
        if s.get("t") == "S" and not (s.get("q") and s.get("alt")):
            fails.append(f"cảnh S thiếu q hoặc alt: {tag}")
        if s.get("t") == "V" and not s.get("p"):
            fails.append(f"cảnh V thiếu p: {tag}")
        if s.get("text") and not s.get("num_ok"):
            for n in re.findall(r"\d+", s["text"]):
                if n not in tts and WORDS.get(n, "\0") not in low:
                    fails.append(f"số '{n}' trên hình không có trong lời đọc: {s['text']}")
    total = len(tts.split())
    mins = total / m.get("wpm", WPM_DEFAULT)
    n = {k: sum(1 for s in ok if s["t"] == k) for k in "SGV"}
    words = {k: sum(s["_w"] for s in ok if s["t"] == k) for k in "SGV"}
    print(f"{len(ok)} cảnh · {total} từ · ~{mins:.1f} phút @{m.get('wpm', WPM_DEFAULT)} wpm")
    for k, name in (("S", "stock"), ("G", "đồ họa"), ("V", "clip AI")):
        print(f"  {name}: {n[k]} cảnh · {words[k] / max(total, 1):.0%} thời lượng")
    warns = bible_checks(m, ok, words, total, fails)
    for w_ in warns:
        print("  🟡 " + w_)
    gaps = sorted(ok, key=lambda s: -s["_w"])[:3]
    print("  cảnh dài nhất: " + " · ".join(f"{mmss(s['_t'])} {s['_w']} từ" for s in gaps) + " (mỗi cảnh sẽ chia nhiều shot ≤4 giây)")
    if fails:
        print("\nFAIL:")
        print("\n".join("  - " + f for f in fails))
        sys.exit(1)
    print("PASS")


CARDS = ("notice", "vs", "table", "timeline", "two", "pages", "thermo", "zones", "y",
         "gauge", "cross_section", "split_wipe", "data_table", "source_spotlight", "timeline_cycle")
REMOTION_CARDS = ("gauge", "cross_section", "split_wipe", "data_table", "source_spotlight", "timeline_cycle")
NO_CLAIM = ("timeline", "pages", "zones", "timeline_cycle", "split_wipe")
LOOKS = ("GD-Day-Natural", "GD-Golden-Hour", "GD-Holiday-Interior")


def validate_card(card, tag, bad):
    """Kiểm chặt schema từng loại thẻ khớp 100% tools/garden_cards.py và tools/garden_remotion.py."""
    if not isinstance(card, dict):
        return
    k = card.get("kind") or card.get("type")
    if k in REMOTION_CARDS:
        props = card.get("props") if isinstance(card.get("props"), dict) else card
        if k == "gauge" and not (isinstance(props.get("metrics"), list) and len(props["metrics"]) >= 1):
            bad.append(f"thẻ Remotion gauge thiếu metrics (list >= 1): {tag}")
        elif k == "cross_section" and not isinstance(props.get("leftPot"), dict):
            bad.append(f"thẻ Remotion cross_section thiếu leftPot (dict): {tag}")
        elif k == "split_wipe" and not (isinstance(props.get("left"), dict) and isinstance(props.get("right"), dict)):
            bad.append(f"thẻ Remotion split_wipe thiếu left/right (dict): {tag}")
        elif k == "data_table" and not (isinstance(props.get("rows"), list) and len(props["rows"]) >= 1):
            bad.append(f"thẻ Remotion data_table thiếu rows (list >= 1): {tag}")
        elif k == "source_spotlight" and not props.get("highlightedQuote"):
            bad.append(f"thẻ Remotion source_spotlight thiếu highlightedQuote: {tag}")
        elif k == "timeline_cycle" and not (isinstance(props.get("steps"), list) and len(props["steps"]) >= 2):
            bad.append(f"thẻ Remotion timeline_cycle thiếu steps (list >= 2): {tag}")
        return
    if k == "vs":
        for f in ("left", "right", "mid"):
            if not isinstance(card.get(f), str) or not card[f].strip():
                bad.append(f"thẻ vs '{f}' phải là chuỗi (str), không phải list/rỗng: {tag}")
    elif k == "timeline":
        if not isinstance(card.get("title"), str) or not card["title"].strip():
            bad.append(f"thẻ timeline thiếu title (str): {tag}")
        its = card.get("items")
        if not isinstance(its, list) or len(its) < 2 or not all(isinstance(x, str) and x.strip() for x in its):
            bad.append(f"thẻ timeline items phải là list[str] (dùng '|' xuống dòng), không phải list lồng: {tag}")
        if "at" in card and isinstance(its, list) and len(card["at"]) != len(its) + 1:
            bad.append(f"thẻ timeline 'at' cần {len(its) + 1} mốc (hiện {len(card['at'])}): {tag}")
    elif k == "table":
        if not isinstance(card.get("title"), str) or not card["title"].strip():
            bad.append(f"thẻ table thiếu title (str): {tag}")
        rows = card.get("rows")
        if not isinstance(rows, list) or not rows or not all(isinstance(r, list) and len(r) == 2 and all(isinstance(x, str) for x in r) for r in rows):
            bad.append(f"thẻ table rows phải là list cặp [str, str]: {tag}")
    elif k == "two":
        its = card.get("items")
        if not isinstance(its, list) or len(its) != 2 or not all(isinstance(r, list) and len(r) == 2 and all(isinstance(x, str) for x in r) for r in its):
            bad.append(f"thẻ two items phải gồm đúng 2 cặp [str, str]: {tag}")
    elif k == "notice":
        for f in ("title", "big", "small"):
            if not isinstance(card.get(f), str) or not card[f].strip():
                bad.append(f"thẻ notice thiếu '{f}' (str): {tag}")
    elif k == "y":
        for f in ("title", "sub"):
            if not isinstance(card.get(f), str) or not card[f].strip():
                bad.append(f"thẻ y thiếu '{f}' (str): {tag}")
    elif k == "pages":
        ps = card.get("pages")
        if not isinstance(ps, list) or not ps or not all(isinstance(r, list) and len(r) == 2 and all(isinstance(x, str) for x in r) for r in ps):
            bad.append(f"thẻ pages phải là list cặp [path, source]: {tag}")


def bible_checks(m, ok, words, total, fails):
    """Luật lock/card của garden-doc-visual-bible. Map có "bible": "garden-doc-v1" → lỗi chặn; map cũ → chỉ cảnh báo."""
    strict = m.get("bible") == "garden-doc-v1"
    bad = fails if strict else []
    warns = []
    for s in ok:
        tag = s["a"][:40]
        lock = s.get("lock")
        card = ((s.get("card") or {}).get("kind") or (s.get("card") or {}).get("type")) if isinstance(s.get("card"), dict) else s.get("card")
        if s.get("look") and s["look"] not in LOOKS:
            bad.append(f"look không hợp lệ ({s['look']}): {tag}")
        if lock not in (None, "", "REAL"):
            bad.append(f"lock không hợp lệ ({lock}): {tag}")
        # 30/11/2026 user chốt: REAL = ưu tiên thật, không còn cấm AI.
        if lock == "REAL" and s["t"] == "G" and not card:
            bad.append(f"cảnh REAL chuyển đồ họa phải có card: {tag}")
        if card and card not in CARDS:
            bad.append(f"card không hợp lệ ({card}): {tag}")
        if card and s["t"] != "G":
            bad.append(f"card chỉ dùng cho t=G: {tag}")
        if card and card not in NO_CLAIM and not s.get("claim"):
            bad.append(f"thẻ {card} thiếu mã claim C..: {tag}")
        if strict and s["t"] == "G" and not card:
            bad.append(f"cảnh đồ họa thiếu card: {tag}")
        if isinstance(s.get("card"), dict):
            validate_card(s["card"], tag, bad)
    # Kiểm topic_last khớp topics nếu map khai báo topics (tránh lỗi 'chưa có hình' do thiếu topic ở thẻ G)
    if isinstance(m.get("topics"), dict):
        valid_tps = set(m["topics"].keys())
        for s in ok:
            if s["t"] == "G" and s.get("topic") and s["topic"] not in valid_tps:
                warns.append(f"thẻ G {s['id']} trỏ topic '{s['topic']}' không có trong map['topics']")
        bad_last = [x for x in (m.get("topic_last") or []) if x not in valid_tps]
        if bad_last:
            bad.append(f"topic_last chứa nhóm không tồn tại trong map['topics']: {bad_last}")
    if not strict:
        warns += [f"(map cũ, không chặn) {b}" for b in bad]
        if not any(s.get("lock") or s.get("card") for s in ok):
            return warns
    real = [s for s in ok if s.get("lock") == "REAL"]
    rs = sum(1 for s in real if s["t"] == "S")
    rg = sum(1 for s in real if s["t"] == "G")
    rv = sum(1 for s in real if s["t"] == "V")
    print(f"  REAL (ưu tiên thật): {len(real)} · stock {rs} · AI {rv} · thẻ {rg}")
    kind = lambda s: (s["card"].get("kind") or s["card"].get("type")) if isinstance(s.get("card"), dict) else s.get("card")
    cards = [s for s in ok if s.get("card")]
    if cards:
        print("  thẻ: " + " · ".join(f"{c} {sum(1 for s in cards if kind(s) == c)}" for c in CARDS if any(kind(s) == c for s in cards)))
    if strict and m.get("look") not in LOOKS:
        fails.append(f"map thiếu look mặc định ({' / '.join(LOOKS)})")
    if strict:
        if words["V"] / max(total, 1) > 0.65:
            warns.append(f"clip AI {words['V'] / max(total, 1):.0%} > 65% (bible 7.1)")
        mid = [s for s in cards if 240 <= s["_t"] <= 360 and kind(s) in ("table", "vs", "data_table", "split_wipe", "cross_section")]
        if total / m.get("wpm", WPM_DEFAULT) > 6 and not mid:
            fails.append("phút 4–6 chưa có thẻ table/vs/data_table/split_wipe/cross_section (bible 12.2 mục 3)")
        first = [s for s in cards if s["_t"] < 60]
        if len(first) < 2:
            warns.append(f"phút đầu có {len(first)} thẻ (bible 12.2: 2–3)")
        times = sorted(s["_t"] for s in cards)
        for t0, t1 in zip(times, times[1:]):
            if t1 - t0 < 7:
                warns.append(f"hai thẻ cách nhau {t1 - t0:.1f}s < 7s quanh {mmss(t0)}")
        # Khóa cứng quy tắc: mỗi file hình/clip dùng tối đa 2 lần trong toàn video
        max_u = (m.get("rules") or {}).get("max_uses_per_clip")
        if max_u is not None and int(max_u) > 2:
            fails.append(f"rules.max_uses_per_clip = {max_u} (> 2) — quy tắc kênh chỉ cho dùng mỗi file tối đa 2 lần/video")
        # Cổng chống lặp bối cảnh (Chuẩn NatGeo/BBC Visual-Beat): cảnh sống trong 60s đầu không quá 16 từ (~6.5s), phần thân không quá 34 từ (~14s)
        for s in ok:
            if s["t"] == "G":
                continue
            lim_w = 16 if s["_t"] < 60 else 34
            if s["_w"] > lim_w:
                warns.append(f"cảnh sống {s['id']} dài {s['_w']} từ (> {lim_w}) tại {mmss(s['_t'])} — nên tách micro-beat để đổi bối cảnh liên tục")
    return warns


def cmd_queries(path):
    p, m, tts = load(path)
    ok, _ = timed(m, tts)
    out = p.parent / "footage" / "queries.txt"
    out.parent.mkdir(exist_ok=True)
    lines = [f"{s['id']}|{q}" for s in ok if s["t"] == "S" for q in s["q"]]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(lines)} truy vấn -> {out}")


def cmd_prompts(path):
    p, m, tts = load(path)
    ok, _ = timed(m, tts)
    need = [s for s in ok if s["t"] == "V" and not s.get("file")]
    L = [f"# Prompt clip AI: {m['video']}", "",
         "Render 16:9, 1920×1080 nếu tool cho phép. Lưu vào một thư mục con trong `_LIBRARY/_inbox/" + m["video"].split("-")[2] + "/`, đúng tên file trong từng mục. Clip có bàn tay biến dạng, chữ hoặc logo thì bỏ.", "",
         "## Khối dán chung", "Thêm vào cuối mọi prompt:", "", "```text", m["style"], "```", "", "Negative prompt nếu tool hỗ trợ:", "", "```text", m["negative"], "```", ""]
    for s in need:
        L += [f"## {s['id']}.mp4 · khoảng {mmss(s['_t'])} · {s.get('dur', 6)} giây", f"Lời đọc: \"{s['a']}\"", "", "```text", s["p"], "```", ""]
    out = p.parent / "ai-clip-prompts.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"{len(need)} prompt -> {out}")


if __name__ == "__main__":
    cmds = {"check": cmd_check, "queries": cmd_queries, "prompts": cmd_prompts}
    if len(sys.argv) != 3 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](*sys.argv[2:])
