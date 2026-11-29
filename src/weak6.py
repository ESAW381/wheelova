"""Weak pages Phase 6 (2026-11-29): /es/ruleta-de-numeros, number-wheel guide, /wheels hub, /about."""
D = "2026-11-29"

# ---------------------------------------------------------------- 6a Spanish number wheel
def es_apply(ES):
    p = next(x for x in ES if x["slug"] == "es/ruleta-de-numeros")
    p["updated"] = D
    p["title"] = "Ruleta de números aleatorios del 1 al 100 | Wheelova"
    p["description"] = "Ruleta de números gratis: del 1 al 10, del 1 al 100 o el rango que quieras. Gira y obtén un número al azar para sorteos, bingo y clase. Sin registro."
    new = [
     {"h2": "Ruleta de números del 1 al 10", "body":
      "Pulsa el botón **1–10** encima de la ruleta y se carga al instante con diez partes iguales. Cada número tiene un 10 % de probabilidad en cada giro.\n\n"
      "Es el rango más útil para decisiones rápidas y juegos pequeños:\n\n"
      "- **Puntuar del 1 al 10:** «¿cuántas flexiones?», «¿cuántos minutos de descanso?».\n"
      "- **Elegir a alguien en un grupo de hasta diez:** numera a las personas y gira.\n"
      "- **Sustituir un dado de diez caras** en juegos de mesa o de rol.\n"
      "- **Tablas de multiplicar:** gira dos veces y multiplica los dos números.\n\n"
      "Con 1–10 los números se leen bien incluso en el móvil, así que es la opción cómoda para jugar en la mesa."},
     {"h2": "Ruleta de números del 1 al 100", "body":
      "Pulsa **1–100** y la ruleta se llena con cien partes. Cada número tiene un 1 % de probabilidad, así que la ruleta del 1 al 100 sirve para sorteos con muchas papeletas, retos y juegos de adivinar.\n\n"
      "- **Sorteo con papeletas del 1 al 100:** activa «Quitar al ganador» para que ningún número salga dos veces.\n"
      "- **Juego de adivinar el número:** gira sin mirar y el resto adivina con pistas de «más alto» o «más bajo».\n"
      "- **Elegir una página o una pregunta** de un libro o un banco de ejercicios.\n\n"
      "Con cien partes las etiquetas son pequeñas. En clase o en un directo, proyecta la pantalla o usa el modo pantalla completa. Si solo necesitas el número y no la animación, un generador en lista es más rápido."},
     {"h2": "Otros rangos: del 1 al 20, del 1 al 50 o el que quieras", "body":
      "Además de 1–10 y 1–100 tienes los botones **1–20** y **1–50**. Para cualquier otro rango, escribe el primer número en «Desde», el último en «Hasta» y pulsa «Crear ruleta». Por ejemplo:\n\n"
      "| Para | Desde | Hasta |\n|---|---|---|\n| Un dado normal | 1 | 6 |\n| Bingo americano | 1 | 75 |\n| Bingo de 90 bolas | 1 | 90 |\n| Asientos de un aula de 30 | 1 | 30 |\n| Años de una década | 2020 | 2029 |\n\n"
      "Cada ruleta admite hasta 500 números."},
     {"h2": "La ruleta de números en clase", "body":
      "La ruleta de números funciona muy bien en el aula porque todo el grupo ve el giro y nadie puede decir que el profesor eligió a propósito.\n\n"
      "- **Turnos de participación:** asigna un número a cada alumno según la lista y gira para saber quién responde. Con «Quitar al ganador», todos salen antes de que nadie repita.\n"
      "- **Repaso de matemáticas:** gira dos números y pide la suma, la resta o el producto. Con 1–10 trabajas las tablas; con 1–100, el cálculo mental.\n"
      "- **Pares e impares, mayor o menor:** gira y pregunta si el número es par, primo o múltiplo de 5.\n"
      "- **Elegir la pregunta del examen o del trabajo:** numera las preguntas y deja que la ruleta decida el orden.\n"
      "- **Grupos al azar:** gira para cada alumno un número del 1 al 4 y forma cuatro equipos.\n\n"
      "Los números que escribes se guardan solo en tu navegador, así que puedes usar la ruleta con una lista de clase sin subir datos a ningún servidor."},
     {"h2": "¿Es una ruleta aleatoria de verdad?", "body":
      "Sí. La ruleta de números usa el mismo sistema que nuestra [ruleta aleatoria](/es) principal: el generador criptográfico del navegador decide dónde se detiene, y cada parte tiene exactamente el mismo tamaño. Si quieres una ruleta con nombres u opciones en vez de números, vuelve a la [ruleta aleatoria online](/es) y escribe lo que quieras."},
    ]
    names = [s["h2"] for s in p["sections"]]
    i = names.index("Probabilidades y repeticiones")
    p["sections"][i:i] = new[:3]
    j = names.index("Tus propias listas de números") + 3
    p["sections"][j:j] = new[3:]
    p["faq"] += [
     {"q": "¿Cómo hago una ruleta de números del 1 al 10?", "a": "Pulsa el botón 1–10 encima de la ruleta. Se carga con diez partes iguales y cada número tiene un 10 % de probabilidad."},
     {"q": "¿Puedo usar la ruleta de números en clase?", "a": "Sí. Numera a tus alumnos o las preguntas, activa «Quitar al ganador» y gira. Todo el grupo ve el resultado y nadie repite hasta que han salido todos."},
    ]

