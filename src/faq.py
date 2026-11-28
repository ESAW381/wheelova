# /faq — Wheelova help & FAQ. Answers describe only what the product actually does.
FAQ_PAGE = {
 "slug": "faq",
 "title": "Wheelova FAQ – Randomness, Saving, Sharing & Embeds",
 "desc": "Answers about Wheelova: is the wheel truly random, can it be rigged, how saving and share links work, embedding in websites and OBS, and classroom use.",
 "h1": "Frequently asked questions",
 "sub": "How the wheel picks, where your entries are kept, and how to share, embed and present it.",
 "sections": [
  ("Randomness and fairness", "random", [
   ("Is the wheel truly random?",
    "Yes, in the way that matters for games, lessons and draws. Every spin uses your browser's `crypto.getRandomValues()`, which [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues) describes as a cryptographically secure pseudo-random generator seeded with system entropy. "
    "The random number decides how far the wheel turns, and the winner is whichever slice stops under the pointer. Each spin is independent of the last one. "
    "We tested this with 1,000,000 spins per wheel: see the [fairness study](/is-the-wheel-random) for the results and raw data."),
   ("Does every entry have the same chance?",
    "Yes, as long as each entry appears once. All slices are the same size, so with 8 unique entries each has a 1 in 8 (12.5%) chance. "
    "If you type the same entry twice, it gets two slices and twice the chance. That is how you weight the wheel on purpose."),
   ("Why did I get the same result twice in a row?",
    "Because each spin is independent, repeats are normal. With 2 entries, the same result comes up twice in a row half the time. With 10 entries, it happens on 1 spin in 10. "
    "If you want each entry to win only once, turn on **Remove winner after each spin**. Our guide to [spin wheel probability](/guides/spin-wheel-probability) shows how often repeats happen on wheels of different sizes."),
   ("I spun several times and one entry came up more than the others. Is something wrong?",
    "Probably not. Over a handful of spins, uneven results are expected. Spin a 4-slice wheel 20 times and you will rarely see exactly 5 of each. "
    "The counts only even out over hundreds or thousands of spins."),
   ("Is the Shuffle button random too?",
    "Yes. Shuffle reorders your list with the Fisher–Yates method, using the same secure random source. It changes where entries sit on the wheel, not their chances: equal slices stay equal."),
   ("Can the wheel be rigged?",
    "Wheelova has no hidden setting that chooses a winner in advance, and the result is never decided by entry position or name. "
    "But whoever controls the device controls the list, so for public draws, show the full list on screen before you spin, keep duplicates out unless everyone agreed to them, and spin live or record the screen. The [fairness study](/is-the-wheel-random) lists the common ways draws are manipulated and a checklist for checking one."),
  ]),
  ("Using the wheel", "use", [
   ("How do I use Wheelova?",
    "Type or paste your entries into the box, one per line, then press **Spin** or the Space bar. The winner appears in a pop-up and in the Results list. "
    "Ready-made wheels, such as the [Yes or No Wheel](/yes-or-no-wheel) or the [Name Picker Wheel](/name-picker-wheel), come with their own entries and presets. For a full walkthrough, see [how to make a custom spinning wheel](/guides/make-custom-spinning-wheel)."),
   ("Can I import names from a CSV or Excel file?",
    "Yes. Press **Import** above the entries box and choose a CSV, TSV or text file. If the file has several columns, pick the one you want and say whether the first row is a header. For an Excel file, save it as CSV first, or copy the column and paste it into the box. The file is read in your browser and is not uploaded. Up to 2,000 entries are imported."),
   ("How many entries can I add?",
    "There is no fixed limit. Text gets smaller as you add more, so up to about 50 entries reads well on a projector. Share links carry up to 1,000 entries."),
   ("Can I change how long the wheel spins?",
    "Yes. Open **Settings** under the entries box and choose Fast, Normal or Slow. Your choice is saved in your browser. If your device is set to reduce motion, the wheel stops almost instantly whatever you choose."),
   ("Can I change the text in the winner pop-up?",
    "Yes. In **Settings**, type your own heading, for example \"Today's presenter\" or \"Congratulations!\". Leave it empty to use the default."),
   ("Can I change the wheel's colors?",
    "Yes. Open **Settings** and choose a color set under **Wheel colors**: Pastel, Ocean, Sunset, Forest, Grayscale or a color-blind friendly set, or pick **Custom** and choose six colors yourself. Your choice is saved in your browser, and share links and embeds keep the colors you picked."),
   ("Can I turn off the sound?",
    "Yes. Use the **Sound** switch under the entries. Custom sounds and music are not available."),
   ("Can I use more than one wheel at a time?",
    "Each wheel page keeps its own list, so you can open the [Name Picker Wheel](/name-picker-wheel) and the [Decision Wheel](/decision-wheel) in two tabs and use both. "
    "Two tabs of the same page share one saved list."),
  ]),
  ("Saving and privacy", "save", [
   ("Do I need an account?",
    "No. There is nothing to sign up for. Open the page and spin."),
   ("How is my wheel saved?",
    "Your entries save automatically in your own browser (local storage) each time you type. They are there when you come back on the same device and browser."),
   ("Can I open my wheel on another device?",
    "Not automatically, because nothing is stored on our servers. Use **Share link** to copy a link with your entries inside it, and open that link on the other device."),
   ("Why did my entries disappear?",
    "Usually because the browser's site data was cleared, or you used a private window, which forgets everything when closed. To keep a list safe, save its share link somewhere."),
   ("Is my data private?",
    "Your entries never leave your device unless you create a share link. A share link carries the entries inside it (encoded, not encrypted), so anyone with the link can read them; we never store them. "
    "The wheel and your entries are masked from our analytics tool, and it is not loaded at all on shared-wheel links. Read the [privacy policy](/privacy) for the details."),
  ]),
  ("Sharing and embedding", "share", [
   ("How do I share a wheel?",
    "Press **Share link** and copy the link. Anyone who opens it sees your wheel with the same entries, and their changes do not affect your copy. Because the entries are readable by anyone who has the link, avoid sharing lists with private information."),
   ("Why doesn't my shared link update when I change my wheel?",
    "The entries are stored inside the link itself, so a link is a snapshot. After you edit the wheel, create a new link."),
   ("Can I put the wheel on my website or blog?",
    "Yes. Press **Embed** and copy the code into your page's HTML. It shows a working wheel with your entries and a small credit link."),
   ("Can I embed the wheel in Google Sites?",
    "Yes. In Google Sites, choose **Insert → Embed → Embed code**, paste the code from Wheelova's **Embed** button, and resize the box so the whole wheel shows."),
   ("Can I use the wheel in OBS or a live stream?",
    "Yes. Press **Embed**, copy just the web address inside `src=\"…\"`, then add a **Browser** source in OBS with that address. Set the size to about 560 × 560. "
    "Click into the source with **Interact** to spin it during the stream."),
   ("Can I put the wheel in Google Slides or PowerPoint?",
    "Slides cannot run a live wheel inside the presentation. The simplest option is a link on your slide that opens the wheel, then **fullscreen mode** (press F) to present it."),
  ]),
  ("Classroom and giveaways", "class", [
   ("How can I use the wheel in class?",
    "Paste your class list into the [Name Picker Wheel](/name-picker-wheel) and turn on **Remove winner** so every student gets a turn. Press F for fullscreen on the projector. "
    "Teachers also use it for presentation order, groups (try the [Random Team Generator](/random-team-generator)) and quick quiz games. Our [classroom guide](/guides/random-name-picker-classroom) has 25 more ideas."),
   ("How do I pick a winner from survey or form responses?",
    "Export the responses to a spreadsheet (Google Forms can send them to Google Sheets), copy the column of names or emails, and paste it into the [Raffle Wheel](/raffle-wheel). Remove duplicates first if each person should have one chance."),
   ("Can I use Wheelova for an official giveaway?",
    "You can use it to pick the winner fairly and visibly. Whether your giveaway is legal is a separate question: rules for prize draws differ by country and by social platform, so check them before you launch. The [Raffle Wheel](/raffle-wheel) and our [fair giveaway guide](/guides/fair-giveaway) cover running a fair, recorded draw."),
  ]),
  ("Devices and browsers", "devices", [
   ("Which devices and browsers work?",
    "Any recent version of Chrome, Safari, Edge or Firefox, on phones, tablets and computers. Nothing to install."),
   ("Why isn't true fullscreen available on iPhone?",
    "iPhone browsers don't let websites enter true fullscreen. On iPhone, fullscreen mode enlarges the wheel to fill the browser window instead."),
   ("Can I add Wheelova to my phone's home screen?",
    "Yes. In Safari, tap **Share → Add to Home Screen**. In Chrome on Android, open the menu and tap **Add to Home screen**. It opens like an app, but it needs an internet connection."),
  ]),
  ("About Wheelova", "about", [
   ("Is Wheelova free?",
    "Yes. Every tool is free with no sign-up and no ads at the moment. If that changes, the [privacy policy](/privacy) will be updated first."),
   ("Who makes Wheelova?",
    "Wheelova is an independent site. Guides are written and reviewed by Sajid Ali, Editor. Read more on the [About page](/about)."),
   ("How do I report a problem or suggest a feature?",
    "Email [support@wheelova.com](mailto:support@wheelova.com). Corrections to our guides are welcome too."),
  ]),
 ],
}

