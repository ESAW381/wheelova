# Content upgrades (round 1). Applied on top of pages.py by build.py.
AUTHOR = {"name": "Sajid Ali", "role": "Editor, Wheelova"}
UPDATED = "2026-10-21"

S_MDN = {"title": "MDN Web Docs — Crypto.getRandomValues()", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues"}
S_RANDOMORG = {"title": "RANDOM.ORG — Introduction to Randomness and Random Numbers", "url": "https://random.org/essay.html"}
S_NORVIG = {"title": "Peter Norvig — English Letter Frequency Counts (Google Books Ngrams)", "url": "https://norvig.com/mayzner.html"}
S_CBE = {"title": "Alvares et al. (2023), CBE—Life Sciences Education 22:ar51 — student perceptions of being called on in class", "url": "https://par.nsf.gov/servlets/purl/10482726"}

RANDOM_NOTE = ("Wheelova uses your browser's `crypto.getRandomValues()`. According to MDN, browsers implement it as a "
               "cryptographically secure pseudo-random generator seeded with system entropy — the same kind of source used for "
               "security features. It is unpredictable in practice, but it is not a physical \"true random\" device such as "
               "atmospheric-noise generators.")

UPGRADES = {
# ---------------------------------------------------------------- NUMBER GENERATOR
"random-number-generator": {
 "sections": [
  {"h2": "How this random number generator works", "body":
   "Pick a range, choose how many numbers you need, and press **Generate**. Every whole number from *From* to *To* has the same chance of being chosen.\n\n" + RANDOM_NOTE +
   "\n\nTurning random bits into a number in your range is where many generators slip: scaling or using the remainder (modulo) makes some numbers very slightly more likely than others. Wheelova avoids this with **rejection sampling**: it draws a random value, throws it away if it falls in the small leftover zone that would cause bias, and draws again. Every whole number in your range therefore has exactly the same chance. For the details, see [how random number generators work](/guides/how-random-number-generators-work)."},
  {"h2": "Pseudo-random vs. true random — what's the difference?", "body":
   "There are two broad kinds of random number generator:\n\n"
   "| | Pseudo-random (PRNG) | True random (TRNG) |\n|---|---|---|\n"
   "| Source | A mathematical algorithm | A physical process (e.g. atmospheric noise) |\n"
   "| Speed | Very fast | Slower |\n"
   "| Repeatable? | Yes, if you know the starting seed | No |\n"
   "| Typical use | Simulations, games, everyday picks | Lotteries, some security uses |\n\n"
   "Ordinary PRNGs (like many programming languages' default `random()` functions) can be predicted if someone knows the seed. A **cryptographically secure** PRNG, like the one browsers expose through `crypto.getRandomValues()`, is designed so that past output does not let anyone predict the next number. For picking a winner, a seat number or a game move, that is more than enough."},
  {"h2": "Repeats or no repeats?", "body":
   "- **No repeats** works like drawing numbered tickets from a hat: once a number is drawn, it can't come up again in the same batch. Use it for raffles, seat assignments, test-question order, or choosing several winners. You can't ask for more unique numbers than the range contains — 1–10 has only ten.\n"
   "- **Repeats allowed** works like rolling a die again and again: every draw is independent, so the same number can appear twice. Use it for dice games, simulations and practice problems."},
  {"h2": "What are the odds? A quick reference", "body":
   "With one number drawn from a range, every number has a chance of **1 ÷ (size of the range)**:\n\n"
   "| Range | Numbers | Chance of any one number |\n|---|---|---|\n"
   "| 1–6 | 6 | 1 in 6 (16.7%) |\n| 1–10 | 10 | 1 in 10 (10%) |\n| 1–20 | 20 | 1 in 20 (5%) |\n| 1–50 | 50 | 1 in 50 (2%) |\n| 1–100 | 100 | 1 in 100 (1%) |\n| 1–1000 | 1,000 | 1 in 1,000 (0.1%) |\n\n"
   "**Repeats are more common than people expect.** If you draw numbers from 1–100 *with* repeats allowed, the chance that at least two match is about 10% after 5 draws, about 37% after 10 and about 87% after 20 — the same maths as the \"birthday problem\". If repeats would spoil your draw, tick **No repeats**."},
  {"h2": "Worked examples", "body":
   "**Raffle with 250 tickets, 3 prizes.** Set 1 to 250, How many = 3, tick No repeats, and press Generate once. Read the winners in order — first number for first prize, and so on — and announce that order before you press the button.\n\n"
   "**Pick a random student by roll number.** Class of 32: set 1 to 32, How many = 1. For a fresh number each time without repeats across the lesson, use the [Name Picker Wheel](/name-picker-wheel) with \"remove winner\" instead.\n\n"
   "**Four-digit PIN for a game or puzzle.** Set 1000 to 9999, How many = 1. (Don't use generated numbers for real bank or account PINs — let your bank's own system create those.)\n\n"
   "**Shuffle question order for a quiz with 15 questions.** Set 1 to 15, How many = 15, No repeats on, Sort off. The result is a random order of all 15 questions."},
  {"h2": "Ideas for using random numbers", "body":
   "- **Classrooms** — question numbers, page numbers, seating, maths warm-ups (\"multiply the two numbers you get\").\n"
   "- **Games** — replace a lost die (1–6) or a 20-sided die (1–20), pick a level, set a score target.\n"
   "- **Giveaways** — draw ticket numbers live on screen. For named entrants, the [Raffle Wheel](/raffle-wheel) shows the draw visually.\n"
   "- **Everyday picks** — which restaurant on a numbered list, which chore, which movie from a ranked watchlist."},
  {"h2": "Number generator or number wheel?", "body":
   "Use this generator when you want the answer fast, or need many numbers at once (up to 1,000 per click) that you can copy or sort. Use the [Random Number Wheel](/number-wheel) when people should watch the pick happen, for example a classroom draw on a projector or a live stream. Both give every number in the range the same chance."},
  {"h2": "When not to use it", "body":
   "This generator is right for games, teaching, raffles and everyday decisions. It is **not** a certified gaming or lottery system, and it should not replace audited draw software where the law requires it. It also isn't meant for generating passwords or encryption keys — use a password manager or your platform's key-generation tools for that."}
 ],
 "faq": [
  {"q": "How do I pick a random number between 1 and 100?", "a": "Tap the 1–100 button (or set From to 1 and To to 100), keep How many at 1, and press Generate."},
  {"q": "Can I generate numbers without repeats?", "a": "Yes. Tick \"No repeats\". Each number then appears at most once in that batch."},
  {"q": "How many numbers can I generate at once?", "a": "Up to 1,000 per click. With No repeats on, the limit is also the size of your range."},
  {"q": "Is this random number generator truly random?", "a": "It uses the browser's cryptographically secure pseudo-random generator (crypto.getRandomValues), which is unpredictable in practice. It is not a physical true-random device, but it is far stronger than ordinary random() functions."},
  {"q": "Why did I get the same number twice in a row?", "a": "With repeats allowed, each draw is independent, so repeats happen naturally — from 1–10, two identical numbers in a row happen about 1 time in 10. Tick No repeats to prevent it within a batch."},
  {"q": "Can I use negative numbers?", "a": "Yes. Any whole numbers work, for example -50 to 50."},
  {"q": "Can I sort the results?", "a": "Yes. Tick \"Sort results\" to list them from smallest to largest."},
  {"q": "Is it OK to use for a lottery?", "a": "Use it for informal draws and games. Official lotteries and regulated prize draws usually require certified systems and rules that vary by country."}
 ],
 "sources": [S_MDN, S_RANDOMORG],
},
# ---------------------------------------------------------------- YES OR NO
"yes-or-no-wheel": {
 "sections": [
  {"h2": "What is a yes or no wheel?", "body":
   "A yes or no wheel is a spinner with two equal halves — **Yes** and **No**. Each spin lands on one of them at random, so it works like a coin flip you can watch. You can also add options such as **Maybe** or **Ask again**, or change the odds by adding more slices.\n\n" + RANDOM_NOTE},
  {"h2": "How the odds work", "body":
   "Every slice on the wheel is the same size, so the chance of an answer is simply *its slices ÷ total slices*:\n\n"
   "| Wheel | Chance of Yes | Chance of No | Other |\n|---|---|---|---|\n"
   "| Yes, No | 50% | 50% | — |\n| Yes, No, Maybe | 33.3% | 33.3% | Maybe 33.3% |\n| Yes, Yes, No | 66.7% | 33.3% | — |\n| Yes, No, No | 33.3% | 66.7% | — |\n| Yes, No, Ask again | 33.3% | 33.3% | Ask again 33.3% |\n\n"
   "**Streaks are normal.** With a 50/50 wheel, three of the same answer in a row happens one time in four (the first spin can be anything; the next two have to match it). Ten spins with no streak of three at all is actually less likely than getting one."},
  {"h2": "Best of three, five or seven", "body":
   "If one spin feels too sudden, play a series: the first answer to win the majority decides. A best of three ends after two spins half the time. Best of five gives a more \"settled\" feeling for bigger choices. The odds stay 50/50 either way — the extra spins only change how the decision feels."},
  {"h2": "Using the wheel to find out what you really want", "body":
   "A random answer can still be useful when the choice isn't really random. Spin, then notice your first reaction:\n\n"
   "- **Relief** when it says \"No\"? You probably didn't want to do it.\n"
   "- **Disappointment** when it says \"No\"? You likely wanted \"Yes\" all along.\n\n"
   "This is a reflection trick, not science — but it often settles small decisions faster than another list of pros and cons."},
  {"h2": "Good questions for a yes or no wheel", "body":
   "**Everyday:** Should I order takeaway tonight? Do I go to the gym today? Watch one more episode?\n\n"
   "**Party and classroom games:** Does this team get a bonus point? Do we play another round? Does the next person sing or dance?\n\n"
   "**Group tie-breaks:** When a vote is split exactly in half, agree before spinning that everyone accepts the result.\n\n"
   "Keep the wheel for choices where both answers are acceptable. For decisions about health, money, safety or law, get real information or advice first."},
  {"h2": "We tested it: 1,000,000 yes or no spins", "body":
   "We ran Wheelova's real spin code 1,000,000 times on a two-entry wheel. **Yes and No each landed within 0.08% of the expected 500,000**, and the chi-square test found no sign of bias (p = 0.458). The same answer came up twice in a row 49.96% of the time, against the 50% you would expect, and the longest streak was 19 in a row. Long streaks are part of randomness, not a fault. Methods, statistics and raw data are in the [fairness study](/is-the-wheel-random)."},
  {"h2": "Yes or no wheel vs. coin flip", "body":
   "Both give a 50/50 answer. A wheel is easier to share on screen (classrooms, streams, video calls), can add a third option like Maybe, and can change the odds by adding slices — which a coin can't do. A physical coin is quicker when you're away from a screen, and the [Coin Flip](/coin-flip) gives you a coin on screen when you want heads or tails."},
  {"h2": "Other ways to decide", "body":
   "For more than two options, use the [Decision Wheel](/decision-wheel). For a surprise answer hidden behind question marks, try the [Mystery Wheel](/mystery-wheel). To pick a number instead, use the [Random Number Generator](/random-number-generator)."}
 ],
 "faq": [
  {"q": "Is the yes or no wheel 50/50?", "a": "Yes. With the default two entries, Yes and No each have an equal 50% chance. Adding or repeating entries changes the odds."},
  {"q": "Can I add a Maybe option?", "a": "Yes. Tap the \"Yes / No / Maybe\" preset, or type Maybe on a new line. Each option then has a 1 in 3 chance."},
  {"q": "How do I make Yes more likely?", "a": "Add Yes more than once. With Yes, Yes, No the chance of Yes is 2 in 3 (about 67%)."},
  {"q": "Why do I keep getting the same answer?", "a": "Streaks are a normal part of randomness. With a 50/50 wheel, three identical answers in a row happen about one time in four."},
  {"q": "Can I use it in a classroom or on a stream?", "a": "Yes. It runs in any browser, works full-width on a projector, and needs no sign-up."},
  {"q": "Should I use a wheel for important decisions?", "a": "Use it to break ties between options you are already happy with. For serious decisions — health, money, legal matters — get proper information or advice first."}
 ],
 "sources": [S_MDN],
},
# ---------------------------------------------------------------- NAME PICKER
"name-picker-wheel": {
 "sections": [
  {"h2": "A random name picker for classrooms, teams and events", "body":
   "Paste a list of names, spin, and the wheel picks one at random. Because everyone can watch the wheel turn, the choice is visibly fair — nobody can say the teacher or host played favourites. Turn on **Remove winner** and each person is picked only once until the list runs out.\n\n" + RANDOM_NOTE},
  {"h2": "Using random calling in class", "body":
   "Calling on students at random (sometimes called \"cold calling\") is a common way to spread participation beyond the few who always raise their hands. Research on it is promising but mixed. A 2023 study of community-college biology classes (Alvares et al., *CBE—Life Sciences Education*) found that students in classes using **warm** random calling reported participating more and saw more of their peers participating than students in volunteer-only classes. Students in those classes were not more likely to report anxiety that interfered with learning — but more of them did report frustration (about 16% vs. 6%). The study was observational and at one college, so the authors call the results promising rather than conclusive.\n\n"
   "\"Warm\" is the important word. In practice that usually means:\n\n"
   "1. **Give think time first.** Ask the question, wait, and let students jot or discuss an answer before you spin.\n"
   "2. **Let pairs answer together.** Spin for a pair or table group rather than a single student.\n"
   "3. **Allow a pass or a phone-a-friend.** A student can pass once and you come back to them.\n"
   "4. **Respond kindly to wrong answers.** Thank them and build on the attempt.\n"
   "5. **Tell the class why** you call at random: everyone's thinking counts, not just the fastest hands."},
  {"h2": "How to keep the draw fair", "body":
   "- **One line per person.** A name typed twice gets two slices and double the chance.\n"
   "- **Check spellings.** \"Jon\" and \"John\" become two different people on the wheel.\n"
   "- **Use Remove winner** when everyone should get exactly one turn.\n"
   "- **Remember streaks happen.** With Remove winner off, the same name can come up twice in a row — that's randomness, not a bug.\n\n"
   "In a class of 30 with Remove winner off, each spin gives every student a 1 in 30 chance — about 3.3%. With Remove winner on, the second spin is 1 in 29, then 1 in 28, and so on, so every student is guaranteed a turn by spin 30."},
  {"h2": "Ideas for a name wheel", "body":
   "**Classroom:** who answers next, presentation order, classroom jobs for the week, reading partners, who chooses the end-of-lesson game.\n\n"
   "**Office and meetings:** who speaks first in stand-up, who takes notes, who picks the next team lunch spot, secret-gift partners.\n\n"
   "**Events and streams:** door-prize winners, audience volunteers, viewer shout-outs. For prize draws with many entrants, the [Raffle Wheel](/raffle-wheel) explains how to run a fair, recorded draw."},
  {"h2": "Presentation order in one minute", "body":
   "Paste the class list, turn on **Remove winner**, and spin until the wheel is empty. The **Results** list keeps the order each name came up: that's your running order. Press **Copy** to paste it into your plan, or **CSV** to open it in a spreadsheet."},
  {"h2": "Save a list for each class", "body":
   "Teaching several classes? Type a name such as *Period 3* under **My saved wheels** and press **Save list**. You can keep up to 50 named lists and switch between them in one click. They are stored only in this browser, so on a new device, use a share link or paste the list again."},
  {"h2": "Picking groups instead of one person", "body":
   "To split the whole list into teams at once, use the [Random Team Generator](/random-team-generator). To create new names (for stories, games or examples) rather than pick from your own list, use the [Random Name Generator](/random-name-generator)."},
  {"h2": "Privacy", "body":
   "Names are saved in your own browser's storage on this device, not on our servers, and the wheel is masked from our analytics. They only leave your device if you create a **Share link**: the names travel inside that link, so anyone who has it can read them. For a class list, keep it on your device rather than posting the link publicly. To clear the names, press **Clear**, or clear your browser's site data."}
 ],
 "faq": [
  {"q": "How many names can I add?", "a": "As many as you like. Labels shrink as the list grows; up to about 50 names stay easy to read on a projector."},
  {"q": "Can I stop the same name being picked twice?", "a": "Yes. Turn on \"Remove winner after each spin\", or press \"Remove from wheel\" in the winner popup. If you remove someone by mistake, press Undo in the message that appears."},
  {"q": "Can I paste names from Excel or Google Sheets?", "a": "Yes. Copy a single column and paste it into the entry box — each cell becomes one line and one slice."},
  {"q": "Is random calling stressful for students?", "a": "It can be if it's done abruptly. Research suggests \"warm\" random calling — with think time, pair answers and the option to pass — increases participation without raising disruptive anxiety for most students."},
  {"q": "Can I use this as a wheel of names for a giveaway?", "a": "Yes. Enter each eligible person once, spin live, and turn on Remove winner for multiple prizes."},
  {"q": "Are the names I enter private?", "a": "Names are stored in your own browser on this device and are not sent to our servers. If you create a share link, the names are carried inside that link, so share it only with people who should see the list."}
 ],
 "sources": [S_CBE, S_MDN],
},
# ---------------------------------------------------------------- TEAM GENERATOR
"random-team-generator": {
 "sections": [
  {"h2": "How the random team generator works", "body":
   "Paste your names, choose either **the number of teams** or **the number of people per team**, and press Generate. The list is shuffled, then people are dealt into teams one at a time, like dealing cards. That keeps team sizes within one person of each other.\n\n" + RANDOM_NOTE},
  {"h2": "Number of teams or people per team?", "body":
   "- **Number of teams** — when the activity needs a fixed number of groups (\"four stations\", \"three breakout rooms\").\n"
   "- **People per team** — when the task works best at a certain size (\"pairs\", \"groups of four\"). The generator works out how many teams that makes.\n\n"
   "Quick reference for common class sizes:\n\n"
   "| People | Pairs | Groups of 3 | Groups of 4 | Groups of 5 |\n|---|---|---|---|---|\n"
   "| 20 | 10 × 2 | 7 teams (3,3,3,3,3,3,2) | 5 × 4 | 4 × 5 |\n"
   "| 24 | 12 × 2 | 8 × 3 | 6 × 4 | 5 teams (5,5,5,5,4) |\n"
   "| 25 | 13 teams (12 × 2, one 1) | 9 teams (7 × 3, two of 2) | 7 teams (4 × 4, three of 3) | 5 × 5 |\n"
   "| 28 | 14 × 2 | 10 teams (8 × 3, two of 2) | 7 × 4 | 6 teams (4 × 5, two of 4) |\n"
   "| 30 | 15 × 2 | 10 × 3 | 8 teams (6 × 4, two of 3) | 6 × 5 |\n\n"
   "When the numbers don't divide evenly, the generator spreads the extra people so no team is more than one person bigger than another. If a team of one appears (for example 25 people in pairs), move that person into any pair to make a three."},
  {"h2": "What random teams are good for — and what they aren't", "body":
   "Random teams are **fair in process**: nobody picks, nobody is chosen last, and friendship groups get mixed. That's ideal for classroom projects, workshops, social games and mixers.\n\n"
   "Random teams are **not balanced by skill**. For a competitive match, generate the teams, then swap one or two people by hand, or seed the strongest players first (put one strong player in each team, then generate the rest)."},
  {"h2": "Seeding: keep certain people apart or together", "body":
   "The generator doesn't know who should be split up, so do it in two steps:\n\n"
   "1. **Separate.** Remove the people who must be on different teams (for example, team captains or two friends who distract each other) and place one in each team yourself.\n"
   "2. **Generate the rest.** Paste the remaining names, generate, then add your placed people to the teams.\n\n"
   "To keep a pair together, paste them as one line (\"Ana & Ben\"). They'll be dealt as one entry — note that this makes their team one person larger."},
  {"h2": "Ideas", "body":
   "**Classroom:** project groups, lab partners, reading circles, debate sides, station rotation.\n\n"
   "**PE and sports:** fair sides for a match, relay teams, tournament brackets — then pick who starts with the [Yes or No Wheel](/yes-or-no-wheel) or a coin.\n\n"
   "**Work:** breakout rooms, workshop tables, hackathon teams, lunch-roulette groups.\n\n"
   "**Game nights:** quiz teams, partners for card games, escape-room squads."},
  {"h2": "Tips for running groups in class", "body":
   "- **Generate in front of the class** so students see the teams weren't hand-picked.\n"
   "- **Give each team a role list** (leader, scribe, timekeeper, reporter) and let teams pick roles, or spin for them with the [Name Picker Wheel](/name-picker-wheel).\n"
   "- **Re-generate for each new project** so students work with different people over a term."},
  {"h2": "Privacy", "body":
   "The names you paste are saved only in your own browser on this device, so they're there next time. Nothing is uploaded."}
 ],
 "faq": [
  {"q": "How do I make random pairs?", "a": "Choose \"People per team\" and enter 2. With an odd number of people, the last team has one person — move them into any pair to make a group of three."},
  {"q": "How do I split a class into 4 groups?", "a": "Paste the class list, choose \"Number of teams\", enter 4, and press Generate."},
  {"q": "Are the teams equal in size?", "a": "As equal as the numbers allow — no team is more than one person larger than any other."},
  {"q": "Can I balance teams by skill?", "a": "Not automatically. Place your strongest players in different teams first, then generate the rest, or swap a few people after generating."},
  {"q": "Can I name the teams?", "a": "Teams are numbered. Copy the results and rename them wherever you paste them."},
  {"q": "Can I pick one person instead of making teams?", "a": "Yes — use the Name Picker Wheel."},
  {"q": "Are the names saved?", "a": "Yes, in your own browser only, so the list is there next time. Nothing is uploaded."}
 ],
 "sources": [S_MDN],
},
# ---------------------------------------------------------------- LETTER GENERATOR
"random-letter-generator": {
 "sections": [
  {"h2": "How the random letter generator works", "body":
   "Each letter is one equal slice of the wheel. With all 26 letters, every letter has a **1 in 26** chance — about 3.8% — on each spin. Choose a preset (vowels, consonants, or A–Z without the hardest letters), or edit the list to make your own.\n\n" + RANDOM_NOTE},
  {"h2": "Fair for games, different from real English", "body":
   "On this wheel every letter is equally likely. In real English text, letters are very uneven. In Peter Norvig's count of about 744 billion words from Google Books, **E** makes up about 12.5% of all letters and **Z** under 0.1%:\n\n"
   "| Most common | Share of letters | Least common | Share of letters |\n|---|---|---|---|\n"
   "| E | 12.49% | Z | 0.09% |\n| T | 9.28% | Q | 0.12% |\n| A | 8.04% | J | 0.16% |\n| O | 7.64% | X | 0.23% |\n| I | 7.57% | K | 0.54% |\n\n"
   "First letters of words are different again — the same source notes that **T** is the most common first letter and that E starts words far less often than it appears overall. That's why letters like Q, X and Z make word games much harder: very few common words start with them."},
  {"h2": "Which preset should I use?", "body":
   "| Preset | Letters | Good for |\n|---|---|---|\n"
   "| A–Z | 26 | Alphabet practice, fair draws, codes |\n"
   "| Vowels | A, E, I, O, U | Phonics, building words, vowel-sound games |\n"
   "| Consonants | 21 | Blending practice, consonant-vowel-consonant words |\n"
   "| No Q, X, Z | 23 | Categories-style games where every letter must be playable |\n\n"
   "For an even gentler game, also remove J, K, V and Y by deleting them from the list."},
  {"h2": "Word games to play with a random letter", "body":
   "**Categories (Scattergories-style).** Spin a letter. Everyone writes an animal, a country, a food, a name and a job starting with it in 60 seconds. Unique answers score a point.\n\n"
   "**One-minute word sprint.** Spin a letter and list as many words as you can that start with it. Longer words score extra.\n\n"
   "**Story chain.** Each sentence of a group story must start with the spun letter. Spin again for every new sentence.\n\n"
   "**Alphabet scavenger hunt.** Find an object in the room — or in a picture book — that starts with the letter.\n\n"
   "**Name game.** Spin a letter and use the [Random Name Generator](/random-name-generator) for inspiration, or invent a character whose first and last names start with it."},
  {"h2": "For teachers: phonics and spelling", "body":
   "- **Letter-sound warm-up** — spin, say the letter name and its sound, then a word that starts with it.\n"
   "- **Spelling practice** — spin a letter and ask for a spelling-list word containing it.\n"
   "- **No repeats across a lesson** — turn on **Remove winner** so you work through the alphabet without repeating letters.\n"
   "- **Projector-friendly** — the wheel fills the screen width on a classroom display."},
  {"h2": "Other alphabets and characters", "body":
   "The wheel accepts any characters, one per line. You can make a wheel for another alphabet, a set of musical notes (A–G), Greek letters for maths, or digits and letters for a puzzle code."}
 ],
 "faq": [
  {"q": "Is every letter equally likely?", "a": "Yes, as long as each letter appears once in the list. Each of the 26 letters has a 1 in 26 (about 3.8%) chance per spin."},
  {"q": "Can I generate a random letter without repeats?", "a": "Yes. Turn on \"Remove winner after each spin\" so each letter comes up only once."},
  {"q": "How do I remove hard letters like Q, X and Z?", "a": "Tap the \"No Q, X, Z\" preset, or delete any letter from the list."},
  {"q": "Which letter is most common in English?", "a": "E — about 12.5% of letters in a large Google Books count. T is the most common first letter of words."},
  {"q": "Can I use another alphabet?", "a": "Yes. Type any letters or characters you like, one per line."},
  {"q": "Can I pick a vowel or a consonant?", "a": "Yes. Use the Vowels or Consonants preset."}
 ],
 "sources": [S_NORVIG, S_MDN],
},
}

# ================================================================ ROUND 2
S_NBER = {"title": "Levitt (2016), NBER Working Paper 22487 — Heads or Tails: The Impact of a Coin Toss on Major Life Decisions", "url": "https://www.nber.org/digest/oct16/change-or-not-change-just-flip-coin"}
S_UTMB = {"title": "UTMB Digital Accessibility — Color blindness", "url": "https://www.utmb.edu/accessibility/digital/100-days-of-a11y/100-days-article/days-of-a11y/2024/04/03/3.-color-blindness"}
S_UNM49 = {"title": "UN Statistics Division — Standard country or area codes (M49)", "url": "https://unstats.un.org/unsd/methodology/m49/"}
S_TNW = {"title": "The Next Web (June 2017) — Google adds a virtual fidget spinner to search", "url": "https://thenextweb.com/news/google-virtual-fidget-spinner-search"}
S_CMS = {"title": "CMS — Prize competitions and free prize draws: Gambling Commission guidance (UK)", "url": "https://cms.law/en/gbr/legal-updates/prize-competitions-and-free-prize-draws-new-guidance-1"}
S_AMOE = {"title": "Mondaq — The importance of a valid sweepstakes AMOE (US)", "url": "https://www.mondaq.com/unitedstates/dodd-frank-consumer-protection-act/1336530/the-importance-of-a-valid-sweepstakes-amoe"}

UPGRADES.update({
# ---------------------------------------------------------------- COLOR
"color-wheel": {
 "sections": [
  {"h2": "How the random color generator works", "body":
   "Each color on your list becomes one equal slice, painted in that real color. Spin, and the wheel stops on one at random; the popup shows the color name, a large swatch and its **hex code** (for example `#E53935` for red), so you can copy it straight into a design tool, a slide or a craft project.\n\n" + RANDOM_NOTE},
  {"h2": "Which colors are painted, and with which codes", "body":
   "These names are drawn in their real color. Type any of them, one per line:\n\n"
   "| Color | Hex | Color | Hex | Color | Hex |\n|---|---|---|---|---|---|\n"
   "| Red | `#E53935` | Orange | `#FB8C00` | Yellow | `#FDD835` |\n| Green | `#43A047` | Blue | `#1E88E5` | Indigo | `#3949AB` |\n| Violet | `#8E24AA` | Purple | `#7B1FA2` | Pink | `#EC407A` |\n| Brown | `#6D4C41` | Black | `#212121` | White | `#FAFAFA` |\n| Gray | `#9E9E9E` | Teal | `#00897B` | Cyan | `#00ACC1` |\n| Navy | `#1A237E` | Maroon | `#800000` | Gold | `#D4AF37` |\n| Lavender | `#B39DDB` | Mint | `#98E2C6` | Coral | `#FF7F6B` |\n\n"
   "Silver, beige, turquoise, magenta, olive, lime, peach and sky blue work too. Any other word still spins — it just uses the standard Wheelova colors instead of a real swatch."},
  {"h2": "What is a hex code?", "body":
   "A hex code describes a color for screens using three pairs of characters: the amount of **red**, **green** and **blue** light, each from `00` (none) to `FF` (full). `#FF0000` is pure red, `#000000` is black and `#FFFFFF` is white. Paste a hex code into Canva, Figma, PowerPoint, Google Slides or CSS to get exactly the same color. Printed colors (paint, fabric, ink) can look slightly different from the screen, so treat the code as a close guide for physical projects."},
  {"h2": "Which preset should I use?", "body":
   "| Preset | Colors | Chance of each | Good for |\n|---|---|---|---|\n"
   "| Rainbow | 7 | 1 in 7 (14.3%) | Kids' games, art lessons, the classic ROYGBIV order |\n"
   "| Basic colors | 12 | 1 in 12 (8.3%) | Scavenger hunts, outfit or theme days |\n"
   "| Primary | 3 | 1 in 3 (33.3%) | Early-years colour learning, quick team colours |\n"
   "| Pastels | 6 | 1 in 6 (16.7%) | Design prompts, party themes, nail or craft ideas |\n"
   "| Hair colors | 12 | 1 in 12 (8.3%) | Characters, avatars, cosplay and drawing prompts |\n\n"
   "The rainbow's seven colors come from Isaac Newton, who named seven bands in the spectrum — partly to match the seven notes of a musical scale. The real spectrum is continuous, which is why some people struggle to see a separate indigo."},
  {"h2": "Ideas for a random color", "body":
   "**Art and design.** Spin a main color for a drawing challenge, or spin twice for a two-color palette. Designers can use the hex code as a starting point and build lighter and darker shades around it.\n\n"
   "**Classroom.** \"Find something in the room that is this color\", color-word spelling, or sorting games for younger children.\n\n"
   "**Parties and teams.** Assign team colours, pick the colour theme for a birthday, or play \"wear something this colour tomorrow\".\n\n"
   "**Everyday.** Choose a nail polish, a phone wallpaper, a gift-wrap colour or the colour of the week."},
  {"h2": "Playing with people who are color-blind", "body":
   "Some players may not tell certain colors apart. As many as 1 in 12 men and about 1 in 200 women have some form of color vision deficiency, most often red–green. The wheel always shows the **color name** on each slice and in the popup, so nobody has to rely on the swatch alone. For games, avoid putting only red and green — or only blue and purple — on the same wheel."},
  {"h2": "Is this a color theory wheel?", "body":
   "No. This page picks a color at random. A color theory wheel shows how hues relate — complementary, analogous, triadic — and is used to build matching palettes. Use this tool when you want chance to choose, and a palette tool when you want colors that match."}
 ],
 "faq": [
  {"q": "How do I get a random color with its hex code?", "a": "Spin the wheel. The popup shows the color name, a swatch and its hex code, ready to copy."},
  {"q": "Can I add my own colors?", "a": "Yes. Type any color name on a new line. Names in the table above are painted in their real color."},
  {"q": "Is each color equally likely?", "a": "Yes, as long as each color appears once. With the 7 rainbow colors, each has a 1 in 7 chance."},
  {"q": "Can I pick colors without repeats?", "a": "Yes. Turn on \"Remove winner after each spin\" so each color is used once."},
  {"q": "Why does indigo look so close to blue?", "a": "The spectrum is continuous; Newton named seven bands partly to match the musical scale. Indigo sits between blue and violet and is hard for many people to see as separate."},
  {"q": "Will the hex code match my paint or fabric?", "a": "Closely, but not exactly. Screens mix light while paint and ink mix pigment, so printed colors can look slightly different."}
 ],
 "sources": [S_UTMB, S_MDN],
},
# ---------------------------------------------------------------- COUNTRY
"random-country-generator": {
 "sections": [
  {"h2": "How the random country generator works", "body":
   "Every country on the list is one equal slice of the wheel. With all 193 countries, each one has a 1 in 193 chance (about 0.5%) on every spin. Pick a region to narrow it down, or turn on **Remove winner** to work through countries without repeats.\n\n" + RANDOM_NOTE},
  {"h2": "Which countries are on the wheel?", "body":
   "The default list is the **193 member states of the United Nations**, grouped by the UN's M49 regions. The UN also has two **observer states** — the Holy See (Vatican City) and the State of Palestine — which aren't on the default list. Some places that govern themselves but aren't UN members, such as Taiwan and Kosovo, aren't included either.\n\n"
   "There is no single official answer to \"how many countries are there?\" — it depends on who is counting. If your game or lesson needs a different list, type extra names in or delete ones you don't want."},
  {"h2": "Odds by region", "body":
   "Because regions have different numbers of countries, spinning **all 193** doesn't give each region the same chance:\n\n"
   "| Region (UN M49) | Countries | Chance a spin lands here |\n|---|---|---|\n"
   "| Africa | 54 | 28.0% |\n| Asia | 47 | 24.4% |\n| Europe | 43 | 22.3% |\n| Americas | 35 | 18.1% |\n| Oceania | 14 | 7.3% |\n\n"
   "If you want every continent to have an equal chance, spin a region first — make a quick wheel with the five region names — then use that region's preset."},
  {"h2": "Why some countries are in \"unexpected\" regions", "body":
   "The UN grouping follows statistical convention, not everyday usage. On this wheel **Cyprus, Turkey, Armenia, Azerbaijan and Georgia** are in Asia; **Russia** is in Europe; **Egypt** is in Africa; and the **Americas** covers North, Central and South America plus the Caribbean together. The wheel follows the UN so the lists are consistent and checkable."},
  {"h2": "Geography games and lesson ideas", "body":
   "**Map hunt.** Spin a country; the first person to find it on a map scores a point. Make it harder by hiding labels.\n\n"
   "**Capital, flag, language.** Spin, then name the capital, describe the flag and name a main language. One point each.\n\n"
   "**Twenty questions.** One person spins secretly and the others ask yes-or-no questions to guess the country.\n\n"
   "**Research cards.** Each student spins a country and makes a one-page fact card: population, currency, a famous landmark, a traditional food.\n\n"
   "**Around the world in a term.** Turn on Remove winner and spin one country per lesson so the class never repeats."},
  {"h2": "Travel and food ideas", "body":
   "- **Dream-trip planning** — spin for a destination, then research the best time to visit and three things to see.\n"
   "- **Cooking challenge** — cook a dish from the country you land on; spin again if ingredients are impossible to find.\n"
   "- **Film or book club** — watch a film or read a book from the spun country this month.\n"
   "- **Language taster** — learn \"hello\" and \"thank you\" in a main language of the country."},
  {"h2": "Related tools", "body":
   "For US states instead of countries, use the [Random State Generator](/random-state-generator). To split a class into groups that each research a country, use the [Random Team Generator](/random-team-generator)."}
 ],
 "faq": [
  {"q": "How many countries are on the wheel?", "a": "All 193 UN member states when \"All 193 countries\" is selected."},
  {"q": "Why isn't Taiwan, Kosovo or Palestine on the list?", "a": "The default list uses UN membership. Palestine and the Holy See are UN observer states; Taiwan and Kosovo aren't UN members. You can add any of them by typing the name on a new line."},
  {"q": "Can I pick a random country from one continent?", "a": "Yes. Choose Africa, Americas, Asia, Europe or Oceania above the list."},
  {"q": "Does each continent have the same chance?", "a": "Not when spinning all 193 — Africa has the most countries (28% of spins), Oceania the fewest (7.3%). Spin a region first if you want equal chances."},
  {"q": "Can I avoid getting the same country twice?", "a": "Yes. Turn on \"Remove winner after each spin\"."},
  {"q": "Why is Turkey listed in Asia?", "a": "The wheel follows the UN M49 regions, which place Turkey, Cyprus, Armenia, Azerbaijan and Georgia in Western Asia."}
 ],
 "sources": [S_UNM49, S_MDN],
},
# ---------------------------------------------------------------- SPINNER
"spinner": {
 "sections": [
  {"h2": "A simple online spinner", "body":
   "Choose 2 to 20 numbered slices and spin. It works like the cardboard spinner in a board game — but it can't bend, wobble or favour one side, and it keeps a list of every result. Type words into the entry box to turn it into a custom spinner for names, tasks or prizes.\n\n" + RANDOM_NOTE},
  {"h2": "Looking for the spinner from Google search?", "body":
   "In 2017 Google added a small spinner to its search results, with a fidget-spinner mode and a number mode. This page is an independent alternative to that idea, not Google's tool. It adds a few things a quick search widget doesn't: up to 20 slices, your own words instead of numbers, a results history, sound on or off, fullscreen for a classroom projector, and a share link."},
  {"h2": "Odds for each spinner size", "body":
   "Every slice is the same size, so each number has a chance of **1 ÷ slices**. The last column shows how many spins it takes, on average, before every number has come up at least once — handy for games where everyone needs a turn:\n\n"
   "| Slices | Chance per number | Average spins to see every number |\n|---|---|---|\n"
   "| 2 | 50% | 3 |\n| 4 | 25% | 8.3 |\n| 6 | 16.7% | 14.7 |\n| 8 | 12.5% | 21.7 |\n| 10 | 10% | 29.3 |\n| 20 | 5% | 72 |\n\n"
   "That last column surprises people: with a six-slice spinner it typically takes about 15 spins, not 6, before all six numbers appear. If everyone must get a turn quickly, turn on **Remove winner** instead."},
  {"h2": "Spinner vs. dice", "body":
   "A 6-slice spinner gives exactly the same odds as a standard die: 1 in 6 for each number. A spinner is easier to see on a shared screen and can't roll off the table, and you can make sizes that dice don't come in — a 5-slice or 7-slice spinner, for example. For two dice added together, though, a single spinner isn't the same: totals like 7 are more common than 2 or 12. Spin twice and add the results to copy two dice."},
  {"h2": "Ways to use the spinner", "body":
   "**Board games.** Replace a lost spinner or die. Snakes and Ladders, Twister-style games and homemade board games all work.\n\n"
   "**Classroom.** Spin a question number from a worksheet, a page number, a times table, or which group presents next.\n\n"
   "**Fitness.** Spin for the number of reps, rounds or minutes. Write exercise names in the entry box for a workout spinner.\n\n"
   "**Family decisions.** Number the options — which film, which chore, who goes first — and spin."},
  {"h2": "Need bigger numbers?", "body":
   "For ranges like 1–100 as a wheel, use the [Random Number Wheel](/number-wheel). For one or many numbers as a list — with or without repeats — use the [Random Number Generator](/random-number-generator)."}
 ],
 "faq": [
  {"q": "How many slices can the spinner have?", "a": "Choose 2 to 20 from the menu. For more, type your own entries into the list."},
  {"q": "Is this Google's spinner?", "a": "No. It's an independent spinner that works the same basic way, with extra options such as words, history and fullscreen."},
  {"q": "Is a 6-slice spinner the same as a die?", "a": "Yes for a single die — each number has a 1 in 6 chance. For two dice added together, spin twice and add the results."},
  {"q": "Can I put words on the spinner?", "a": "Yes. Type anything into the entry box, one per line, and each line becomes a slice."},
  {"q": "Does it work on phones?", "a": "Yes. It runs in any modern mobile browser with no app to install."},
  {"q": "Is the spinner random?", "a": "Yes. The stop point is chosen with your browser's cryptographically secure random generator, and each spin is independent."}
 ],
 "sources": [S_TNW, S_MDN],
},
# ---------------------------------------------------------------- RAFFLE
"raffle-wheel": {
 "sections": [
  {"h2": "How the raffle wheel works", "body":
   "Each line on the list is one entry and one equal slice. Spin to draw a winner; with **Remove winner** on, that entry leaves the wheel so it can't win again. The **Results** list records every winner in order for the session.\n\n" + RANDOM_NOTE},
  {"h2": "Run a fair draw in six steps", "body":
   "1. **Write the rules first.** Who can enter, how many entries each person gets, the closing time, the prizes and how winners will be contacted.\n"
   "2. **Close entries** at the stated time, then build the list. Remove duplicates and anyone who doesn't qualify.\n"
   "3. **Say the numbers out loud.** \"We have 214 valid entries and 3 prizes.\"\n"
   "4. **Announce the prize order** before the first spin — smallest prize first, or grand prize first.\n"
   "5. **Spin live** on screen, in a stream, or on a recorded video, with Remove winner on.\n"
   "6. **Keep a record.** Screenshot the entry count, then press **CSV** under Results to save the winners in the order they were drawn. Keep both until prizes are delivered.\n\n"
   "If a winner doesn't respond within the time in your rules, spin again for a replacement and record that too."},
  {"h2": "Tickets or names?", "body":
   "- **One entry each:** paste names, one per line.\n"
   "- **Multiple tickets:** paste **ticket numbers**, not names. Someone with five tickets then has five slices — exactly the odds they paid for. The \"Tickets 1–100\" preset gives you numbered lines to start from.\n\n"
   "For very large draws (thousands of tickets), the [Random Number Generator](/random-number-generator) can draw several winning ticket numbers in one click with No repeats on."},
  {"h2": "What are my chances of winning?", "body":
   "With equal entries and no repeat winners, the chance of winning at least one prize is:\n\n"
   "| Entries in the draw | Your tickets | Prizes | Your chance |\n|---|---|---|---|\n"
   "| 100 | 1 | 1 | 1.0% |\n| 100 | 3 | 1 | 3.0% |\n| 100 | 3 | 3 | 8.8% |\n| 100 | 10 | 3 | 27.3% |\n| 250 | 5 | 1 | 2.0% |\n| 250 | 5 | 3 | 5.9% |\n| 500 | 20 | 5 | 18.5% |\n\n"
   "More prizes help everyone a little, but buying more tickets is the only thing that raises *your* share relative to others."},
  {"h2": "Social media giveaways", "body":
   "1. Export or copy the comments or entries (most platforms and tools let you copy usernames).\n"
   "2. Remove duplicates, the host's own account, and entries that don't meet your rules (for example, missing a required tag).\n"
   "3. Paste the usernames here, one per line, and spin live — a screen recording is the easiest proof.\n"
   "4. Check the winner still meets the rules before announcing.\n\n"
   "Each platform has its own promotion rules, and some require you to state that the giveaway isn't sponsored or endorsed by them. Read them before you post."},
  {"h2": "Is a random draw legal?", "body":
   "A fair wheel makes the **pick** fair; it doesn't make the **promotion** legal. Rules depend on your country:\n\n"
   "- In the **United States**, a promotion that combines a prize, chance and a required payment is generally treated as an illegal lottery. That's why sweepstakes usually offer a free \"alternative method of entry\" and say \"no purchase necessary\".\n"
   "- In the **United Kingdom**, the Gambling Commission's guidance says free prize draws must offer a genuinely free entry route that is publicised and treated equally with paid entries; otherwise the draw may be a lottery that needs a licence.\n"
   "- Charity raffles often have their own rules and registration requirements.\n\n"
   "This is general information, not legal advice. For a business promotion with valuable prizes, check local rules or ask a professional."}
 ],
 "faq": [
  {"q": "How many entries can the raffle wheel handle?", "a": "Hundreds work well. Labels shrink as the list grows; for thousands of tickets, the Random Number Generator is easier."},
  {"q": "How do I draw several winners?", "a": "Turn on \"Remove winner\" and spin once per prize, in the order you announced."},
  {"q": "Should I enter names or ticket numbers?", "a": "Names when everyone has one entry; ticket numbers when people can have more than one, so each ticket gets its own slice."},
  {"q": "Can people verify the result?", "a": "Spin live or record your screen, and keep a screenshot of the entry count and the Results list. Verifiable draw receipts are planned but not available yet."},
  {"q": "What if a winner doesn't reply?", "a": "Follow your published rules: after the deadline, spin again for a replacement and keep a record of it."},
  {"q": "Does using a wheel make my giveaway legal?", "a": "No. The wheel makes the pick fair, but giveaway and lottery rules depend on your country and platform. Check them before you launch."}
 ],
 "sources": [S_AMOE, S_CMS, S_MDN],
},
# ---------------------------------------------------------------- DECISION
"decision-wheel": {
 "sections": [
  {"h2": "How the decision wheel works", "body":
   "Put your options on the wheel — anything from restaurants to weekend plans — and spin. Every option is an equal slice, so each has the same chance. Use the presets for common choices, or type your own.\n\n" + RANDOM_NOTE},
  {"h2": "Does letting chance decide actually help?", "body":
   "There is some interesting evidence. In a 2016 study, economist Steven Levitt invited people who were stuck on a decision to flip a virtual coin on his website, with heads meaning \"make the change\". Over 20,000 flips were recorded, and participants were surveyed two and six months later. People who got heads were about **25% more likely** to make the change. And people who made a change — quitting a job, ending a relationship, breaking a habit — reported being happier six months later than those who stayed put.\n\n"
   "The study has limits: participants were volunteers from a website, and happiness was self-reported. But it suggests that when people are genuinely torn, a random nudge can help them act — and that many of us wait too long before making a change."},
  {"h2": "When to use a decision wheel — and when not to", "body":
   "| Good fit | Not a good fit |\n|---|---|\n"
   "| Every option is acceptable | One option is clearly better on the facts |\n"
   "| You've spent longer deciding than the choice deserves | The decision affects health, safety, money or the law |\n"
   "| A group can't agree and needs a fair tie-break | Someone would be harmed by one of the outcomes |\n"
   "| You want to find out what you really prefer | You need a reason you can explain later |"},
  {"h2": "Five ways to decide better with a wheel", "body":
   "1. **Only add options you'd accept.** If you'd refuse an outcome, take it off before spinning.\n"
   "2. **Weight what matters.** Enter a favourite twice to double its chance.\n"
   "3. **Use the disappointment test.** If the result makes you hope for a re-spin, you've learned which option you actually wanted — go with that.\n"
   "4. **Agree before you spin.** In a group, everyone agrees to accept the result first. That's what makes it fair.\n"
   "5. **Narrow it down.** With many options, turn on Remove winner and spin to *eliminate* until two are left, then spin once more."},
  {"h2": "Popular decision wheels", "body":
   "**What to eat:** pizza, burger, biryani, sushi, tacos, pasta, salad, noodles — or your local favourites.\n\n"
   "**What to watch:** comedy, action, drama, horror, sci-fi, romance, animation, documentary.\n\n"
   "**Weekend plans:** stay in, eat out, hike, visit friends, shopping, movie night.\n\n"
   "**Who does it:** names of housemates or family members for chores, driving or paying.\n\n"
   "For a single question, the [Yes or No Wheel](/yes-or-no-wheel) is quicker. For hidden outcomes, try the [Mystery Wheel](/mystery-wheel)."},
  {"h2": "Decision wheel for groups and teams", "body":
   "Teams use decision wheels to choose who presents first, which task to tackle next, or where to go for a team lunch. Share your screen, spin, and the result is visible to everyone — no one can claim the choice was rigged. To divide people into groups rather than choose an option, use the [Random Team Generator](/random-team-generator)."}
 ],
 "faq": [
  {"q": "How does a decision wheel help me decide?", "a": "It breaks ties between options you'd accept, saves time, and your reaction to the result often shows which option you really wanted."},
  {"q": "Can I make one option more likely?", "a": "Yes. Enter it more than once — each copy is another equal slice."},
  {"q": "Is there evidence that random decisions help?", "a": "A 2016 study by Steven Levitt found people who were nudged by a coin flip into making a change reported being happier six months later. It used volunteers and self-reported happiness, so treat it as suggestive."},
  {"q": "How many options can I add?", "a": "As many as you like, but 3–12 options are easiest to read and decide between."},
  {"q": "Is it fair for a group decision?", "a": "Yes, if everyone agrees the list and to accept the result before spinning. The result is chosen at random and everyone can watch."},
  {"q": "Should I use it for big life decisions?", "a": "Use it to break a deadlock between options you're genuinely happy with. For decisions about health, money or legal matters, get proper information or advice first."}
 ],
 "sources": [S_NBER, S_MDN],
},
})

# ================================================================ ROUND 3
S_SSA = {"title": "U.S. Social Security Administration — Olivia and Liam remain most popular baby names for 2024", "url": "https://www.ssa.gov/blog/en/posts/2025-05-09.html"}
S_CENSUS_NAMES = {"title": "U.S. Census Bureau — Frequently occurring surnames from the 2010 Census", "url": "https://census.gov/topics/population/genealogy/data/2010_surnames.html"}
S_CENSUS_REG = {"title": "U.S. Census Bureau — Census regions and divisions", "url": "https://www2.census.gov/geo/pdfs/maps-data/maps/reference/us_regdiv.pdf"}
S_NFL = {"title": "NFL.com — Teams", "url": "https://www.nfl.com/teams/"}
S_NBA = {"title": "NBA.com — Teams", "url": "https://www.nba.com/teams"}
S_MLB = {"title": "MLB.com — Teams", "url": "https://www.mlb.com/team"}

def _draft(n, league):
    return ("Use **Remove winner** so every person gets a different team. With " + str(n) + " teams and Remove winner off, repeats come quickly — "
            "on average it takes about " + {32: "130", 30: "120"}[n] + " spins before every team has come up at least once. With Remove winner on, "
            "it takes exactly " + str(n) + ". For a draft order, first spin the managers' names on the [Name Picker Wheel](/name-picker-wheel), then spin " + league + " teams in that order.")

UPGRADES.update({
# ---------------------------------------------------------------- LUCKY
"lucky-wheel": {
 "sections": [
  {"h2": "How the lucky wheel works", "body":
   "Every prize you add is one equal slice. Spin, and the wheel stops on a prize at random. To make a prize rarer or more common, change how many slices it has — that's the only lever, and it's completely transparent to players.\n\n" + RANDOM_NOTE},
  {"h2": "Design your odds", "body":
   "The chance of a prize is **its slices ÷ total slices**. Some example setups:\n\n"
   "| Wheel | Grand prize chance | Try again chance |\n|---|---|---|\n"
   "| 8 slices, 1 grand prize | 1 in 8 (12.5%) | — |\n"
   "| 8 slices, 1 grand prize, 2 try again | 12.5% | 25% |\n"
   "| 12 slices, 1 grand prize, 4 try again | 8.3% | 33.3% |\n"
   "| 20 slices, 1 grand prize, 6 try again | 5% | 30% |\n\n"
   "A good rule of thumb for events: keep \"try again\" under a third of the wheel, so most spins still feel like a win."},
  {"h2": "Budgeting prizes for an event", "body":
   "Expected prize use is simple: **spins × chance**. If 200 people spin a wheel where \"Free drink\" is 2 of 8 slices (25%), expect about 50 free drinks — but plan for some extra, because randomness can run above average. With Remove winner on, each prize can be won only once, which caps your cost exactly but changes the odds as prizes disappear."},
  {"h2": "Lucky wheel ideas", "body":
   "**Shops and market stalls:** small discounts, free samples, a mystery bag, one rare voucher.\n\n"
   "**Classrooms:** homework pass, choose the music, line leader, sit anywhere, extra break minutes.\n\n"
   "**Birthday parties:** party favours, silly forfeits, who opens the next present.\n\n"
   "**Streams and online events:** shout-outs, small prizes, viewer-chosen challenges. Use **Embed** to put the wheel on your page or into OBS."},
  {"h2": "Being fair to players", "body":
   "- **Show the wheel before anyone spins**, so players can see every prize and how many slices each has.\n"
   "- **Don't change the wheel mid-event** without telling people.\n"
   "- **Real prizes = real rules.** For giveaways open to the public, check local promotion and sweepstakes rules first. See the [Raffle Wheel](/raffle-wheel) guide for more on fair draws."},
  {"h2": "Not affiliated with any TV show", "body":
   "Wheelova is an independent random wheel you fill with your own prizes. It isn't connected to any game show, casino or brand."}
 ],
 "faq": [
  {"q": "How do I make the grand prize rare?", "a": "Add more slices of other prizes or \"Try again\". With one grand prize among 20 slices, the chance is 5%."},
  {"q": "Can I remove a prize once it's won?", "a": "Yes. Press \"Remove from wheel\" in the winner popup, or turn on \"Remove winner after each spin\"."},
  {"q": "How many of each prize will I give away?", "a": "On average, number of spins × chance. 200 spins on a 25% prize means about 50 — plan for a few extra."},
  {"q": "Can I put the lucky wheel on my website or stream?", "a": "Yes. Press Embed to get code for a website or an OBS browser source."},
  {"q": "Is this the same as Wheel of Fortune?", "a": "No. Wheelova is a free random wheel you fill with your own prizes; it isn't connected to any TV show."}
 ],
 "sources": [S_MDN],
},
# ---------------------------------------------------------------- MYSTERY
"mystery-wheel": {
 "sections": [
  {"h2": "How the mystery wheel works", "body":
   "It's a normal random wheel with the labels hidden. Every slice shows **?**, so players can't see where the good or bad outcomes sit. When the wheel stops, the popup reveals the result.\n\n" + RANDOM_NOTE},
  {"h2": "Why hide the outcomes?", "body":
   "On a visible wheel, players watch the pointer slow down and know what's coming a second early. Hiding the labels keeps the suspense until the reveal — which is the whole fun of a challenge wheel, a prize reveal or a game-show moment in class. The odds don't change: every slice still has an equal chance."},
  {"h2": "Set it up without spoiling it", "body":
   "1. Type the outcomes into the list **before** sharing your screen or turning the screen toward players.\n"
   "2. Press **Shuffle** so even you don't know the order.\n"
   "3. Scroll so only the wheel is visible, or press the **fullscreen** button.\n"
   "4. Spin. The result appears only in the popup."},
  {"h2": "Mystery wheel ideas", "body":
   "**Party challenges:** sing a chorus, do an impression, swap seats, tell a joke, free pass.\n\n"
   "**Classroom:** hidden quiz questions, a mystery reward, a surprise brain-break activity, which topic comes next.\n\n"
   "**Date night or weekends:** hidden activities or restaurants — spin to find out where you're going.\n\n"
   "**Streams:** viewers spin a mystery challenge or prize; add it to OBS with **Embed**."},
  {"h2": "Mix good and bad on purpose", "body":
   "A mystery wheel works best with a mix: a few great outcomes, a few silly ones and a couple of \"free pass\" slices. If one outcome would genuinely upset someone, leave it off — random doesn't mean anything goes. For classes and kids, keep every slice age-appropriate."}
 ],
 "faq": [
  {"q": "Can players see the entries?", "a": "Not on the wheel — slices show \"?\". The entry list below the wheel still shows them, so set it up before players look or use fullscreen."},
  {"q": "Does hiding the labels change the odds?", "a": "No. Every slice still has an equal chance; only the labels are hidden."},
  {"q": "Can I remove an outcome once it's revealed?", "a": "Yes. Press \"Remove from wheel\" or turn on \"Remove winner after each spin\"."},
  {"q": "Can I share a mystery wheel?", "a": "Yes. Share link and Embed keep the slices hidden for whoever opens them."}
 ],
 "sources": [S_MDN],
},
# ---------------------------------------------------------------- NUMBER WHEEL
"number-wheel": {
 "sections": [
  {"h2": "How the number wheel works", "body":
   "Choose a range, and every whole number in it becomes one equal slice. Spin, and the wheel stops on one at random. It's the visual version of a random number generator — better when people are watching, like a raffle, a bingo call or a classroom game.\n\n" + RANDOM_NOTE},
  {"h2": "Number wheel or number generator?", "body":
   "| Use the number wheel when… | Use the [number generator](/random-number-generator) when… |\n|---|---|\n"
   "| People are watching the draw | You just need the result |\n"
   "| The range is up to a few hundred | The range is huge (e.g. 1–1,000,000) |\n"
   "| You draw one number at a time | You want many numbers at once |\n"
   "| The spin itself is part of the fun | You want to copy a list |"},
  {"h2": "Odds and repeats", "body":
   "Each number has a chance of **1 ÷ (size of the range)**: 10% on 1–10, 1% on 1–100.\n\n"
   "- **Remove winner off:** numbers can repeat, like rolling a die. Repeats come sooner than people expect.\n"
   "- **Remove winner on:** each number appears once, like drawing tickets from a hat — the right choice for raffles and bingo.\n\n| Range | Slices | Chance per spin | Chance a given number comes up at least once in 10 spins (repeats allowed) |\n|---|---|---|---|\n| 1–6 | 6 | 16.7% | 83.8% |\n| 1–10 | 10 | 10% | 65.1% |\n| 1–20 | 20 | 5% | 40.1% |\n| 1–50 | 50 | 2% | 18.3% |\n| 1–100 | 100 | 1% | 9.6% |\n\nThe last column is 1 − (1 − 1/n)¹⁰. Every slice is the same size, and the winner is chosen by a random stopping angle; we tested that spin code over 1,000,000 spins per wheel in the [fairness study](/is-the-wheel-random)."},
  {"h2": "Bingo caller", "body":
   "- **US-style bingo** uses 75 numbers: set From 1, To 75.\n"
   "- **UK-style bingo** uses 90 numbers: set From 1, To 90.\n\n"
   "Turn **Remove winner** on so no number is called twice, and keep the Results list visible as your called-numbers board. Any single number has about a 6.7% chance of appearing in the first five calls of a 75-ball game."},
  {"h2": "Classroom ideas", "body":
   "**Times tables:** spin two numbers from 1–12 and multiply.\n\n"
   "**Place value:** spin 0–9 three times to build a three-digit number.\n\n"
   "**Rounding and estimating:** spin 1–1,000 and round to the nearest ten or hundred.\n\n"
   "**Student numbers:** give each student a number and spin to choose who answers — or use the [Name Picker Wheel](/name-picker-wheel) with real names."},
  {"h2": "Make your own number lists", "body":
   "The entry box accepts any numbers, one per line. Use only even numbers, negative numbers (−10 to 10), decimals for a measurement game, or a custom list like seat numbers. Up to 500 numbers can be generated with the From/To fields."}
 ],
 "faq": [
  {"q": "What is the biggest range I can use?", "a": "Up to 500 numbers in one wheel (for example 1–500). For bigger ranges, use the Random Number Generator."},
  {"q": "Can I use it as a bingo caller?", "a": "Yes. Set 1–75 or 1–90, turn on Remove winner, and spin for each call."},
  {"q": "Can I use negative numbers or skip numbers?", "a": "Yes. Type any numbers you want into the entry box, one per line."},
  {"q": "Is every number equally likely?", "a": "Yes, as long as each number appears once. Slices are equal and the stop point is random."},
  {"q": "Can I draw several numbers in a row without repeats?", "a": "Yes. Turn on \"Remove winner after each spin\" and keep spinning."}
 ],
 "sources": [S_MDN],
},
# ---------------------------------------------------------------- NAME GENERATOR
"random-name-generator": {
 "sections": [
  {"h2": "How the random name generator works", "body":
   "Choose female, male or any names, how many you want, and whether to add a last name. Each click draws first names and surnames at random from Wheelova's built-in lists, with no duplicates in a single batch.\n\n" + RANDOM_NOTE},
  {"h2": "Name generator vs. name picker", "body":
   "This page **creates** names. If you already have a list of real people — a class, a team, giveaway entrants — and want to pick one of them, use the [Name Picker Wheel](/name-picker-wheel) instead."},
  {"h2": "Where the names come from", "body":
   "The first-name lists focus on names that are common in English-speaking countries today, plus widely used South Asian, Middle Eastern and East Asian names. Many of them — Olivia, Emma, Mia, Sophia, Liam, Noah, Oliver, James, Lucas — appear in the U.S. Social Security Administration's most popular baby names for 2024, where Olivia and Liam were number one.\n\n"
   "The surname list starts with the most common surnames in the 2010 U.S. Census — Smith, Johnson, Williams, Brown, Jones and Garcia — and adds common surnames from other countries. The lists are illustrative: they're built to produce realistic-sounding names, not to reflect how often each name occurs in a population."},
  {"h2": "Ideas", "body":
   "**Writers:** names for side characters, especially when you need a lot of them. Generate ten and pick the one that fits.\n\n"
   "**Games and role-play:** quick names for NPCs, players or characters in a tabletop campaign.\n\n"
   "**Teachers:** names for word problems and examples, so worksheets don't use real students.\n\n"
   "**Developers and designers:** placeholder names for mock-ups, demos and test data — clearly fake, but realistic."},
  {"h2": "A note on real people", "body":
   "Generated full names are random combinations, but some will match real people. Don't use a generated name to imply that a real person said or did something, and don't use generated names to impersonate anyone."}
 ],
 "faq": [
  {"q": "Can I generate full names?", "a": "Yes. Keep \"Add last name\" ticked to get first and last names."},
  {"q": "How many names can I generate at once?", "a": "Up to 100 per click, with no duplicates in a single batch."},
  {"q": "Can I filter by gender?", "a": "Yes — choose female, male or any."},
  {"q": "Are these real people's names?", "a": "They're random combinations of common first names and surnames. Some may match real people by coincidence."},
  {"q": "What were the most popular baby names in 2024?", "a": "In the U.S., Olivia and Liam, according to the Social Security Administration."},
  {"q": "Can I pick a name from my own list?", "a": "Yes — use the Name Picker Wheel."}
 ],
 "sources": [S_SSA, S_CENSUS_NAMES, S_MDN],
},
# ---------------------------------------------------------------- STATE
"random-state-generator": {
 "sections": [
  {"h2": "How the random state generator works", "body":
   "All 50 US states are on the wheel, one equal slice each — a 1 in 50 (2%) chance per spin. Choose a region to narrow it down, or add Washington, D.C. with the \"50 states + DC\" preset.\n\n" + RANDOM_NOTE},
  {"h2": "The four Census regions", "body":
   "The regions follow the U.S. Census Bureau. Because they have different numbers of states, spinning all 50 doesn't give each region the same chance:\n\n"
   "| Region | States | Chance a spin lands here |\n|---|---|---|\n"
   "| South | 16 | 32% |\n| West | 13 | 26% |\n| Midwest | 12 | 24% |\n| Northeast | 9 | 18% |\n\n"
   "Delaware, Maryland and West Virginia are in the **South** in the Census grouping, which surprises some people."},
  {"h2": "Is Washington, D.C. a state?", "body":
   "No. Washington, D.C. is a federal district, not a state, so it isn't on the default wheel. Use the \"50 states + DC\" preset if your game counts it. US territories such as Puerto Rico and Guam aren't included either — type them in if you need them."},
  {"h2": "Geography games and lessons", "body":
   "**State capitals:** spin a state and name its capital. Keep score over ten rounds.\n\n"
   "**Neighbours:** spin a state and list every state that borders it.\n\n"
   "**Fact cards:** each student spins a state and researches its nickname, flag, largest city and one famous landmark.\n\n"
   "**50-state challenge:** turn on Remove winner and spin one state per lesson until all 50 are covered."},
  {"h2": "Road trips and travel", "body":
   "- **Next destination:** spin for a road-trip state, or spin within your region for a shorter trip.\n"
   "- **License-plate game:** spin a state and see who spots its plate first.\n"
   "- **Bucket list:** remove states you've visited from the list and spin for the next one."}
 ],
 "faq": [
  {"q": "Is Washington, D.C. included?", "a": "Not by default, because it isn't a state. Choose \"50 states + DC\" to add it."},
  {"q": "Can I spin only one region?", "a": "Yes. Choose Northeast, Midwest, South or West above the list."},
  {"q": "Does each region have the same chance?", "a": "No. The South has 16 states (32% of spins) and the Northeast 9 (18%). Spin a region first if you want equal chances."},
  {"q": "Can I avoid repeats?", "a": "Yes. Turn on \"Remove winner after each spin\"."},
  {"q": "Can I add Puerto Rico or other territories?", "a": "Yes. Type any extra names on new lines."}
 ],
 "sources": [S_CENSUS_REG, S_MDN],
},
# ---------------------------------------------------------------- NFL
"random-nfl-team-generator": {
 "sections": [
  {"h2": "How the NFL team wheel works", "body":
   "All 32 NFL teams are on the wheel, one equal slice each — a 1 in 32 (3.1%) chance per spin. Narrow it to the AFC, the NFC or a single division with the presets.\n\n" + RANDOM_NOTE},
  {"h2": "How the NFL is organized", "body":
   "The NFL has **32 teams** in two conferences of 16: the **AFC** and the **NFC**. Each conference has four divisions — East, North, South and West — of four teams each. Since 2021, each team plays a 17-game regular season.\n\n"
   "| Preset | Teams | Chance per team |\n|---|---|---|\n| All teams | 32 | 3.1% |\n| AFC or NFC | 16 | 6.25% |\n| One division | 4 | 25% |"},
  {"h2": "Every manager gets a different team", "body": _draft(32, "NFL")},
  {"h2": "Ideas", "body":
   "**Madden challenges:** spin your franchise team, or spin a division and rebuild its weakest team.\n\n"
   "**Office pools and game days:** give everyone a random team for the season or the weekend.\n\n"
   "**Watch parties:** each guest spins a team to cheer for.\n\n"
   "**Trivia:** spin a team, then name its city, stadium or division rival."},
  {"h2": "Keeping the list current", "body":
   "Team names on the wheel match the teams listed on NFL.com at the time of our last update. If a team relocates or rebrands, edit the entry or tell us at support@wheelova.com."}
 ],
 "faq": [
  {"q": "How many NFL teams are on the wheel?", "a": "All 32 by default. Pick AFC, NFC or a division to narrow it down."},
  {"q": "Can each person get a different team?", "a": "Yes. Turn on \"Remove winner after each spin\"."},
  {"q": "How do I randomize a fantasy draft order?", "a": "Spin managers' names on the Name Picker Wheel with Remove winner on; the order they come up is the draft order."},
  {"q": "Is this affiliated with the NFL?", "a": "No. Wheelova is an independent tool; team names are used only to identify the teams."}
 ],
 "sources": [S_NFL, S_MDN],
},
# ---------------------------------------------------------------- NBA
"random-nba-team-generator": {
 "sections": [
  {"h2": "How the NBA team wheel works", "body":
   "All 30 NBA teams are on the wheel, one equal slice each — a 1 in 30 (3.3%) chance per spin. Choose a conference or a division to narrow it down.\n\n" + RANDOM_NOTE},
  {"h2": "How the NBA is organized", "body":
   "The NBA has **30 teams**: 15 in the **Eastern Conference** and 15 in the **Western Conference**. Each conference has three divisions of five teams. Each team plays an 82-game regular season.\n\n"
   "| Preset | Teams | Chance per team |\n|---|---|---|\n| All teams | 30 | 3.3% |\n| Eastern or Western | 15 | 6.7% |\n| One division | 5 | 20% |\n\n"
   "One team on the list plays outside the United States: the **Toronto Raptors**, in Canada."},
  {"h2": "Every player gets a different team", "body": _draft(30, "NBA")},
  {"h2": "Ideas", "body":
   "**NBA 2K challenges:** spin a team for a MyNBA rebuild, or spin a division and take its last-place team.\n\n"
   "**Watch parties and brackets:** each person spins a team to follow through the season.\n\n"
   "**Classroom and trivia:** spin a team and name its city, arena or division."},
  {"h2": "Keeping the list current", "body":
   "Team names match NBA.com at the time of our last update. The NBA has discussed adding teams in the future; if the league expands or a team moves, edit the list or tell us at support@wheelova.com."}
 ],
 "faq": [
  {"q": "How many NBA teams are on the wheel?", "a": "All 30 by default. Choose a conference or division to narrow it."},
  {"q": "Can each person get a different team?", "a": "Yes. Turn on \"Remove winner after each spin\"."},
  {"q": "Which conference is each team in?", "a": "Use the Eastern Conference or Western Conference presets — each loads that conference's 15 teams."},
  {"q": "Is this affiliated with the NBA?", "a": "No. Wheelova is an independent tool; team names are used only to identify the teams."}
 ],
 "sources": [S_NBA, S_MDN],
},
# ---------------------------------------------------------------- MLB
"random-mlb-team-generator": {
 "sections": [
  {"h2": "How the MLB team wheel works", "body":
   "All 30 MLB teams are on the wheel, one equal slice each — a 1 in 30 (3.3%) chance per spin. Choose the American League, the National League or a division to narrow it down.\n\n" + RANDOM_NOTE},
  {"h2": "How MLB is organized", "body":
   "Major League Baseball has **30 teams**: 15 in the **American League (AL)** and 15 in the **National League (NL)**, each split into East, Central and West divisions of five. Each team plays a 162-game regular season.\n\n"
   "| Preset | Teams | Chance per team |\n|---|---|---|\n| All teams | 30 | 3.3% |\n| AL or NL | 15 | 6.7% |\n| One division | 5 | 20% |\n\n"
   "The A's appear as **Athletics**, the name the club has used since leaving Oakland. The **Toronto Blue Jays** are the one team based outside the United States."},
  {"h2": "Everyone gets a different team", "body": _draft(30, "MLB")},
  {"h2": "Ideas", "body":
   "**MLB The Show:** spin a team for a franchise or Road to the Show challenge.\n\n"
   "**Office pools:** assign every coworker a random team for the season.\n\n"
   "**Ballpark bucket list:** spin the next stadium to visit, and remove ones you've already seen.\n\n"
   "**Trivia nights:** spin a team, then name its city, ballpark or division."},
  {"h2": "Keeping the list current", "body":
   "Team names match MLB.com at the time of our last update. If a team moves or renames, edit the entry or tell us at support@wheelova.com."}
 ],
 "faq": [
  {"q": "How many MLB teams are on the wheel?", "a": "All 30 by default. Choose a league or division to narrow it."},
  {"q": "Why does it say Athletics instead of Oakland Athletics?", "a": "The club uses the name Athletics since leaving Oakland, and that's how it's listed by MLB."},
  {"q": "Can each person get a different team?", "a": "Yes. Turn on \"Remove winner after each spin\"."},
  {"q": "Is this affiliated with MLB?", "a": "No. Wheelova is an independent tool; team names are used only to identify the teams."}
 ],
 "sources": [S_MLB, S_MDN],
},
})

# Full-list tables generated from data
from data import NFL, NBA, MLB, STATES
def _tbl(groups, col1):
    rows = "".join(f"| {k} | {', '.join(v)} |\n" for k, v in groups.items())
    return f"| {col1} | Teams |\n|---|---|\n" + rows
_STATE_T = "| Region | States |\n|---|---|\n" + "".join(f"| {k} ({len(v)}) | {', '.join(v)} |\n" for k, v in STATES.items())
for _slug, _h, _body in [
    ("random-nfl-team-generator", "All 32 NFL teams by division", _tbl(NFL, "Division")),
    ("random-nba-team-generator", "All 30 NBA teams by division", _tbl(NBA, "Division")),
    ("random-mlb-team-generator", "All 30 MLB teams by division", _tbl(MLB, "Division")),
    ("random-state-generator", "All 50 states by region", _STATE_T),
]:
    UPGRADES[_slug]["sections"].insert(2, {"h2": _h, "body": _body})

# ================================================================ NEW TOOLS
UPGRADES.update({
"truth-or-dare-wheel": {
 "sections": [
  {"h2": "How the Truth or Dare wheel works", "body":
   "Spin the wheel to land on **Truth** or **Dare**. The popup then shows a random prompt from the deck you chose — a question to answer honestly, or a challenge to do. With the default wheel, Truth and Dare each have a 50% chance; use **More truths** or **More dares** to tilt it (4 of 6 slices = about 67%).\n\n" + RANDOM_NOTE},
  {"h2": "Two decks, 80 clean prompts", "body":
   "| Deck | Truths | Dares | Good for |\n|---|---|---|---|\n"
   "| Kids | 20 | 20 | Family game nights, classrooms, younger groups |\n"
   "| Teens & party | 20 | 20 | Sleepovers, youth groups, parties, team socials |\n\n"
   "Both decks are written to be fun without being harmful: no dares that are dangerous, cost money, involve posting online or touch on anything private. Every prompt is suitable for mixed groups."},
  {"h2": "How to play", "body":
   "1. **Sit in a circle** and agree who goes first — spin the [Name Picker Wheel](/name-picker-wheel) if nobody wants to.\n"
   "2. **Spin for Truth or Dare.** The player reads the prompt in the popup.\n"
   "3. **Answer or do it.** If a player really doesn't want to, they can use a **pass** (agree how many each player gets before you start).\n"
   "4. **Pass the turn** to the left and spin again."},
  {"h2": "Ground rules that keep it fun", "body":
   "- **Anyone can pass.** Truth or Dare only works when everyone feels safe saying no.\n"
   "- **No dares that could hurt someone** or damage anything.\n"
   "- **Nothing goes online.** No posting, messaging or recording anyone without their clear okay.\n"
   "- **Keep secrets in the room.** What someone shares as a truth stays in the game.\n"
   "- **Adults set the level** for kids' groups — remove any prompt you think doesn't suit your group."},
  {"h2": "Use your own questions", "body":
   "Want custom prompts? Type your own truths and dares straight into the entry box, one per line — for example \"Truth: What's your dream holiday?\" or \"Dare: Sing a nursery rhyme\". The wheel then lands directly on those. Use **Share link** to send your custom game to friends."},
  {"h2": "Classroom and team versions", "body":
   "In class, swap \"Dare\" for \"Do\" and use quick, curriculum-friendly prompts: \"Name three prime numbers\", \"Spell your favourite word backwards\". For team icebreakers, keep truths light — favourite holiday, hidden talent, first job — and dares simple, like a 10-second impression."}
 ],
 "faq": [
  {"q": "How do I play Truth or Dare with the wheel?", "a": "Choose a deck, spin to land on Truth or Dare, and read the random prompt in the popup. Answer the truth or do the dare, then pass to the next player."},
  {"q": "Are the questions safe for kids?", "a": "Yes. The Kids deck is written for younger players, and both decks avoid anything dangerous, private or inappropriate. Adults can remove any prompt that doesn't suit their group."},
  {"q": "Can I add my own truths and dares?", "a": "Yes. Type them into the entry box, one per line, and the wheel lands directly on your prompts."},
  {"q": "Can I make truths more likely than dares?", "a": "Yes. Use the More truths preset, which gives Truth 4 of 6 slices (about 67%)."},
  {"q": "What if someone doesn't want to do their dare?", "a": "Let them pass. Agree before the game how many passes each player gets — the game only works when everyone can say no."},
  {"q": "How many prompts are there?", "a": "80 in total: 20 truths and 20 dares in each of the two decks."}
 ],
 "sources": [S_MDN],
},
"coin-flip": {
 "sections": [
  {"h2": "How the coin flip works", "body":
   "Tap the coin (or press **Flip** or the Space bar) and it lands on heads or tails, each with exactly a 50% chance. Your heads and tails count, current streak and longest streak update after every flip and stay saved in this browser until you press **Reset stats**. Need a big sample? **Flip 100 times** runs a separate batch and shows the tally and longest streak.\n\n" + RANDOM_NOTE},
  {"h2": "Online coin toss for cricket and other sports", "body":
   "No coin in your pocket? Use this as an online toss before a match:\n\n"
   "1. Agree who calls **before** the toss, and say the call out loud.\n"
   "2. Press **F** (or the fullscreen button) so both sides can see the coin.\n"
   "3. Tap the coin once. The first result counts, so no \"best of three\" unless you agreed it beforehand.\n\n"
   "For a friendly game you can switch the faces to **Team A / B** so the coin shows the winner directly. For official competitions, follow your league's own toss rules."},
  {"h2": "Flipping 2, 3 or more coins", "body":
   "Choose 2, 3, 5 or 10 coins and they all flip at once. Each coin is independent, so the chance of a combination depends on how many ways it can happen:\n\n"
   "| Coins | Result | Chance |\n|---|---|---|\n"
   "| 2 | Both heads | 25% |\n| 2 | One heads, one tails | 50% |\n"
   "| 3 | All three heads | 12.5% |\n| 3 | Exactly two heads | 37.5% |\n| 3 | At least one heads | 87.5% |\n"
   "| 5 | All five the same | 6.25% |\n| 10 | All ten heads | about 0.1% (1 in 1,024) |\n\n"
   "Flipping one coin three times gives exactly the same odds as flipping three coins once."},
  {"h2": "Yes or no coin and custom coins", "body":
   "Under **Faces**, change what the two sides say: **Yes / No**, **1 / 2**, **Team A / B**, or **Custom** with up to 14 characters per side (for example \"Pizza\" and \"Tacos\"). **Share link** copies a link that opens the coin with the same faces. For a yes/no answer with a \"maybe\" option, use the [Yes or No Wheel](/yes-or-no-wheel)."},
  {"h2": "Is an online coin flip fair?", "body":
   "Yes — and arguably fairer than a real coin. Statistician Persi Diaconis predicted that a flipped coin is slightly more likely to land the same way up it started, because of how coins wobble in the air. A 2023 study by František Bartoš and colleagues tested this with 350,757 real flips and found coins landed on their starting side about 50.8% of the time. An online flip has no starting side and no wobble: every flip is an independent 50/50 from the random generator."},
  {"h2": "Streaks are normal", "body":
   "People expect heads and tails to alternate. They don't. In 10 flips, getting three or more of the same side in a row happens about 83% of the time. In 100 flips, a streak of six or more in a row happens about 80% of the time. If you see a long streak in the tally, that's randomness behaving normally — not a broken coin.\n\n"
   "| Flips | Expected heads | Typical range (about 95% of the time) |\n|---|---|---|\n"
   "| 10 | 5 | 2 to 8 |\n| 100 | 50 | 40 to 60 |\n| 1,000 | 500 | 469 to 531 |"},
  {"h2": "When to flip a coin", "body":
   "**Tie-breakers:** who goes first, who picks the film, which team kicks off.\n\n"
   "**Two good options:** when both choices are fine and you're wasting time deciding. Notice your reaction to the result — if you feel disappointed, you probably wanted the other option.\n\n"
   "**Teaching probability:** flip 10, 100 and 1,000 times and watch the tally get closer to 50% as the number grows.\n\n"
   "For yes/no questions with a third option like \"maybe\", try the [Yes or No Wheel](/yes-or-no-wheel)."}
 ],
 "faq": [
  {"q": "Is the coin flip 50/50?", "a": "Yes. Heads and tails each have exactly a 50% chance on every flip."},
  {"q": "Can I flip more than one coin?", "a": "Yes. Choose 2, 3, 5 or 10 coins to flip them together, or press Flip 100 times for a big batch with the tally and longest streak."},
  {"q": "Can I change heads and tails to Yes and No?", "a": "Yes. Under Faces, pick Yes / No, 1 / 2, Team A / B, or Custom to type your own words. Share link opens the coin with the same faces."},
  {"q": "Is an online coin toss fair for deciding a match?", "a": "Yes. Each flip is an independent 50/50 chosen by your browser's secure random generator. Agree who calls before you flip, and use fullscreen so everyone sees it."},
  {"q": "Are my stats saved?", "a": "Your heads/tails count, streaks and settings are saved in this browser only. Nothing is sent to our servers. Press Reset stats to start again."},
  {"q": "Why did I get heads five times in a row?", "a": "Streaks are a normal part of randomness. Five in a row happens about once every 16 tries starting fresh."},
  {"q": "Is an online coin flip fairer than a real coin?", "a": "A 2023 study of 350,757 real flips found coins land on the side they started about 50.8% of the time. An online flip has no starting side, so it's an even 50/50."},
  {"q": "Can I use it for a tie-breaker in a game?", "a": "Yes. Agree which side means what before you flip."}
 ],
 "sources": [{"title": "Bartoš et al. (2023) — Fair coins tend to land on the same side they started: evidence from 350,757 flips (arXiv)", "url": "https://arxiv.org/abs/2310.04153"}, S_MDN],
},
"dice-roller": {
 "sections": [
  {"h2": "How the dice roller works", "body":
   "Choose how many dice (1 to 6) and how many sides each die has, then press **Roll**. You'll see each die and the total. Every face has the same chance: 1 in 6 on a d6, 1 in 20 on a d20.\n\n" + RANDOM_NOTE},
  {"h2": "Which dice can I roll?", "body":
   "| Die | Sides | Chance of each face | Common uses |\n|---|---|---|---|\n"
   "| d4 | 4 | 25% | Tabletop RPG damage |\n| d6 | 6 | 16.7% | Board games, Yahtzee, Monopoly |\n| d8 | 8 | 12.5% | RPG damage rolls |\n| d10 | 10 | 10% | Percentile rolls, RPGs |\n| d12 | 12 | 8.3% | RPG damage, maths games |\n| d20 | 20 | 5% | Dungeons & Dragons checks and attacks |"},
  {"h2": "Two dice: why 7 comes up most", "body":
   "With one die, every number is equally likely. With two dice added together, they aren't — there are more ways to make 7 than any other total:\n\n"
   "| Total | Ways to roll it | Chance |\n|---|---|---|\n"
   "| 2 or 12 | 1 | 2.8% |\n| 3 or 11 | 2 | 5.6% |\n| 4 or 10 | 3 | 8.3% |\n| 5 or 9 | 4 | 11.1% |\n| 6 or 8 | 5 | 13.9% |\n| 7 | 6 | 16.7% |\n\n"
   "That's why 7 matters so much in games like Catan and craps. The dice roller adds the total for you, so it works for any game that uses sums."},
  {"h2": "Ideas", "body":
   "**Board games:** replace lost dice, or roll for a game that needs more dice than you have.\n\n"
   "**Tabletop RPGs:** quick d20 checks or damage rolls when you're away from your dice bag.\n\n"
   "**Maths lessons:** roll two dice 50 times, record the totals and compare with the table above.\n\n"
   "**Decisions:** number your options 1–6 and roll. For more than six options, use the [Online Spinner](/spinner)."}
 ],
 "faq": [
  {"q": "How many dice can I roll at once?", "a": "Up to six dice of the same type per roll."},
  {"q": "Can I roll a d20?", "a": "Yes. Choose 20 sides. Each face has a 1 in 20 (5%) chance."},
  {"q": "Is the virtual dice roller fair?", "a": "Yes. Every face has the same chance, chosen by your browser's cryptographically secure random generator, and each roll is independent."},
  {"q": "What's the most likely total with two dice?", "a": "7, with a 1 in 6 (16.7%) chance. 2 and 12 are least likely, at 1 in 36 each."},
  {"q": "Can I use it for Dungeons & Dragons?", "a": "Yes for single-type rolls like 1d20 or 3d6. For mixed rolls such as 1d8+1d6, roll each type separately."}
 ],
 "sources": [S_MDN],
},
})

# ---- Sports pages: league-specific sections (reduce template overlap), Oct 28 2026
S_NBA_LOTTERY = {"title": "Hoops Rumors — Glossary: NBA draft lottery (odds since 2019)", "url": "https://hoopsrumors.com/2023/03/hoops-rumors-glossary-nba-draft-lottery-3.html"}
S_MLB_LOTTERY = {"title": "NBC Sports — MLB draft lottery odds and how it works", "url": "https://www.nbcsportsbayarea.com/bayarea/giants/2023-mlb-draft-lottery-odds-how-it-works"}
def _swap(slug, old_prefix, new):
    secs = UPGRADES[slug]["sections"]
    for i, s in enumerate(secs):
        if s["h2"].startswith(old_prefix):
            secs[i] = new; return
    secs.append(new)

_swap("random-nfl-team-generator", "Every", {"h2": "Set a fantasy football draft order", "body":
 "Most fantasy leagues draft in **snake order**: the order runs 1 to 12 in round one, then reverses (12 to 1) in round two, and keeps alternating. A fair random order matters most at the top, where the first picks are worth the most.\n\n"
 "1. Paste your managers' names into the [Name Picker Wheel](/name-picker-wheel) and turn on **Remove winner**.\n"
 "2. Spin once per manager. The **Results** list is your draft order: first name out picks first.\n"
 "3. Spin the whole order live on a video call or in the group chat, so nobody can say it was set in advance.\n\n"
 "Unlike the NBA and MLB, the NFL itself has **no draft lottery**: its draft order is set by the previous season's results, with the worst non-playoff team picking first. If your league wants lottery-style suspense, spin only for the top picks among the non-playoff teams."})

_swap("random-nba-team-generator", "Every", {"h2": "Simulate the NBA draft lottery", "body":
 "Since 2019, the NBA has used a lottery among the 14 non-playoff teams to decide the **first four picks**. The three worst teams each have a **14%** chance at the No. 1 pick, and the odds fall to **0.5%** for the 14th team, so the worst record no longer guarantees the top pick.\n\n"
 "| Lottery seed | Odds of No. 1 pick | Seed | Odds |\n|---|---|---|---|\n| 1 | 14.0% | 8 | 6.0% |\n| 2 | 14.0% | 9 | 4.5% |\n| 3 | 14.0% | 10 | 3.0% |\n| 4 | 12.5% | 11 | 2.0% |\n| 5 | 10.5% | 12 | 1.5% |\n| 6 | 9.0% | 13 | 1.0% |\n| 7 | 7.5% | 14 | 0.5% |\n\n"
 "Pick the **Draft lottery (No. 1 pick)** preset above to load a weighted wheel: each seed appears as many times as its odds require (28 copies of Seed 1 down to 1 copy of Seed 14, 200 slices in total), so one spin matches the real No. 1 pick odds exactly. Rename the seeds to your league's teams for a 2K franchise or a fantasy keeper league. Ties between teams with the same record change the real odds slightly; the wheel uses the standard table."})

_swap("random-mlb-team-generator", "Every", {"h2": "How the MLB draft lottery works", "body":
 "MLB added a draft lottery starting with the 2023 draft. All **18 non-playoff teams** are entered, and the lottery decides the **first six picks**. The three worst teams share the best odds at **16.5%** each for the No. 1 pick, compared with 14% in the NBA. The odds then fall steeply, to below 1% for the non-playoff teams with the best records.\n\n"
 "For a quick home version, put the 18 non-playoff teams on this wheel and spin six times with **Remove winner** on. That gives every team an equal chance, so it's simpler than MLB's weighted odds: to favour the worst teams, type their names more than once."})

for _slug, _src in (("random-nba-team-generator", S_NBA_LOTTERY), ("random-mlb-team-generator", S_MLB_LOTTERY)):
    UPGRADES[_slug].setdefault("sources", []).append(_src)
UPGRADES["random-nfl-team-generator"]["sections"][-1]["body"] = "Team names on the wheel match NFL.com at the time of our last update. The league has had 32 teams since the Houston Texans joined in 2002; if a team relocates or rebrands, edit the entry or tell us at support@wheelova.com."

# ---- Phase 3 (Oct 30 2026): metadata tuned to Search Console queries (28-day export)
_P3 = {
 "random-number-generator": {
  "title": "Random Number Generator – Get a Random Number (1–100 or Any Range) | Wheelova",
  "description": "Get a random number instantly: 1–10, 1–100 or any range you choose. Generate one or many numbers, with or without repeats, every number equally likely.",
  "subhead": "Get a random number in one click, or a whole list, in any range, with or without repeats.",
 },
 "random-name-generator": {
  "title": "Random Name Generator – Random Full Names & First Names | Wheelova",
  "description": "Get random full names or first names in one click: female, male or any, up to 100 at once. Free random name generator for characters, games and test data.",
 },
 "lucky-wheel": {
  "subhead": "Add your prizes, spin and win: see what luck brings.",
 },
}
for _k, _v in _P3.items():
    UPGRADES.setdefault(_k, {}).update(_v)

# ---- Batch 2 (Nov 8 2026): name picker owns "random name picker"/"name wheel"; generator owns creating new names
UPGRADES.setdefault("name-picker-wheel", {}).update({
 "title": "Random Name Picker – Spin the Name Wheel to Pick a Name | Wheelova",
 "description": "Paste a list of names and spin the name wheel to pick one at random. Remove winners for fair turns, save a list per class, and copy the order. Free, no sign-up.",
})

# ---- Batch 3 (Nov 8 2026): metadata aligned with each tool's owned intent (master plan cluster map)
for _k, _v in {
 "number-wheel": {"title": "Random Number Generator Wheel – Spin 1–100 or Any Range | Wheelova"},
 "raffle-wheel": {"title": "Raffle Wheel – Random Raffle Generator & Giveaway Winner Picker | Wheelova",
   "description": "Free raffle generator wheel: paste entrants or ticket numbers, spin live, remove each winner and export the draw order as CSV. No sign-up."},
 "lucky-wheel": {"title": "Lucky Wheel – Spin the Prize Wheel to Win | Wheelova",
   "description": "Make a lucky prize wheel with your own prizes, set the odds with extra slices, and spin to win. For parties, shop events, classrooms and games. Free."},
 "color-wheel": {"title": "Random Color Generator – Color Wheel Spinner with Hex Codes | Wheelova", "description": "Random color generator: spin the color wheel picker to pick a random color with its hex code. Rainbow, basic, pastel or hair colors, or your own list. Free.", "subhead": "Pick a random color: spin the wheel of colors and get the name, a swatch and its hex code."},
}.items():
    UPGRADES.setdefault(_k, {}).update(_v)

# ---- Batch 5 (Nov 8 2026): keyword gaps found vs competitor blog (custom, giveaway wheel, decision maker, classroom spinner)
for _k, _v in {
 "raffle-wheel": {"title": "Raffle Wheel – Giveaway Wheel & Random Raffle Generator | Wheelova",
   "description": "Free giveaway wheel and raffle generator: paste or import entrants, spin live, remove each winner and export the draw order as CSV. No sign-up."},
 "decision-wheel": {"title": "Decision Wheel – Random Decision Maker Wheel | Wheelova",
   "description": "Can't decide? Put your options on the decision maker wheel and spin. Free random decision maker for food, plans, movies and tie-breaks. No sign-up."},
 "name-picker-wheel": {"description": "Paste a list of names and spin the name wheel to pick one at random. A classroom spinner with fair turns, a saved list per class and copyable order. Free, no sign-up."},
}.items():
    UPGRADES.setdefault(_k, {}).update(_v)


# Pages whose body content changed on Nov 8 2026 (Batches 1-3) carry that date in their byline.
for _k in ("random-number-generator", "yes-or-no-wheel", "name-picker-wheel", "number-wheel", "raffle-wheel"):
    UPGRADES.setdefault(_k, {})["updated"] = "2026-11-08"

# ---- Multiple wheels mode (Nov 10 2026)
_np = UPGRADES["name-picker-wheel"]
_np["sections"].insert(1, {"h2": "Spin several wheels at once", "body":
 "Press **+ Add wheel** under the entries box to put up to six wheels side by side, each with its own list: for example *Student*, *Question* and *Group*. "
 "Each wheel gets a tab above the entries box, so you edit one list at a time and can give each wheel a name. "
 "Press **Spin all wheels** (or the Space bar) to spin every wheel together, or click one wheel to spin just that one. "
 "Each spin adds a line to the results list, such as *Student: Noah · Question: Question 4*, which you can copy into your notes.\n\n"
 "Each wheel has its own **Remove winner** setting, so names can leave their wheel while questions stay. Every wheel picks its winner from a random stopping angle, the same way as the single wheel, and the lists are saved only in this browser."})
_np["faq"].insert(0, {"q": "Can I spin more than one wheel at the same time?", "a": "Yes. Press + Add wheel under the entries box to show up to six wheels, each with its own list and tab. Spin all wheels spins them together, or click a wheel to spin just that one. Remove wheels until one is left to go back to a single wheel."})
_np["updated"] = "2026-11-10"

# ---- SEO Phase 1 batch 1 (Nov 11 2026): /spinner owns "spinner" / game-spinner intent; homepage keeps "spin the wheel" / "wheel spinner"
UPGRADES.setdefault("spinner", {}).update({
 "title": "Spinner – Free Online Game Spinner (2 to 20 Slices) | Wheelova",
 "description": "Free online spinner for board games, classrooms and turns: pick 2 to 20 numbered slices, or type your own words, and spin. Results history and fullscreen.",
 "subhead": "A game spinner for board games, turns and lessons. Choose 2 to 20 slices and spin.",
})

# ---- Coin flip content expansion (Nov 14 2026): answer-first blocks, sourced facts, entity-rich sections ----
_c = UPGRADES["coin-flip"]
_c["updated"] = "2026-11-14"
_S = {s["h2"]: s for s in _c["sections"]}
_new = {
 "short": {"h2": "Coin flip: the short answer", "body":
   "- **Odds:** heads and tails are each exactly **50%** on every flip.\n"
   "- **Memory:** none. Each flip is independent, so a run of heads doesn't make tails \"due\".\n"
   "- **Several coins:** three heads in a row is **12.5%** (1 in 8); ten in a row is about **0.1%** (1 in 1,024).\n"
   "- **Real coins:** a 2023 study of 350,757 flips found they land on the side they started about **50.8%** of the time.\n"
   "- **Edge landings:** a physics model estimated about **1 in 6,000** for a US nickel. This online coin always lands heads or tails.\n"
   "- **This tool:** free, no sign-up, 1 to 10 coins, custom faces, stats saved only in your browser."},
 "call": {"h2": "Should you call heads or tails?", "body":
   "With this online coin, it makes no difference: both calls win exactly half the time, and the result is drawn after you tap.\n\n"
   "With a **real coin**, there is one small, measurable edge: call the side that is **facing up before the flip**. In the 2023 study of 350,757 flips, coins landed on their starting side about 50.8% of the time. That's too small to notice in a single toss, but it's why careful flippers hide the starting side."},
 "edge": {"h2": "Can a coin land on its edge?", "body":
   "A real coin can, but rarely. A 1993 study in *Physical Review E* modelled coin tosses and estimated that a US nickel lands on its edge about **once in 6,000 tosses**. Thicker coins land on edge more often, and soft or uneven ground changes the odds.\n\n"
   "This online coin has no edge case: every flip ends on heads or tails. If a real coin lands on its edge or rolls away during a toss, the usual rule is simply to flip again. Agree on that before you start."},
 "real": {"h2": "How to flip a real coin fairly", "body":
   "1. **Agree the call first:** who calls, and what each side means.\n"
   "2. **Hide the starting side:** real coins slightly favour the side that starts face up, so the caller shouldn't see it.\n"
   "3. **Flip high with spin:** a thumb flick that sends the coin well above head height, turning many times.\n"
   "4. **Catch it or let it land, as agreed:** don't switch between catching and letting it drop after seeing the flip.\n"
   "5. **Re-flip on a bad toss:** if it barely spins, lands on edge or rolls out of sight.\n\n"
   "No coin handy, or a group watching remotely? Use the online coin in fullscreen so everyone sees the same result."},
 "famous": {"h2": "Famous coin tosses", "body":
   "**The first powered flight (1903):** Wilbur and Orville Wright tossed a coin to decide who would pilot first. Wilbur won, but his attempt on December 14 stalled and nosed into the sand. Orville made the first successful flight three days later.\n\n"
   "**Naming Portland, Oregon (1845):** Asa Lovejoy wanted to name the new town Boston; Francis Pettygrove wanted Portland. They settled it with a best-of-three coin toss, and Pettygrove won. The coin, known as the Portland Penny, is kept by the Oregon Historical Society.\n\n"
   "**Sport:** most cricket matches and American football games start with a coin toss to decide who chooses first."},
 "vs": {"h2": "Coin flip or another random tool?", "body":
   "| You need | Best tool | Why |\n|---|---|---|\n"
   "| A 50/50 choice between two options | Coin flip (this page) | Two equal outcomes, fast, easy to trust |\n"
   "| Yes, no or maybe | [Yes or No Wheel](/yes-or-no-wheel) | Adds a third outcome and adjustable odds |\n"
   "| 3 to 20 options | [Dice Roller](/dice-roller) | d4 to d20, several dice at once |\n"
   "| Your own list of options | [Decision Wheel](/decision-wheel) | Any number of choices, weighted by repeats |\n"
   "| A number in any range | [Random Number Generator](/random-number-generator) | Ranges, no repeats, lists |\n"
   "| Picking a person | [Name Picker Wheel](/name-picker-wheel) | Removes each winner, saves class lists |"},
}
_order = [_new["short"], _S["How the coin flip works"], _S["Online coin toss for cricket and other sports"], _S["Flipping 2, 3 or more coins"],
          _S["Yes or no coin and custom coins"], _new["call"], _S["Is an online coin flip fair?"], _new["edge"], _S["Streaks are normal"],
          _new["real"], _new["famous"], _S["When to flip a coin"], _new["vs"]]
assert len(_order) == len(_c["sections"]) + 6
_c["sections"] = _order
_c["faq"] += [
 {"q": "What are the odds of getting heads three times in a row?", "a": "12.5%, or 1 in 8 (0.5 × 0.5 × 0.5). Five in a row is 1 in 32, and ten in a row is 1 in 1,024."},
 {"q": "Should I call heads or tails?", "a": "With an online coin it doesn't matter: both win 50% of the time. With a real coin, the side facing up before the flip wins slightly more often, about 50.8% in a 2023 study of 350,757 flips."},
 {"q": "Can a coin land on its side?", "a": "A real coin can, but rarely: one physics model estimated about 1 in 6,000 tosses for a US nickel. This online coin always lands on heads or tails."},
 {"q": "Does heads or tails come up more often?", "a": "Neither, on a fair coin. Over many flips each side tends towards 50%, though short runs often look uneven. Your stats panel shows this as you flip."},
 {"q": "Does it work on my phone?", "a": "Yes. It runs in any modern browser on phones, tablets and computers. Tap the coin to flip; nothing to install."},
]
_c["sources"] = _c["sources"] + [
 {"title": "Diaconis, Holmes & Montgomery (2007) — Dynamical bias in the coin toss, SIAM Review", "url": "https://www.stat.berkeley.edu/~aldous/157/Papers/diaconis_coinbias.pdf"},
 {"title": "Murray & Teare (1993) — Probability of a tossed coin landing on edge, Physical Review E 48, 2547", "url": "https://link.aps.org/doi/10.1103/PhysRevE.48.2547"},
 {"title": "National Park Service — Wright Brothers National Memorial: The First Flight", "url": "https://www.nps.gov/wrbr/historyculture/thefirstflight.htm"},
 {"title": "Oregon Encyclopedia — Portland Penny", "url": "https://oregonencyclopedia.org/articles/portland_penny/"},
]

# ---- Color wheel content expansion (Nov 15 2026): answer-first, color basics, games, hair colors ----
_cw = UPGRADES["color-wheel"]
_cw["updated"] = "2026-11-15"
_CS = {s["h2"]: s for s in _cw["sections"]}
_short = {"h2": "Random color generator: the short answer", "body":
  "- **What it does:** picks a random color from a list by spinning a wheel. Every slice is painted its real color.\n"
  "- **What you get:** the color name, a large swatch and its **hex code** (like `#1E88E5`), ready to paste into Canva, Figma, Slides or CSS.\n"
  "- **Odds:** every color has the same chance. With the 7 rainbow colors that's 1 in 7 (14.3%) per spin.\n"
  "- **Presets:** Rainbow (7), Basic colors (12), Primary (3), Pastels (6) and Hair colors (12), or type your own list.\n"
  "- **No repeats:** turn on **Remove winner** to use each color once.\n"
  "- **Free:** no sign-up, works on phones, your lists stay in your browser."}
_pick = {"h2": "How to pick a random color", "body":
  "1. **Choose a preset** above the list, or type your own color names, one per line.\n"
  "2. **Press SPIN**, tap the wheel, or press the Space bar.\n"
  "3. **Read the result:** the popup shows the color name, a swatch and its hex code. Click to copy the code.\n"
  "4. **Spin again** for a second color, or turn on **Remove winner** to build a palette with no repeats.\n\n"
  "Want a two- or three-color palette? Spin two or three times with Remove winner on, then copy each hex code."}
_basics = {"h2": "Color wheel basics: primary, secondary and complementary colors", "body":
  "This page is a random **color picker**, not a color-theory chart, but the classic artist's color wheel explains how its colors relate:\n\n"
  "- **Primary colors** (traditional painting): red, yellow and blue. They can't be mixed from other paints.\n"
  "- **Secondary colors:** orange (red + yellow), green (yellow + blue) and purple (blue + red).\n"
  "- **Tertiary colors:** a primary mixed with a neighbouring secondary, such as red-orange or blue-green.\n"
  "- **Complementary colors** sit opposite each other: **red–green**, **yellow–purple** and **blue–orange**. Side by side they look their most vivid.\n"
  "- **Analogous colors** sit next to each other (for example yellow, yellow-green and green) and look calm together.\n\n"
  "Screens work differently: they mix **light**, so their primaries are **red, green and blue** (RGB), which is what a hex code describes. Printers mix ink using **cyan, magenta and yellow** (plus black). That's why a color on screen can look a little different on paper.\n\n"
  "Need a color-theory tool to build matching palettes? Use a dedicated palette tool. Use this wheel when you want chance to choose."}
_games = {"h2": "Color wheel games for kids, classrooms and parties", "body":
  "- **Color hunt:** spin, then everyone races to touch or bring something that color. Great for ages 3 to 7.\n"
  "- **Color Twister:** spin a color and call a hand or foot. Use the Primary or Basic preset to match your mat.\n"
  "- **Draw it in one color:** spin a color; everyone draws a picture using only shades of it.\n"
  "- **Color word spelling:** spin, and the first student to spell the color name correctly wins a point.\n"
  "- **Mix it:** spin two primaries and ask which secondary color they make (red + blue = purple).\n"
  "- **Theme day:** spin the color of the week for outfits, snacks or decorations.\n\n"
  "Use **fullscreen** (press **F**) to show the wheel on a projector or TV."}
_hair = {"h2": "Random hair color generator", "body":
  "Choose the **Hair colors (12)** preset to spin a random hair color: platinum blonde, golden blonde, strawberry blonde, light brown, chestnut, dark brown, jet black, auburn, copper, silver, pastel pink or electric blue.\n\n"
  "It's built for **characters and creative prompts**: a new look for a game avatar, a drawing or cosplay character, or a fun \"what if\" before a salon visit. The swatches are approximate screen colors, not dye shades, so check the brand's own shade chart before you buy hair dye."}
_order = [_short, _CS["How the random color generator works"], _CS["Which colors are painted, and with which codes"], _CS["What is a hex code?"],
          _CS["Which preset should I use?"], _hair, _CS["Ideas for a random color"], _games, _basics, _CS["Playing with people who are color-blind"]]
assert len(_order) == len(_cw["sections"]) + 4 - 1
_cw["sections"] = _order
_cw["faq"] += [
 {"q": "What is a random color generator?", "a": "A tool that picks a color by chance. This one spins a wheel of real colors and shows the winning color's name, swatch and hex code."},
 {"q": "How do I pick a random color?", "a": "Choose a preset (Rainbow, Basic, Primary, Pastels or Hair colors) or type your own list, then press SPIN. The popup shows the color and its hex code."},
 {"q": "What are the three primary colors?", "a": "For traditional paint: red, yellow and blue. For screens and light: red, green and blue (RGB). For printing ink: cyan, magenta and yellow."},
 {"q": "What color is opposite red on the color wheel?", "a": "Green, on the traditional artist's wheel. The other complementary pairs are yellow–purple and blue–orange."},
 {"q": "Can I generate a random hair color?", "a": "Yes. Pick the Hair colors (12) preset and spin. The swatches are approximate screen colors, so check a dye brand's shade chart before buying."},
]

# ---- Dice roller redesign content (Nov 18 2026): d20/D&D-first, answer-first blocks, notation, percentile ----
_d = UPGRADES["dice-roller"]
_d["updated"] = "2026-11-18"
_DS = {s["h2"]: s for s in _d["sections"]}
_DS["How the dice roller works"]["body"] = ("Pick a die, set how many (1 to 10) and an optional modifier, then tap the dice, press **Roll** or press the Space bar. "
  "You'll see every die, the total and a running list of your last 20 rolls. Every face has exactly the same chance: 1 in 6 on a d6, 1 in 20 on a d20.\n\n" + RANDOM_NOTE)
_DS["Which dice can I roll?"]["body"] = ("| Die | Sides | Chance of each face | Average roll | Common uses |\n|---|---|---|---|---|\n"
  "| d4 | 4 | 25% | 2.5 | RPG damage (daggers, small spells) |\n| d6 | 6 | 16.7% | 3.5 | Board games, Yahtzee, Monopoly, RPG damage |\n"
  "| d8 | 8 | 12.5% | 4.5 | RPG damage and hit points |\n| d10 | 10 | 10% | 5.5 | RPG damage, percentile pairs |\n"
  "| d12 | 12 | 8.3% | 6.5 | Heavy-weapon damage, maths games |\n| d20 | 20 | 5% | 10.5 | Dungeons & Dragons checks, attacks and saves |\n"
  "| d100 | 100 | 1% | 50.5 | Percentile rolls and random tables |")
_short = {"h2": "Dice roller: the short answer", "body":
  "- **Dice:** d4, d6, d8, d10, d12, d20 and d100. Roll 1 to 10 at once.\n"
  "- **Odds:** every face is equally likely: 1 in 20 (5%) on a d20, 1 in 6 (16.7%) on a d6.\n"
  "- **Averages:** a d20 averages 10.5, a d6 averages 3.5.\n"
  "- **D&D tools:** add a modifier (like 1d20+5) and roll a d20 with **advantage** or **disadvantage**. Natural 20s and 1s are highlighted.\n"
  "- **Extras:** roll history, share link, sound, fullscreen. Free, no sign-up, works on phones."}
_d20 = {"h2": "Roll a d20: advantage, disadvantage and modifiers", "body":
  "A d20 decides most checks, attacks and saving throws in Dungeons & Dragons. Roll it, add your **modifier**, and compare the total with the target number (the DC or armor class). Set the modifier with the + and − buttons; the tool shows the roll as notation, such as **1d20+5**.\n\n"
  "**Advantage** means rolling two d20s and keeping the higher; **disadvantage** means keeping the lower. Choose either above the dice and the roller does both rolls for you, dimming the one that doesn't count.\n\n"
  "| Need on the die | Normal | Advantage | Disadvantage |\n|---|---|---|---|\n"
  "| 10 or higher | 55% | 79.8% | 30.3% |\n| 15 or higher | 30% | 51% | 9% |\n| 20 (natural 20) | 5% | 9.75% | 0.25% |\n\n"
  "Advantage helps most when you need about an 11: it lifts your chance from 50% to 75%, roughly the same as a +5 bonus. On very easy or very hard rolls it helps much less. A plain d20 averages 10.5; with advantage the average rises to about 13.8, and with disadvantage it falls to about 7.2."}
_note = {"h2": "Dice notation explained (1d20, 2d6+3, d100)", "body":
  "Tabletop games write rolls as **XdY+Z**:\n\n"
  "- **X** is how many dice (left out when it's 1, so **d20** means one twenty-sided die).\n"
  "- **dY** is the type of die: d6 has 6 sides, d20 has 20.\n"
  "- **+Z** or **−Z** is a fixed modifier added to the total.\n\n"
  "So **2d6+3** means roll two six-sided dice, add them up, then add 3. The total can be anywhere from 5 to 15. **3d6** (3 to 18) is the classic way to roll ability scores. "
  "**Share link** copies a link that opens this page set to the same roll, handy for sending to your group."}
_one = {"h2": "Roll a die from 1 to 6", "body":
  "Need a plain die for a board game? Choose **d6** and leave the count at 1. It shows a real dotted face and lands on each number from 1 to 6 with exactly the same 1 in 6 chance. Choose 2 dice for games like Monopoly or Catan; the total is added for you."}
_pct = {"h2": "Percentile dice (d100)", "body":
  "A d100 gives a number from 1 to 100, each with a 1% chance. At the table, people usually roll it with **two ten-sided dice**: one for the tens (00 to 90) and one for the ones (0 to 9), with 00 and 0 together counting as 100. "
  "This roller's d100 gives the same 1-to-100 result in one roll, so there's nothing to add up. It's useful for random tables, loot and percentage chances (\"a 35% chance of rain\" means 35 or lower wins)."}
_order = [_short, _DS["How the dice roller works"], _d20, _DS["Which dice can I roll?"], _note, _one, _DS["Two dice: why 7 comes up most"], _pct, _DS["Ideas"]]
assert len(_order) == len(_d["sections"]) + 5
_d["sections"] = _order
_F = {f["q"]: f for f in _d["faq"]}
_F["How many dice can I roll at once?"]["a"] = "Up to 10 dice of the same type per roll, plus an optional modifier from −20 to +20."
_F["Can I roll a d20?"]["a"] = "Yes. Pick d20 and tap Roll. Each face has a 1 in 20 (5%) chance. You can also roll with advantage or disadvantage."
_F["Can I use it for Dungeons & Dragons?"]["a"] = "Yes. Roll any die from d4 to d100, add modifiers like 1d20+5, and roll d20s with advantage or disadvantage. For mixed rolls such as 1d8+1d6, roll each type separately and add them."
_d["faq"] += [
 {"q": "What is advantage in D&D?", "a": "Roll two d20s and keep the higher result. Disadvantage is the opposite: keep the lower. Choose either option above the dice and the roller keeps the right one for you."},
 {"q": "What is the average roll on a d20?", "a": "10.5. With advantage it rises to about 13.8; with disadvantage it falls to about 7.2."},
 {"q": "What does 2d6+3 mean?", "a": "Roll two six-sided dice, add them, then add 3. The result ranges from 5 to 15."},
 {"q": "How do percentile dice work?", "a": "Two d10s are rolled: one for the tens and one for the ones, with 00 and 0 counting as 100. This roller's d100 gives the same 1 to 100 result in one roll."},
 {"q": "Can I roll a normal die from 1 to 6?", "a": "Yes. Choose d6. Each number from 1 to 6 has exactly a 1 in 6 chance, and the die shows real dots."},
]

# ---- Phase 4 (Nov 26 2026): Tier-1 tool upgrades. "Pick several at once" panel + copy, NFL retitled to its main query.
_T1_UPD = "2026-11-26"
def _t1(slug, multi, section, faqs, how=None, at=1, **meta):
    u = UPGRADES[slug]
    u["multiPick"] = multi
    u["sections"].insert(at, section)
    u["faq"] = u["faq"][:2] + faqs + u["faq"][2:]
    if how: u["howTo"] = how
    u["updated"] = _T1_UPD
    u.update(meta)

_t1("random-letter-generator",
 {"title": "Generate several letters at once", "help": "Draws from the letters in the list, so presets like Vowels or No Q, X, Z apply.", "button": "Generate letters", "n": 5, "case": True},
 {"h2": "Generate several random letters at once", "body":
  "Under the results there's a **Generate several letters at once** box. Choose how many letters you want, uppercase, lowercase or mixed, and whether letters may repeat, then press **Generate letters**. It draws from whatever is in the list, so if you pick the Vowels preset first you only get vowels. **Copy** puts the letters on your clipboard separated by spaces.\n\n"
  "Repeats come up sooner than most people expect. If letters can repeat, a draw of just **5 letters** has about a **34% chance** of containing at least one repeated letter, and by **7 letters** it's more likely than not. Leave **No repeats** ticked when every letter must be different, for example when giving each team its own starting letter. Without repeats you can draw up to 26.\n\n"
  "Some ways to use a set of letters:\n\n"
  "- **Countdown-style word game.** Draw 9 letters, then everyone has 30 seconds to make the longest word. For a fairer mix, draw 3 from the Vowels preset and 6 from Consonants.\n"
  "- **Categories for a whole game.** Draw 10 letters with no repeats and play one round per letter, so nobody argues about the next letter.\n"
  "- **Phonics groups.** Give each table three letters and ask for a word that uses all three.\n"
  "- **Quick labels.** Random letter codes for stations, groups or game pieces. Don't use them as passwords: a short string of letters is easy to guess, so use a password manager for that."},
 [{"q": "Can I generate more than one letter at a time?", "a": "Yes. Use the \"Generate several letters at once\" box under the results. Pick how many, the case and whether repeats are allowed."},
  {"q": "Can I get lowercase letters?", "a": "Yes. In the \"Generate several letters at once\" box, set Case to abc, or Mixed for a random mix of upper and lower case."}],
 how=["Pick a preset (A–Z, Vowels, Consonants or No Q, X, Z) or edit the letters in the list.", "Spin the wheel for one letter, or use \"Generate several letters at once\" to get a whole set.", "Turn on \"Remove winner\" (or \"No repeats\" for a set) so no letter comes up twice."],
 description="Random letter generator: spin the alphabet wheel for a letter A–Z, or generate several at once in upper or lower case. Vowels, consonants or no hard letters.")

_t1("random-country-generator",
 {"title": "Generate several countries at once", "help": "Draws from the current list, so a region preset limits it to that region.", "button": "Generate countries", "n": 5},
 {"h2": "Generate a list of random countries", "body":
  "To get several countries in one go, use the **Generate several countries at once** box under the results. Choose how many, keep **No repeats** ticked, and press **Generate countries**. Each country is listed with its flag, and **Copy** gives you a plain list, one country per line. Choose a region preset first to keep the list to that region.\n\n"
  "**No repeats** matters more than it seems. If 30 students each spin the full wheel of 193 countries, there's about a **91% chance** that at least two of them land on the same country. Even with 17 students it's more likely than not. Generating 30 countries with No repeats on gives every student a different one in a single click.\n\n"
  "- **Class research projects.** Generate one country per student, then paste the list into your class document.\n"
  "- **Party draws.** Each guest gets a country for a food, flag or costume theme.\n"
  "- **Travel shortlist.** Generate five countries in one region and compare them before choosing one."},
 [{"q": "Can I generate several random countries at once?", "a": "Yes. Use the \"Generate several countries at once\" box under the results: up to 193 without repeats, each shown with its flag."}],
 how=["Choose all countries or one region.", "Spin the wheel for one country, or use \"Generate several countries at once\" for a list.", "Turn on \"Remove winner\" (or \"No repeats\" for a list) so no country comes up twice."],
 description="Random country generator: spin for one of the 193 UN countries, or generate a list with flags. Filter by Africa, Americas, Asia, Europe or Oceania. Free.")

_t1("random-state-generator",
 {"title": "Generate several states at once", "help": "Draws from the current list, so a region preset limits it to that region.", "button": "Generate states", "n": 5},
 {"h2": "Generate a list of random states", "body":
  "The **Generate several states at once** box under the results gives you a whole list in one click. Pick how many, keep **No repeats** ticked, and press **Generate states**. Choose a Census region first if you want, say, five states in the West only. **Copy** gives a plain list, one state per line.\n\n"
  "If you spin the full wheel 10 times with repeats allowed, there's about a **62% chance** that at least one state comes up twice, and at 9 spins it's already more likely than not. Generating 10 with No repeats on avoids that.\n\n"
  "- **Road-trip shortlist.** Generate five states in your region, then plan the route.\n"
  "- **Classroom state reports.** One state per student, no two the same.\n"
  "- **License-plate bingo.** Generate 9 or 16 states for each player's card."},
 [{"q": "Can I generate several random states at once?", "a": "Yes. Use the \"Generate several states at once\" box under the results: up to 50 without repeats, or 51 with the \"50 states + DC\" preset."}],
 how=["Choose all states or a region.", "Spin for one state, or use \"Generate several states at once\" for a list.", "Turn on \"Remove winner\" (or \"No repeats\" for a list) to visit every state once."],
 description="Random state generator: spin for one of the 50 US states, or generate a list at once. Filter by Northeast, Midwest, South or West. Free, no sign-up.")

_t1("random-nfl-team-generator",
 {"title": "Pick several teams at once", "help": "Give everyone in a pool a team in one click. No repeats keeps every team different.", "button": "Pick teams", "n": 4},
 {"h2": "Give everyone a team in one click", "body":
  "Running a pool or a watch party? Use the **Pick several teams at once** box under the results. Enter how many people you have, keep **No repeats** ticked and press **Pick teams**: everyone gets a different team, and **Copy** gives you the list to paste into a group chat. Choose the AFC, the NFC or a division first to keep the pick to that group.\n\n"
  "Spinning one at a time with repeats allowed clashes fast. With 8 people each spinning all 32 teams, there's about a **61% chance** at least two get the same team, and with 7 people it's already more likely than not. Read the list from top to bottom and assign the teams to people in a fixed order, such as alphabetical, so nobody can argue about who got which."},
 [{"q": "Can I pick several NFL teams at once?", "a": "Yes. Use the \"Pick several teams at once\" box under the results. With No repeats on, you can pick up to 32 different teams."}],
 how=["Choose all teams, a conference or a division.", "Spin the NFL team wheel, or use \"Pick several teams at once\" to give everyone a team.", "Use \"Remove winner\" (or \"No repeats\") so each person gets a different team."],
 at=0,
 title="NFL Team Wheel – Random NFL Team Generator | Wheelova",
 description="Spin the NFL team wheel to pick a random team from all 32, or from the AFC, NFC or one division. Pick several at once for pools and parties. Free, no sign-up.",
 h1="NFL Team Wheel",
 subhead="Spin to pick one of the 32 NFL teams, or narrow it to a conference or division.")
# keep "How the NFL team wheel works" as the first section
_ns = UPGRADES["random-nfl-team-generator"]["sections"]; _ns.insert(0, _ns.pop(1))

# ---- Phase 4b (Nov 27 2026): Tier-1 batch 2 (NBA, color). Food + pair live in tier1.py (not in UPGRADES).
_T1_UPD = "2026-11-27"
_t1("random-nba-team-generator",
 {"title": "Pick several teams at once", "help": "Give everyone a team in one click. No repeats keeps every team different.", "button": "Pick teams", "n": 4},
 {"h2": "Give everyone a team in one click", "body":
  "For an NBA 2K night, a bracket pool or a watch party, use the **Pick several teams at once** box under the results. Enter how many people you have, keep **No repeats** ticked and press **Pick teams**. Everyone gets a different team, and **Copy** gives you the list to paste into a group chat. Pick a conference or division first to keep the draw inside it.\n\n"
  "Taking turns on the wheel with repeats allowed causes clashes sooner than people expect. With 6 people each spinning all 30 teams, there's about a **41% chance** two of them land on the same team. At 7 people it's more likely than not, and at 8 it's about **64%**. Assign the list to people in a fixed order, such as alphabetical, so there's no argument about who got which team."},
 [{"q": "Can I pick several NBA teams at once?", "a": "Yes. Use the \"Pick several teams at once\" box under the results. With No repeats on, you can pick up to 30 different teams."}],
 how=["Choose all teams, a conference or a division.", "Spin the NBA wheel, or use \"Pick several teams at once\" to give everyone a team.", "Turn on \"Remove winner\" (or \"No repeats\") so each person gets a different team."],
 title="NBA Wheel – Random NBA Team Generator (All 30 Teams) | Wheelova",
 description="Spin the NBA wheel to pick a random team from all 30, or from the East, West or one division. Pick several at once for 2K nights and pools. Free, no sign-up.",
 subhead="Spin the NBA wheel to pick one of the 30 teams, or narrow it to a conference or division.")

_t1("color-wheel",
 {"title": "Generate a color palette", "help": "Picks several colors from the list, each with its swatch and hex code.", "button": "Generate palette", "n": 5},
 {"h2": "Generate a random color palette", "body":
  "To get several colors at once, use the **Generate a color palette** box under the results. Choose how many colors, keep **No repeats** ticked and press **Generate palette**. Each color is listed with its swatch and hex code, and **Copy** gives you one line per color, such as \"Coral #FF7F50\", ready to paste into notes or a design file. It draws from the current list, so choose Pastels or Hair colors first to stay within that set.\n\n"
  "Leave No repeats on for palettes. Drawing 5 colors from the 12 Basic colors with repeats allowed gives about a **62% chance** that at least one color appears twice.\n\n"
  "- **Art challenge.** Generate 3 colors and make a drawing using only those.\n"
  "- **Sports day or house teams.** One color per team, no two the same.\n"
  "- **Outfit or room palette.** Generate 3 to 5 colors and build an outfit or a mood board around them."},
 [{"q": "Can I generate several random colors at once?", "a": "Yes. Use the \"Generate a color palette\" box under the results. Each color comes with its swatch and hex code, and Copy gives you the list."}],
 how=["Pick a preset (Rainbow, Basic, Primary, Pastels or Hair colors) or type your own color names, one per line.", "Spin the color wheel for one color, or use \"Generate a color palette\" for several.", "Read the color name, swatch and hex code. Turn on Remove winner (or No repeats) to avoid repeats."],
 title="Color Wheel Spinner – Random Color Generator | Wheelova",
 description="Spin the color wheel for a random color with its name, swatch and hex code, or generate a palette at once. Rainbow, basic, pastel or hair colors.",
 h1="Color Wheel Spinner",
 subhead="A random color generator: spin for a color and get its name, a swatch and its hex code.")

# ---- Phase 4c (Nov 27 2026): lucky wheel kept as the prize wheel (not merged into raffle); prize-odds panel
_lw = UPGRADES["lucky-wheel"]
_lw.update({
 "oddsPanel": True, "updated": "2026-11-27",
 "title": "Lucky Wheel – Prize Wheel with Custom Odds | Wheelova",
 "description": "Make a lucky prize wheel with your own prizes, set how many slices each gets and see every prize's exact chance. Plan prize stock for events. Free, no sign-up.",
 "subhead": "A prize wheel you control: add prizes, set the odds, spin to win.",
 "howTo": ["Replace the sample prizes with your own, one per line.", "Use + and − in the Prize odds box to give each prize more or fewer slices, and check its chance.", "Optionally enter how many spins you expect, then spin and hand out the prize."],
})
_lw["sections"].insert(1, {"h2": "See every prize's chance before you spin", "body":
 "The **Prize odds** box next to the wheel shows each prize once, with how many slices it has, its chance as a percentage and as \"1 in N\". Press **+** or **−** to add or remove a slice of a prize, and the wheel and the percentages update together. Removing a prize's last slice takes it off the wheel, and you can undo that.\n\n"
 "Enter the number of spins you expect in **Planned spins** and the box adds an **≈ wins** column: the average number of times each prize will come up. That's the number to plan your prize stock from.\n\n"
 "Identical prizes are grouped even if you typed them in different places on the list, and capital letters don't matter: \"Try again\" and \"try again\" count as one prize."})
for _s in _lw["sections"]:
    if _s["h2"] == "Budgeting prizes for an event":
        _s["body"] += ("\n\nHow much extra? Take that 200-spin event with a 25% prize. On average it comes up 50 times, but in about 1 event in 20 it comes up **61 times or more**, and in about 1 in 100 it reaches **66**. So stock around 60 to 65 to be safe, or set a cut-off: when the stock runs out, change that slice to \"Try again\" with the **−** button and add another prize with **+**."
                       "\n\nIt works the other way too. A grand prize that is 1 of 20 slices (5%) is almost certain to be won at least once over 200 spins (the chance it never comes up is under 0.01%). If you only have one, turn on **Remove winner** so it leaves the wheel once it's won.")
_lw["faq"].insert(1, {"q": "How do I see the chance of each prize?", "a": "Look at the Prize odds box next to the wheel. It lists every prize with its number of slices, its chance as a percentage and as \"1 in N\". Use + and − to change a prize's slices."})
for _f in _lw["faq"]:
    if _f["q"] == "How many of each prize will I give away?":
        _f["a"] = "Enter your expected number of spins in Planned spins in the Prize odds box: the ≈ wins column shows the average for each prize. Real counts vary, so keep some spare stock."

# ---- Weak-pages Phase 1 (Nov 28 2026): NFL/NBA/MLB de-clone — exact-term H1s, league-only sections, unique FAQs
_W1 = "2026-11-28"
def _sec(slug, h2):
    for s in UPGRADES[slug]["sections"]:
        if s["h2"] == h2: return s
    raise KeyError((slug, h2))
def _faq(slug, q):
    for f in UPGRADES[slug]["faq"]:
        if f["q"] == q: return f
    raise KeyError((slug, q))
def _ins_after(slug, after_h2, sec):
    L = UPGRADES[slug]["sections"]; i = [s["h2"] for s in L].index(after_h2); L.insert(i + 1, sec)

# NFL
_n = UPGRADES["random-nfl-team-generator"]
_n.update({"updated": _W1, "title": "Random NFL Team Generator – Spin the NFL Team Wheel | Wheelova", "h1": "Random NFL Team Generator",
 "subhead": "A random NFL team generator: spin the NFL team wheel for one of the 32 teams, or narrow it to a conference or division.",
 "description": "Random NFL team generator: spin a wheel of all 32 NFL teams, or just the AFC, NFC or one division. Pick several at once for pools. Free, no sign-up."})
_ins_after("random-nfl-team-generator", "How the NFL team wheel works", {"h2": "Spin a wheel of NFL teams", "body":
 "The wheel opens with all 32 teams loaded, so the random NFL team generator works with one tap. The presets above the list change what's on the wheel of NFL teams:\n\n"
 "| Preset | Teams on the wheel | Chance for each team |\n|---|---|---|\n"
 "| All 32 teams | 32 | 1 in 32 (3.1%) |\n| AFC or NFC | 16 | 1 in 16 (6.25%) |\n| One division (e.g. NFC North) | 4 | 1 in 4 (25%) |\n\n"
 "To leave out a team, delete its line from the list; the wheel redraws at once. To favour a team, add its name a second time and it gets two slices. Turn on **Remove winner** if every person needs a different team, and the NFL team wheel shrinks after each spin until everyone has one."})
_f = _sec("random-nfl-team-generator", "Set a fantasy football draft order")
_f["h2"] = "Random NFL team for fantasy football and mock drafts"
_f["body"] = ("A random NFL team generator settles the arguments that come with any fantasy or friends' league:\n\n"
 "- **Fantasy defense (D/ST) roulette.** Late in the draft, spin the NFL team wheel and take whichever defense lands.\n"
 "- **Mock-draft assignments.** Give every friend a team with **Pick several teams at once**, then each of you drafts for that franchise.\n"
 "- **Madden franchise mode.** Spin for the team you'll rebuild, or use a division preset for a rivalry-only challenge.\n"
 "- **Survivor pools.** Each week you pick one team to win, and you can't reuse a team all season. Load the teams you haven't used yet and spin when you can't decide.\n"
 "- **Game-day watch parties.** Everyone spins a team at kickoff and roots for it all afternoon.\n\n") + _f["body"]
_faq("random-nfl-team-generator", "Is this affiliated with the NFL?")["a"] = "No. Wheelova is independent and isn't endorsed by the National Football League or its clubs; team names appear only so you can tell the 32 teams apart."
_n["faq"] += [
 {"q": "How do I pick a random NFL team for fantasy football?", "a": "Spin the random NFL team generator once per manager, or use Pick several teams at once with No repeats on so every manager gets a different team for a defense draft or a team-based league."},
 {"q": "Can I spin a wheel of NFL teams from one division only?", "a": "Yes. Choose a division preset, such as AFC West or NFC South, and only those four teams go on the wheel, each with a 25% chance."},
]

# NBA
_b = UPGRADES["random-nba-team-generator"]; _b["updated"] = _W1
_t = _sec("random-nba-team-generator", "All 30 NBA teams by division"); _t["h2"] = "All 30 NBA teams by conference"
from data import NBA_CONF
_t["body"] = ("The NBA splits its 30 teams into the **Eastern** and **Western Conference**, 15 each, with three divisions of five teams in every conference.\n\n"
 "| Conference | Division | Teams |\n|---|---|---|\n" + "".join(f"| {c} | {d} | {', '.join(NBA[d])} |\n" for c, ds in NBA_CONF.items() for d in ds) +
 "\nUse the **Eastern Conference** or **Western Conference** preset to spin within one side of the league, or a division preset for five teams.")
_ins_after("random-nba-team-generator", "Simulate the NBA draft lottery", {"h2": "Random NBA team for fantasy basketball and 2K", "body":
 "- **Fantasy basketball draft order.** Spin your managers' names (or one team each) with **Remove winner** on to set the order before a head-to-head or rotisserie draft.\n"
 "- **NBA 2K MyLeague or MyNBA.** Spin for the franchise you'll take over. Rebuilding a random team is a popular challenge; a division preset keeps it to five rivals.\n"
 "- **Random team challenge.** Two players each spin a team and play the matchup the wheel picks, no rerolls.\n"
 "- **Playoff or bracket pools.** Hand out teams with **Pick several teams at once** so nobody fights over the favourites.\n\n"
 "With all 30 teams on the wheel each one has a 1 in 30 (3.3%) chance; within a conference it's 1 in 15, and within a division 1 in 5."})
_faq("random-nba-team-generator", "Is this affiliated with the NBA?")["a"] = "No. Wheelova is an independent tool with no connection to the National Basketball Association; the 30 team names are listed only so you can recognise them."
_b["faq"].append({"q": "Can I pick a random NBA team for NBA 2K?", "a": "Yes. Spin the wheel for the franchise you'll run in MyLeague or MyNBA, or choose a conference or division preset to narrow the choice first."})

# MLB
_m = UPGRADES["random-mlb-team-generator"]; _m["updated"] = _W1
_t = _sec("random-mlb-team-generator", "All 30 MLB teams by division"); _t["h2"] = "All 30 MLB teams — AL and NL"
_t["body"] = ("Major League Baseball has two leagues of 15 teams: the **American League (AL)** and the **National League (NL)**, each with East, Central and West divisions of five. Both leagues have used the designated hitter since 2022.\n\n"
 "| League | Division | Teams |\n|---|---|---|\n" + "".join(f"| {'American' if d.startswith('AL') else 'National'} | {d.split(' ',1)[1]} | {', '.join(MLB[d])} |\n" for d in MLB) +
 "\nPick **American League** or **National League** above the list to spin one league, or a division preset to spin five teams.")
_ins_after("random-mlb-team-generator", "How the MLB draft lottery works", {"h2": "Random MLB team for fantasy baseball and watch parties", "body":
 "- **Fantasy baseball.** Spin the order for a snake or auction draft, or give each manager a random real team to build a keeper roster around.\n"
 "- **Watch parties.** On a full slate, everyone spins a team and follows that game. A league preset keeps the night to AL or NL games.\n"
 "- **Ballpark bucket list.** Spin for the next stadium to visit; turn on **Remove winner** and the wheel tracks which teams' parks you still have left.\n"
 "- **MLB The Show franchise.** Spin for a random team to manage, or spin within one division for a rivalry-only season.\n"
 "- **Classroom geography.** Spin a team, then find its city on a map.\n\n"
 "Each of the 30 teams has a 1 in 30 (3.3%) chance on the full wheel, 1 in 15 within a league and 1 in 5 within a division."})
_faq("random-mlb-team-generator", "Is this affiliated with MLB?")["a"] = "No. Wheelova has no relationship with Major League Baseball or any club. Team names appear only to identify the 30 teams on the wheel."
_m["faq"].append({"q": "Can I spin only American League or National League teams?", "a": "Yes. Choose the American League or National League preset and only that league's 15 teams go on the wheel, each with a 1 in 15 chance."})
_ins_after("random-mlb-team-generator", "Random MLB team for fantasy baseball and watch parties", {"h2": "Spin for a postseason pick", "body":
 "Since 2022, **12 teams** make the MLB postseason: six from each league, made up of the three division winners and three wild cards. The two division winners with the best records in each league skip the best-of-three Wild Card Series and go straight to the Division Series.\n\n"
 "For an October pool, wait until the field is set, delete the 18 teams that missed out, and spin the remaining 12 with **Remove winner** on so each friend gets a different contender. Before the season, spin all 30 for a pick-your-champion pool, and keep the list: whoever drew the eventual World Series winner takes the pot."})

# ---- Weak-pages Phase 2 (Nov 28 2026): "wheel of names" placement on the name picker (title keeps Random Name Picker first)
_np = UPGRADES["name-picker-wheel"]
_np.update({"updated": "2026-11-28", "title": "Random Name Picker – Spin the Wheel of Names | Wheelova",
 "subhead": "A free wheel of names: paste your list, spin, and pick a name at random. No ads, no sign-up."})
_np["sections"].insert(0, {"h2": "A free wheel of names — no ads, no sign-up", "body":
 "This random name picker is a wheel of names you can use straight away: paste or type the names, one per line, and press **SPIN**. There's no account to create, no ads over the wheel, and your list is saved only in your browser, never on our servers.\n\n"
 "It picks names from **your** list. If you need brand-new names instead, for a story character or a game, use the [Random Name Generator](/random-name-generator). "
 "Every spin is drawn with your browser's secure random generator, and we published [our 3,000,000-spin fairness study](/is-the-wheel-random) with the raw data, so you can check that no name is favoured."})
for _s in _np["sections"]:
    if _s["h2"] == "Presentation order in one minute":
        _s["body"] += ("\n\nTeachers often keep one wheel of names per class: save each list under **My saved wheels**, load it at the start of the lesson, and the same wheel of names is ready for presentation order, reading turns or choosing who answers next.")
        break
else:
    raise KeyError("Presentation order in one minute")
_np["faq"] += [
 {"q": "Is Wheelova the same as Wheel of Names?", "a": "No. Wheelova is an independent site and isn't affiliated with wheelofnames.com. It does the same job: you spin a wheel of names to pick someone fairly. The tool has no ads and no sign-up, and its randomness is tested in a public study with raw data you can download."},
 {"q": "Is a wheel of names rigged?", "a": "Not here. Every spin uses your browser's crypto.getRandomValues(), and each name has an equal slice and an equal chance. Our fairness study ran 3,000,000 spins across three wheels and found every entry won about as often as chance predicts."},
]
