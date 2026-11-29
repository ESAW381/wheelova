"""Weak-pages Phase 4 (Nov 29 2026): pair generator and flag quiz expansion. Describes live features only."""
UPD = "2026-11-29"

def apply(PAGES):
    by = {p["slug"]: p for p in PAGES}
    def sec(p, h2):
        for s in p["sections"]:
            if s["h2"] == h2: return s
        raise KeyError((p["slug"], h2))
    def after(p, h2, new):
        i = [s["h2"] for s in p["sections"]].index(h2); p["sections"].insert(i + 1, new)

    # ---------------- Pair generator
    p = by["random-pair-generator"]; p["updated"] = UPD
    sec(p, "Match two lists")["h2"] = "Random pair generator from two lists"
    after(p, "Random pair generator from two lists", {"h2": "Pairs with no repeats", "body":
        "Inside one set of pairs, nobody appears twice: the random pair generator shuffles the whole list once, then pairs it off from the top, so every name is used exactly once. "
        "The shuffle uses your browser's secure random generator, so every possible pairing is equally likely.\n\n"
        "Across several sessions, repeats can happen if you press **Generate** again, because each press is a fresh random draw. To make sure every person meets every other person exactly once, choose **Round-robin schedule**: "
        "it lists every round, and no pair is repeated anywhere in the schedule. With 8 people that's 7 rounds of 4 pairs, 28 different pairs in total."})
    after(p, "Pairs with no repeats", {"h2": "Who uses a random pair generator?", "body":
        "- **Lab partners.** Science teachers pair students at random so the same friends don't always work together. Generate new pairs for each unit, or use the round-robin schedule so everyone works with everyone over the term.\n"
        "- **Tennis and badminton doubles.** Paste the club list and generate doubles partners for the evening. With an odd number, choose **Make one trio** or **One sits out**.\n"
        "- **Study buddies and peer review.** Pair students to check each other's work. A random pair generator removes the awkward moment of choosing.\n"
        "- **Gift exchanges.** For Secret Santa inside one group, where nobody may draw their own name, follow the [Secret Santa guide](/guides/secret-santa-draw-names): that needs a different method from simple pairs.\n"
        "- **Mentoring and buddy schemes.** Put mentors in List A and newcomers in List B and match the two lists."})
    pv = sec(p, "Pairs vs teams")
    pv["h2"] = "Pairs vs groups: which tool do you need?"
    pv["body"] = ("| You need | Use | Why |\n|---|---|---|\n"
        "| Groups of exactly two | Random pair generator (this page) | Handles odd numbers, round-robin schedules and two lists |\n"
        "| Groups of 3 or more, or a set number of teams | [Random team generator](/random-team-generator) | Splits by number of teams or people per team, with seeding |\n"
        "| One person at a time, watched by everyone | [Name picker wheel](/name-picker-wheel) | A spinning wheel, one winner per spin |\n\n"
        "If your activity starts in pairs and grows into teams, make the pairs here first, then paste the pairs into the team generator as single entries.")
    p["faq"].append({"q": "Can the random pair generator avoid repeat partners?", "a": "Within one set, yes: everyone appears exactly once. To avoid repeats across sessions, choose Round-robin schedule, which lists every round so each pair meets only once."})

    t = by["random-team-generator"]
    t["updated"] = UPD
    t["sections"].insert(len(t["sections"]) - 1, {"h2": "Pairs or groups: which tool do you need?", "body":
        "This page makes groups of any size. If you need groups of exactly two, such as lab partners, doubles partners or study buddies, use the [random pair generator](/random-pair-generator): "
        "it handles odd numbers, can match two different lists, and builds round-robin schedules so every pair meets once. For larger groups, stay here and split by number of teams or by people per team."})

    # ---------------- Flag quiz
    f = by["flag-quiz"]; f["updated"] = UPD
    f["sections"].insert(0, {"h2": "Guess the flag", "body":
        "Each round shows one flag and four country names. Pick the right one by clicking it or pressing **1** to **4**. After every answer the quiz shows the correct country, then **Next flag** moves on. "
        "Three of the four choices come from the same region as the answer, so you can't guess the flag just by continent.\n\n"
        "At the end you see your score, your best streak and every flag you missed, with **Retry missed flags** to practise only those. Your best score for each region and quiz length is saved in this browser. "
        "Guess the flag rounds take a couple of minutes for 10 flags, or about 20 to 30 minutes for all 193."})
    f["sections"].insert(1, {"h2": "Flag quiz by continent", "body":
        "Choose a **Region** before you start to play the flag quiz for one part of the world:\n\n"
        "| Region | Flags | Good for |\n|---|---|---|\n"
        "| Africa | 54 | The largest set: many tricolours and pan-African colours |\n| Americas | 35 | Caribbean flags and the stars-and-stripes look-alikes |\n"
        "| Asia | 47 | Crescents, suns and the Middle East's red-white-black-green flags |\n| Europe | 43 | Nordic crosses and near-identical tricolours |\n"
        "| Oceania | 14 | The Southern Cross and Union Jack designs |\n| All countries | 193 | Every UN member state |\n\n"
        "Then pick **10, 20, 50 flags or all of them**. Starting with one continent and 10 flags, then working up, is the fastest way to learn the flags of the world."})
    f["sections"].insert(2, {"h2": "Flags of the world — full list", "body":
        "Here are the flags of the world for all 193 UN member states, with each country's capital and the region it appears under in the flag quiz. Type in the box to search by country, capital or region. "
        "Where a country has more than one capital, or its capital is disputed, the note says so."})
    f["faq"].append({"q": "How many flags of the world are in the quiz?", "a": "All 193 UN member states. You can play all of them, or one region: Africa (54), the Americas (35), Asia (47), Europe (43) or Oceania (14)."})