# ---- Weak-pages Phase 2 (Nov 28 2026): more answers, all describing live behaviour only
_ADD = {
 "random": [
  ("How does the wheel decide where it stops?",
   "Before the wheel starts turning, your browser draws a secure random number with `crypto.getRandomValues()`. That number sets the final stopping angle, and the animation simply slows the wheel down until it reaches it. The winner is whichever slice ends up under the pointer. Spin speed, sound and colors only change how the spin looks, never which entry wins."),
  ("Can I check the fairness myself?",
   "Yes. The [fairness study](/is-the-wheel-random) publishes the method, the results for 3,000,000 spins on 2, 6 and 10-entry wheels, and the raw data, one digit per spin, so you can run your own tests on it. You can also make a quick check at home: spin an 8-entry wheel 200 times with the results list open and count. Expect about 25 wins each, with normal ups and downs."),
 ],
 "save": [
  ("How many lists can I save?",
   "Up to 50 named lists under **My saved wheels**, all stored in this browser. Delete one to make room for another. Your current list is also saved automatically as you type, so closing the tab won't lose it. Saved lists stay on this device and browser only; use a share link to move a list to another device."),
  ("Does clearing my browser data delete my wheels?",
   "Yes. Your lists live in your browser's local storage, so clearing site data, using a cleaning app or browsing in a private window removes them, and private windows forget them when closed. To keep a copy, create a share link and bookmark it: the entries are inside the link, so it rebuilds the wheel anywhere."),
  ("Can I keep a record of who won?",
   "Yes. Every spin is added to the results list beside the wheel, with the time. Press **CSV** to download the list as a spreadsheet with the spin number, winner and time, which is useful for a giveaway record or a class participation log. The results list is cleared when you reload the page, so download it first if you need to keep it."),
 ],
 "share": [
  ("How long does a share link last?",
   "As long as you keep it. The entries are encoded inside the link itself, so nothing expires on our side and there's no server copy to delete. The link always opens the wheel exactly as it was when you created it. If you change the list later, create a new link."),
  ("Can I share a wheel without showing the names?",
   "No. A share link has to carry the entries to rebuild the wheel, so anyone with the link can read them. For a private list, share your screen instead, or use the fullscreen view on a projector so people see the spin without getting the list."),
 ],
 "class": [
  ("How do I make sure every student gets a turn?",
   "Turn on **Remove winner after each spin**. Each name leaves the wheel once it's picked, so nobody is chosen twice until everyone has had a turn. If you remove someone by mistake, press **Undo** in the message that appears. When the wheel is empty, reload your saved class list to start a new round."),
  ("Can I show the wheel on a projector or smartboard?",
   "Yes. Press the fullscreen button or the **F** key to fill the screen with the wheel, and press **Esc** to leave. Use **Space** to spin from your keyboard, or tap the wheel on a touch board. For several lists at once, such as a student wheel and a question wheel, use **+ Add wheel**."),
 ],
}
for _title, _id, _qs in FAQ_PAGE["sections"]:
    if _id in _ADD:
        _qs.extend(_ADD.pop(_id))
