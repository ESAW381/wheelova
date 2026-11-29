"""Weak-pages Phase 5 (Nov 29 2026): name generator by type; coin flip stats section. Live features only."""
UPD = "2026-11-29"

def apply(PAGES):
    by = {p["slug"]: p for p in PAGES}
    def sec(p, h2):
        for s in p["sections"]:
            if s["h2"] == h2: return s
        raise KeyError((p["slug"], h2))
    def after(p, h2, new):
        i = [s["h2"] for s in p["sections"]].index(h2)
        for k, n in enumerate(new): p["sections"].insert(i + 1 + k, n)
    def faq(p, q):
        for f in p["faq"]:
            if f["q"] == q: return f
        raise KeyError((p["slug"], q))

    n = by["random-name-generator"]; n["updated"] = UPD
    n["description"] = "Random name generator: make random full names, first names, girl names, boy names, last names or baby names, up to 100 at once. Free, no sign-up."
    n["subhead"] = "A random name generator for full names, first names, girl, boy, last and baby names, up to 100 at once."
    n["howTo"] = ["Choose a type: full names, first names, girl names, boy names, last names or baby names.", "Choose how many (up to 100), and tick Add last name if you want first and last names together.", "Press Generate, then copy the list."]
    sec(n, "How the random name generator works")["body"] = (
        "Pick a **type**, choose how many names you want, and press **Generate**. The random name generator draws from built-in lists of more than 600 first names, 200 baby names and 240 last names, with no duplicates in a single batch. "
        "Every draw uses your browser's secure random generator, so each name in the chosen list is equally likely.\n\n"
        "| Type | Draws from | Size of list |\n|---|---|---|\n"
        "| Full names | Any first name + a last name | 600+ × 240+ combinations |\n| First names | Girl and boy names together | 600+ |\n"
        "| Girl names | Girl names | 330+ |\n| Boy names | Boy names | 280+ |\n| Last names | Surnames | 240+ |\n| Baby names | Recently popular baby names | 200 |")
    sec(n, "Name generator vs. name picker")["body"] = (
        "This random name generator **creates new names** from built-in lists. If you already have a list of real people (a class, a team, giveaway entrants) and want to choose one of them, use the [Name Picker Wheel](/name-picker-wheel) instead: it picks from *your* list.")
    sec(n, "Where the names come from")["body"] = (
        "The girl, boy and baby names are names that have ranked highly in the U.S. Social Security Administration's baby-name records, from long-standing classics like Mary and James to recent favourites like Olivia and Liam. "
        "The surnames start with the most common names in the U.S. Census Bureau's surname list, such as Smith, Johnson, Williams, Brown and Garcia. Both sources are public U.S. government data. "
        "The lists also keep some widely used South Asian, Middle Eastern and East Asian names. They're built to produce realistic names, not to be a statistical sample of any population.")
    after(n, "Where the names come from", [
        {"h2": "Random first name generator", "body":
         "Choose **First names** to mix girl and boy names into one list of more than 600. It's the quickest way to get a random first name for a character, a placeholder in a design, or a word problem. "
         "Tick **Add last name** to turn the random first name generator into a full-name generator. [Generate first names](/random-name-generator?type=first)"},
        {"h2": "Random last name generator", "body":
         "Choose **Last names** to get surnames only, from more than 240 common family names. A random last name generator is handy for naming a fictional family, filling a spreadsheet of test customers, or creating characters who need to share a surname. "
         "[Generate last names](/random-name-generator?type=last)"},
        {"h2": "Random girl name generator", "body":
         "Choose **Girl names** to draw only from more than 330 girl names, from classics like Margaret and Ruth to modern picks like Luna, Aurora and Willow. Use the random girl name generator for story characters, dolls, game avatars or a pet. "
         "[Generate girl names](/random-name-generator?type=girl)"},
        {"h2": "Random boy name generator", "body":
         "Choose **Boy names** to draw from more than 280 boy names, from traditional names like Robert and Charles to newer favourites like Mateo, Theo and Atlas. A random boy name generator gives you ten fresh ideas a click. "
         "[Generate boy names](/random-name-generator?type=boy)"},
        {"h2": "Baby name generator", "body":
         "Choose **Baby names** for a shorter, current list: 100 girl and 100 boy names that have recently ranked near the top of U.S. baby-name records, such as Olivia, Emma, Charlotte, Liam, Noah and Oliver. "
         "Use the baby name generator to brainstorm, then say each name out loud with your surname. It suggests names; it can't tell you which one is right. [Generate baby names](/random-name-generator?type=baby)"},
        {"h2": "Random name generator wheel", "body":
         "Want the suspense of a spin? Generate a list here, press **Copy**, and paste it into the [Name Picker Wheel](/name-picker-wheel). The names go on a wheel, and one spin picks the winner. "
         "That's a fun way to choose a baby name from a shortlist, or let a group vote by wheel. Turn on **Remove winner** to rank the whole list one spin at a time. "
         "Used together, the generator and the picker work as a random name generator wheel: one makes the names, the other spins them."},
        {"h2": "Tips for choosing a name from the list", "body":
         "- **Generate more than you need.** Ask for 30 names and shortlist three; random lists work best as a starting point, not a final answer.\n"
         "- **Say it out loud with the surname.** A first name that looks good on screen can clash with a last name when spoken.\n"
         "- **Check initials and nicknames.** Write the initials down and think of the obvious nickname before you commit.\n"
         "- **For characters, match the setting.** A story set in 1950s Ohio needs different names from one set in a modern city; pick from the classic or the recent end of the list accordingly.\n"
         "- **For test data, keep it obviously fake.** Pair generated names with made-up emails on a test domain so nobody mistakes them for real customers."},
    ])
    faq(n, "Can I filter by gender?")["a"] = "Yes. Choose Girl names or Boy names, or First names for both together."
    faq(n, "Can I generate full names?")["a"] = "Yes. Choose Full names, or tick Add last name with any first-name type."
    n["faq"].append({"q": "Can I generate only last names?", "a": "Yes. Choose Last names to get surnames only, up to 100 at a time."})

    c = by["coin-flip"]; c["updated"] = UPD
    after(c, "How the coin flip works", [{"h2": "Coin flip history and statistics", "body":
        "Under the coin, the stats panel counts every flip: heads, tails, each side's percentage, your current streak and your longest streak. A strip shows your last 24 flips at a glance. "
        "Stats and settings are saved only in this browser, so they're still there when you come back. Press **Reset stats** to start a new session. "
        "Over a few flips the percentages swing a lot; over hundreds they settle close to 50/50. That's the law of large numbers, and the [fairness study](/is-the-wheel-random) shows the same pattern for our wheels over 3,000,000 spins."}])