# ---------------------------------------------------------------- 6b guide
GUIDE_ADD = """
## How each tool picks a number

The two tools reach the same kind of fair result in different ways.

**The wheel** turns your range into equal slices: 1 to 20 gives 20 slices of 18 degrees each. When you spin, a random stopping angle is drawn from the browser's secure random source, and the slice under the pointer at that angle wins. Because every slice covers the same angle, every number has the same chance. The animation is only presentation; the result is decided by that random angle.

**The generator** draws each number directly. To pick from 1 to 1,000, it takes a random value and maps it onto the 1,000 possible results using rejection sampling, which throws away the few values that would make some numbers slightly more likely. With **No repeats** on, it keeps drawing until it has the count you asked for without duplicates.

## Which tool for which job

| Job | Use | Why |
|---|---|---|
| Raffle with 1–200 paper tickets, drawn live | Number Wheel | The room sees each draw |
| Raffle with 5,000 online entries | Generator | Too many numbers for a wheel |
| Picking which student answers next | Number Wheel | The spin is part of the lesson |
| Choosing 25 random survey respondents from a numbered list | Generator | Many unique numbers in one click |
| Bingo night, 1–75 | Number Wheel | Calls one number at a time with Remove winner |
| Lottery-style picks, 6 from 1–49 | Generator | Six unique numbers at once |
| Settling "pick a number from 1 to 10" between two people | Either | Same odds; the wheel adds drama |
| Random page of a 400-page book | Either | A wheel can hold up to 500 numbers |

## A quick test you can run yourself

If you want to see that neither tool favours a number, try this. Set the [Number Wheel](/number-wheel) to 1 to 4 and spin 40 times, writing down each result. Then ask the [Random Number Generator](/random-number-generator) for 40 numbers from 1 to 4 with repeats allowed. Each number should appear about 10 times in both lists, give or take a few. Small samples wobble: seeing one number 14 times and another 6 times in 40 draws is normal. Over thousands of draws the counts even out, which is what our [1,000,000-spin test](/is-the-wheel-random) shows for the wheel.

## Mistakes to avoid

- **Typing a number twice in a custom list.** On the wheel, a number entered twice gets two slices and double the chance. Use the From and To fields to build a clean range.
- **Forgetting Remove winner in a draw.** Without it, the same ticket can win twice.
- **Using a giant wheel on a phone.** Past about 100 numbers the labels become hard to read; project the wheel or switch to the generator.
- **Treating either tool as a certified lottery.** Both are fine for games, classrooms and informal giveaways. Official lotteries and regulated prize draws can have their own legal rules.
"""
GUIDE_Q = """
**Can either tool pick decimal numbers?** No. Both pick whole numbers. For a decimal, pick a whole number and divide it: a number from 1 to 1,000 divided by 10 gives one decimal place.

**Does the wheel remember numbers between visits?** Yes. The wheel saves your current list in your browser, so the same range is there when you come back. Results are not kept after a reload, so copy them before you close the page.
"""

def guide_apply(G):
    G["updated"] = D
    b = G["body"]
    k = b.index("## What about repeats?")
    b = b[:k] + GUIDE_ADD.strip() + "\n\n" + b[k:]
    b = b.rstrip() + "\n" + GUIDE_Q
    G["body"] = b