assert not _ADD, f"unknown FAQ section ids: {list(_ADD)}"
_ADD2 = {
 "use": [
  ("Can I give some entries a bigger chance?",
   "Yes. Type an entry more than once and it gets that many slices: \"Pizza\" three times and \"Tacos\" once gives Pizza a 3 in 4 (75%) chance. For prizes, the [Lucky Wheel](/lucky-wheel) has a **Prize odds** box that shows each prize's exact chance and lets you add or remove slices with + and −. Equal entries always have exactly equal chances."),
  ("How do I pick several winners in a row?",
   "Turn on **Remove winner after each spin** and spin once per winner. Each winner leaves the wheel, so nobody can win twice, and the results list keeps them in order: first spin, first place. Press **CSV** to download that order. The team and sports generators also have a box under the results that picks several at once in one click."),
 ],
 "about": [
  ("Is Wheelova available in other languages?",
   "Yes. Besides English, there are Spanish pages, starting with the [ruleta aleatoria](/es), plus a French [roue aléatoire](/fr) and a Vietnamese [vòng quay may mắn](/vi). They use the same wheel, the same random generator and the same privacy rules: your entries stay in your browser in every language."),
 ],
}
for _title, _id, _qs in FAQ_PAGE["sections"]:
    if _id in _ADD2:
        _qs.extend(_ADD2.pop(_id))
assert not _ADD2
_ADD3 = {
 "share": [
  ("Can I edit a wheel someone shared with me?",
   "Yes. A shared link opens the wheel with a note at the top saying you're viewing a shared wheel, and your own saved list stays untouched. Press **Keep this as my list** to make it yours, then edit the entries freely. Press **Back to my list** to return to your own wheel without keeping the shared one."),
 ],
 "devices": [
  ("Does Wheelova work offline?",
   "Not fully. You need a connection to load the page, and there's no offline mode. Once a page has loaded, though, every spin happens inside your browser, so a short drop in Wi-Fi during a lesson or a draw won't stop the wheel. Reload the page once you're back online if anything looks out of date."),
 ],
}
for _title, _id, _qs in FAQ_PAGE["sections"]:
    if _id in _ADD3:
        _qs.extend(_ADD3.pop(_id))
assert not _ADD3
