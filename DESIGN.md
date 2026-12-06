# Design notes — One Egg, One Legendary Breakfast

## Mock-judge panel (in-session, judged against the published criteria)

Five candidate dishes, scored in criterion order
(1 real plated breakfast, 2 appetite, 3 resourcefulness, 4 idea, 5 craft):

1. **Golden Dome** — a dome of egg-fried rice (the one egg coats every grain,
   golden and glossy), crowned with a fried egg whose yolk runs in a river
   down the dome, with crispy egg-white lace chips at the base. The egg does
   three jobs: it sauces the rice, it crowns the plate, it crisps into lace.
2. **Sunrise Nest** — a crispy potato-hash nest; the egg white binds the nest,
   the yolk pools runny in the centre, toast soldiers on the side.
3. **Shakshuka Toast** — one egg poached in a tomato-bean stew, spooned over
   thick toast, yolk broken as sauce.
4. **Tortilla Wedge** — a Spanish tortilla slice, one egg binding potato and
   onion, golden wedge with a soft centre.
5. **Yolk Noodle Nest** — pantry noodles tossed in a yolk sauce, a jammy
   halved egg on top.

Panel verdict: **Candidate 1, Golden Dome, wins.**
- Criterion 2: the runny yolk river, gloss and steam are the strongest
  appetite signal of the five; the dome reads hot and freshly plated.
- Criterion 3: the egg is stretched furthest — it coats the whole mound of
  rice, crowns it, and crisps into lace, so the plate is generous, not thin.
- Criterion 4: a golden dome with a yolk river is distinct and memorable;
  shakshuka, tortilla and noodle nests are common plates with an egg added.
- Criterion 5: a round dome fills the square frame with a tight crop and a
  clear centre — the yolk — which survives at ~300 px.
- Runner-up: Candidate 2, Sunrise Nest. It loses on criterion 3 (the egg's
  work is less visible across the plate) and criterion 4 (hash-brown nest is
  a familiar brunch trope).

## The dish (what the picture must show)

- One finished, generous plate: a golden dome of egg-fried rice on a cream
  plate, plate filling the frame, tight top-down crop.
- One egg, three jobs, all visible: (a) the egg coats the rice — every grain
  golden; (b) a fried egg crowns the dome, yolk glossy and runny, a river of
  yolk running down the dome; (c) crispy egg-white lace chips at the base.
- Pantry staples only: rice, spring onion, chilli, sesame. No garnish for
  its own sake; every fleck sits on the food.
- Warm morning light from the top left, visible steam, no text on the image.

## Rendering

Procedural vector-style rendering in pure Python (stdlib only, no network,
no fetched photos, no AI image at runtime). Deterministic seed, so two runs
write byte-identical PNGs. Output: 1024x1024 PNG, under 1 MiB.