# ---------------------------------------------------------------- 6c /wheels hub
HUB_INTRO = [
 ("Decision wheels", "Use a decision wheel when you are stuck between a few options and want a fair, quick answer. The [Yes or No Wheel](/yes-or-no-wheel) settles a single question, the [Decision Wheel](/decision-wheel) chooses between options you type, and the [Food Wheel](/food-wheel) ends the \"what should we eat?\" debate. For a pure 50/50 call, the [Coin Flip](/coin-flip) is the fastest choice."),
 ("Wheels for games and parties", "Party wheels add suspense to turns, dares and prizes. The [Truth or Dare Wheel](/truth-or-dare-wheel) comes with ready-made prompts, the [Lucky Wheel](/lucky-wheel) and [Mystery Wheel](/mystery-wheel) work well for prize draws and challenges, and the [Dice Roller](/dice-roller) replaces lost dice, including the polyhedral dice used in tabletop games."),
 ("Name pickers and group tools", "These tools are built for classrooms, teams and meetings. The [Name Picker Wheel](/name-picker-wheel) chooses one person at a time and can remove each winner so nobody is picked twice. The [Random Team Generator](/random-team-generator) splits a list into balanced groups, the [Random Pair Generator](/random-pair-generator) makes partners, and the [List Randomizer](/list-randomizer) shuffles a whole list into a fair order. To invent new names rather than pick from a list, use the [Random Name Generator](/random-name-generator)."),
 ("Number tools", "Choose the [Number Wheel](/number-wheel) when people should watch a number being drawn, and the [Random Number Generator](/random-number-generator) when you need many numbers or a big range. The guide to [number wheel vs random number generator](/guides/number-wheel-vs-random-number-generator) explains which fits your job."),
 ("Learning, geography and sports", "The [Random Country Generator](/random-country-generator), [Random State Generator](/random-state-generator) and [Flag Quiz](/flag-quiz) turn geography into a game, and the sports generators pick random [NFL](/random-nfl-team-generator), [NBA](/random-nba-team-generator) and [MLB](/random-mlb-team-generator) teams for fantasy drafts, watch parties and video-game seasons. For creative work, the [Random Word Wheel](/random-word-wheel), [Drawing Prompt Wheel](/drawing-prompt-wheel) and [Color Wheel](/color-wheel) give you a starting point."),
]
HUB_HOW = """## How to choose the right tool

- **You want people to watch the result:** use a wheel. The spin builds suspense and everyone sees it land.
- **You need a list you can copy:** use a generator. It gives you results instantly, in bulk.
- **Nobody should be picked twice:** turn on **Remove winner** on any wheel, or use the List Randomizer to put everyone in order at once.
- **Your options aren't covered here:** build your own on the [homepage wheel](/). Type anything, one option per line.

## What every tool has in common

Every Wheelova tool is free, has no sign-up and no ads, and runs entirely in your browser. Your entries are saved only on your own device. Every result comes from your browser's cryptographically secure random number generator, the same `crypto.getRandomValues()` source used for security features, and we publish a [1,000,000-spin fairness test](/is-the-wheel-random) with the raw data so you can check the wheel yourself. For step-by-step help, browse the [guides](/guides) or read the [FAQ](/faq).
"""
HUB_FAQ = [
 ("Are all Wheelova tools free?", "Yes. Every wheel and generator is free to use, with no account and no sign-up."),
 ("What is the difference between a wheel and a generator?", "A wheel shows one result at a time with a spinning animation, so people can watch the pick. A generator gives results instantly and can produce many at once, which is better for large lists and ranges."),
 ("Can I make my own wheel?", "Yes. Use the wheel on the Wheelova homepage, type your own options one per line, and spin. You can save it in your browser or share it with a link."),
 ("Are the results really random?", "Yes. Every tool uses your browser's cryptographically secure random number generator, and each pick is independent of the last. We tested the wheel with 1,000,000 spins per wheel and published the raw data."),
]

def hub_html(md, e):
    intro = "".join(f"<h2>{e(h)}</h2>\n{md(b)}\n" for h, b in HUB_INTRO)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in HUB_FAQ)
    top = f'<div class="prose" style="margin-top:28px;max-width:760px">{intro}</div>'
    bottom = (f'<div class="prose" style="margin-top:36px;max-width:760px">{md(HUB_HOW)}</div>'
              f'<h2 style="margin:36px 0 12px">Questions about Wheelova tools</h2><div style="max-width:860px">{faq}</div>')
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HUB_FAQ]}
    return top, bottom, ld

# ---------------------------------------------------------------- 6d /about
ABOUT_BODY = """## What Wheelova is
Wheelova is a free set of random-picking tools: a spin-the-wheel picker you can fill with anything, plus ready-made wheels and generators for names, numbers, teams, letters, countries, sports teams and more. Everything runs in your browser. There is no account to create, nothing to install and no ads around the wheel.

People use it for everyday things: a teacher choosing who answers next, a streamer drawing a giveaway winner live, a family deciding what to cook, a manager putting a meeting's speakers in a fair order. The tools are built so that each of those moments is quick, fair and easy to trust.

## A note from the editor
Wheelova started with a simple frustration: most spinner sites are slow, buried in ads, or ask you to sign up before you can save a list. Several also give no real explanation of how they pick a winner, which matters when the result decides who wins a prize or who gets called on in class.

So the site is built around three rules. First, every tool must work instantly, with no account and no ads. Second, every result must come from a secure random source, and we must be able to show that it is fair rather than just claim it. Third, every page must explain how the tool works and what its limits are, in plain language.

When something on the site is wrong, unclear or missing, I want to hear about it. Corrections get fixed and the page's date is updated, so you can see when it last changed.

— **Sajid Ali**, Editor, Wheelova

## How the randomness works
Every spin and every generated result uses your browser's built-in `crypto.getRandomValues()` function. According to [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues), browsers implement it as a cryptographically secure pseudo-random generator seeded with system entropy, the same kind of source used for security features. It is designed to be unpredictable, and each spin is independent of the last.

On a wheel, every entry gets an equal slice. When you press Spin, a random stopping angle is drawn first, and the animation then runs to that angle. The slice under the pointer wins. Because the result is chosen before the animation starts, the speed you choose, the colours and the device you use can't change the odds. Generators draw their results directly, using rejection sampling so that no number or item is slightly favoured.

We don't ask you to take that on trust. We ran Wheelova's spin code **1,000,000 times** on each of three test wheels and published the results and the raw data in our [fairness study](/is-the-wheel-random). Every entry came up close to its expected share, within the range normal randomness produces.

That makes Wheelova suitable for games, lessons, raffles and everyday choices. It is not a certified lottery or gaming system, and we say so wherever it matters.

## Your entries stay with you
The names and options you type are saved only in your own browser, on your device, so they are there when you come back. They are not uploaded to us. When you use **Share link** or **Embed**, the entries are packed into the link itself, so nothing is stored on our server. The [privacy policy](/privacy) explains this, and the analytics we use, in full.

## What the tools can do
- **Build any wheel:** type or paste your options one per line, or import a column of up to 2,000 entries from a spreadsheet file.
- **Keep draws fair:** turn on **Remove winner** so each entry is picked only once, and copy the results list when you are done.
- **Spin several wheels at once:** put up to six wheels on one page and spin them together.
- **Save and share:** keep named lists in your browser, send a wheel to someone with a share link, or embed it on your own site.
- **Use ready-made tools:** name pickers, team and pair generators, number tools, dice, a coin flip, geography and sports wheels, plus Spanish and French versions.

## What Wheelova doesn't do
Being clear about limits is part of being trustworthy, so here they are. Slices are always equal: there are no weighted odds, so to make an option more likely you have to enter it more than once. Slices show text, not uploaded images. Wheels are saved in your browser rather than in an online account, so a list saved on your laptop won't appear on your phone unless you share it with a link. And because the tools are built for everyday use, they are not a certified system for regulated lotteries or gambling.

If one of these limits gets in your way, tell us. Requests from people who use the site shape what gets built next.

## How we write our guides
Each tool page explains how the tool works, when to use it, and its limits. We check probabilities by calculation before publishing, cite sources for facts (for example standards bodies, official league sites and published research), and correct mistakes when we find them. We don't claim features that don't exist: if a tool can't do something, the page says so. Guides are written and reviewed by **Sajid Ali**, Editor.

## Where to start
- **[Spin the wheel](/)** with your own options.
- **[All tools](/wheels):** every wheel and generator, grouped by what it's for.
- **[Guides](/guides):** step-by-step help for classrooms, giveaways, games and more.
- **[FAQ](/faq):** answers about saving, sharing, fairness and devices.

## Contact
Questions, ideas or corrections: [support@wheelova.com](mailto:support@wheelova.com). We read every message.
"""

def about_apply(STATIC):
    s = next(x for x in STATIC if x["slug"] == "about")
    s["title"] = "About Wheelova – Free Random Wheel Spinner"
    s["desc"] = "Who runs Wheelova, how its random picks work and are tested, how your data is handled, and how to contact us."
    s["body"] = ABOUT_BODY

ABOUT_LD = [
 {"@type": "Organization", "@id": "https://wheelova.com/#org", "name": "Wheelova", "url": "https://wheelova.com/", "logo": "https://wheelova.com/icons/icon-512.png", "email": "support@wheelova.com",
  "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "support@wheelova.com"}, "founder": {"@id": "https://wheelova.com/about#sajid-ali"}},
 {"@type": "Person", "@id": "https://wheelova.com/about#sajid-ali", "name": "Sajid Ali", "jobTitle": "Editor", "worksFor": {"@id": "https://wheelova.com/#org"}, "url": "https://wheelova.com/about"},
]
