import json, glob, os, sys
BASE = "D:/AI 작업 공간/Claude-Projects/youtube-video/prompts"
SRC = BASE + "/AI빌더"; DST = BASE + "/AI빌더-v2"
SUFFIX = "vertical 9:16, photorealistic, no text, no faces"
P = {}
P[1] = [
 "Slow push-in on a backlit mechanical keyboard in a dark room, one hand mid-keystroke (hands only), blue and violet rim light, 85mm lens, shallow depth of field",
 "Top-down shot of an open notebook with a single circled star drawn in pen and a hand resting beside it (hands only), warm desk lamp pool of light, slow pan right, 35mm lens",
 "Macro of a pen tip ticking the last box on a paper checklist, hand only, cool morning window light, slow lateral tracking, 100mm macro lens",
 "A wall of colorful sticky notes, a hand peeling one off to separate it from the rest (hands only), soft overcast daylight, gentle rack focus, 50mm lens",
 "Close-up of a red wax-style stop sign token and a fingertip pushing a fragile glass vase away from the table edge, low angle, neutral studio light, slow dolly in, 40mm lens",
 "Overhead shot of a hand sketching a blueprint-style floor plan on graph paper with a ruler, golden late-afternoon light, slow crane-down, 28mm lens",
]
P[2] = [
 "Close-up of an old dusty graphics card on a workbench, fan blades catching a thin beam of dusk light, slow orbit, 60mm lens, nostalgic amber tone",
 "Macro of a hand holding a small green memory chip next to a ruler on an anti-static mat, hands only, cool white lab light, static shot with slight rack focus, 100mm macro lens",
 "Tiny paper boat on a calm puddle indoors beside a PC case, soft diffuse light, low angle slow glide, 35mm lens, whimsical mood",
 "A PC tower with a slowly spinning case fan and a single steady green LED in a dim garage, handheld slow push-in, teal and orange tones, 24mm lens",
 "Aerial-style view of a rack of server computers in a bright data center aisle with cool white-blue light, slow forward dolly, wide 18mm lens",
 "A hand placing a small mechanical balance scale on a desk with a computer part on one side and coins on the other (hands only), side light, slow tilt up, 50mm lens",
]
P[3] = [
 "Slow-motion coins trickling through a crack in a ceramic piggy bank onto a wooden table, warm kitchen light, macro 90mm lens",
 "A long paper receipt roll unspooling down a staircase in cool stairwell light, high-angle looking down, slow follow, 24mm lens",
 "A hand tearing a fresh blank page from a notepad and laying it on a clean desk (hands only), bright morning daylight, top-down, slow push-in, 50mm lens",
 "A small feather and a heavy iron dumbbell side by side on a gym bench, soft dramatic side light, slow slider move, 70mm lens",
 "Hand flipping the pages of a small paper calendar with pencil tally marks (hands only), sunny cafe table with a coffee cup out of focus, slow handheld, 50mm lens",
 "Two paper receipts laid on a glass desk, a hand sliding a pocket calculator between them (hands only), neon-pink and cyan bar light reflections, slow dolly, 35mm lens",
]
P[4] = [
 "Overhead view of a desk with crumpled paper question-mark-shaped notes slowly drifting down and scattering over a notebook, soft grey daylight, slow descent, 35mm lens",
 "A hand holding a magnifying glass over a printed paper footnote, hands only, warm library lamp, shallow depth of field, slow push-in, 85mm lens",
 "A hand opening a heavy old library book at a bookshelf aisle, hands only, dusty sunbeams, slow tracking along the shelves, 40mm lens",
 "Two identical glass chess pieces facing each other on a board with different colored lights, one amber one cyan, slow orbit, 100mm macro lens",
 "A single open door in a foggy hallway with soft backlight, an empty chair in front of it, slow dolly forward, quiet mood, 24mm lens",
 "Close-up of a hand with a yellow highlighter marking a row of blurred numbers on a printed sheet, hands only, bright office light, slow lateral move, 70mm lens",
]
P[5] = [
 "A cluttered branching tree of glowing fiber-optic cables in a dark room, soft purple light, slow crane up, 24mm lens, mysterious but friendly",
 "A hand sliding a blank notebook onto a shelf of identical notebooks with dated colored spines, hands only, warm study light, slow pan, 50mm lens",
 "A fingertip pressing a single key on a laptop beside a freshly made empty folder icon-shaped paper cutout on the desk, bright minimal white room, top-down, 35mm lens",
 "A hand pressing a rubber stamp onto a sheet of paper leaving a blurred inked seal, hands only, side light, macro slow-motion, 90mm lens",
 "A wooden rewind-style hand crank music box with its comb turning backward, soft golden light, macro slow rotation, 100mm lens",
 "A hand pointing at a printed cheat-sheet of blurred shapes on a cafe table next to a latte, hands only, rainy window background, slow handheld push-in, 35mm lens",
]
P[6] = [
 "A toy car speeding off the edge of a wooden table in slow motion, low angle, harsh midday light, 85mm lens, tension",
 "A hand writing a bullet list on a whiteboard-sized sheet taped to a wall, hands only, even daylight, slow lateral dolly, 35mm lens",
 "A hand crossing out one line with a red pen and adding a new line on a printed outline, hands only, top-down, warm lamp light, 50mm lens",
 "A green traffic light glowing in a foggy city street at dawn, slow rack focus from foreground to the light, 135mm telephoto",
 "An hourglass on a desk with sand falling beside a stack of finished papers, golden hour window light, slow slider, 60mm macro lens",
]
P[7] = [
 "A long glass of water gradually turning murky as ink drops spread, slow-motion macro, soft backlight, 100mm lens",
 "A small suitcase stuffed past closing with clothes spilling out on a hotel bed, soft evening lamp light, slow push-in, 35mm lens",
 "A hand folding a long scroll of paper into a small neat square, hands only, bright studio white, top-down, slow time-lapse feel, 50mm lens",
 "Hand writing short bullet notes on a yellow index card with a pencil, hands only, cozy lamp light, macro shallow focus, 85mm lens",
 "A foggy window being wiped clear by a hand revealing a sunny garden, hands only, slow dolly, 40mm lens, crisp and fresh mood",
]
P[8] = [
 "A pitch-black computer monitor reflecting a dim desk lamp, a small cursor-like glow, slow push-in, moody noir tones, 50mm lens",
 "A hand holding a phrasebook-like paper dictionary beside a laptop, hands only, soft window light, slow tilt, 50mm lens, calm",
 "A hand holding a magnifier over a small paper label on a power strip switch, hands only, cool white light, macro, 100mm lens",
 "A red hazard-striped caution tape across a doorway with soft warm light behind, slow dolly in, 35mm lens",
 "A child-safe empty sandbox with a small shovel in warm afternoon light, slow orbit, low angle, 28mm lens, playful practice mood",
]
P[9] = [
 "A tall teetering stack of paper receipts on a kitchen counter, warm morning sunlight, slow vertical tilt up, 50mm lens",
 "A hand placing black tape over a block of numbers on a paper statement, hands only, top-down, neutral desk light, 50mm macro lens",
 "Colorful paper sorting trays labeled by color only, a hand dropping receipts into each (hands only), bright office light, slow dolly, 35mm lens",
 "A neat grid of colored index cards arranged on a table like a table of cells, soft overhead light, slow top-down glide, 40mm lens",
 "Hand pressing keys on a handheld calculator beside a neat pile of coins (hands only), warm kitchen lamp, close-up slow rack focus, 85mm lens",
]
P[10] = [
 "A red warning light blinking on a dark control panel, tight close-up, slow push-in, red glow on metal, 85mm lens",
 "A hand pressing a photocopier lid down, a bright scan light sweeping underneath, hands only, office setting, slow handheld, 35mm lens",
 "A hand placing a small sticky tag on the edge of a printed page to mark a spot, hands only, side lit, macro, 90mm lens",
 "Row of identical light switches on a wall, a finger flicking only one up, hands only, clean white wall, slow dolly, 50mm lens",
 "A detective-style desk with a magnifying glass over a torn piece of paper, warm lamp light, slow orbit, 60mm macro lens",
]
P[11] = [
 "A hand drawing a rough rectangle with a pencil on a napkin like a sketched layout, hands only, cafe table, soft window light, 50mm lens",
 "A single blank white sheet pinned to a cork board under a spotlight, slow push-in, quiet studio, 70mm lens",
 "A hand drawing a thin cross-shaped layout of boxes on graph paper, hands only, top-down, cool morning light, slow slider, 35mm lens",
 "A laptop opened on a balcony showing a soft glowing blank browser window at dusk, city lights blurred, slow push-in, 35mm lens, teal and orange",
 "Hand using a tiny paintbrush to touch up one corner of a small wooden model house, hands only, macro, warm light, 100mm lens",
]
P[12] = [
 "A row of toy vehicles from a bicycle to a truck lined up on a shelf, soft daylight, slow lateral dolly, 50mm lens",
 "A small bicycle leaning against a doorframe in a sunny hallway, slow push-in, shallow depth of field, 85mm lens",
 "A massive steel cargo crane lifting a container at a harbor at blue hour, slow low angle tilt up, 24mm lens",
 "Two receipts side by side, one short and one long, laid on a table, hand pointing at the difference (hands only), top-down, cool light, 50mm lens",
 "A hand sticking a laminated chart of colored dots on a fridge door, hands only, warm kitchen light, slow push-in, 40mm lens",
]
P[13] = [
 "A dusty box of forgotten gadgets pulled from a shelf in an attic, shafts of light through a skylight, slow dolly, 35mm lens",
 "A hand placing a small manual booklet on a clean desk next to a gadget, hands only, soft diffuse light, top-down, 50mm lens",
 "Two puzzle pieces labeled by color only held apart then joined by fingers, hands only, bright studio, macro, 90mm lens",
 "A hand following a recipe card while mixing a bowl on a kitchen counter, hands only, steam and warm light, slow handheld, 35mm lens",
 "An old-fashioned mailbox opening under autumn trees as an envelope is slid in, hands only, golden hour, slow rack focus, 85mm lens",
]
P[14] = [
 "A sunrise time-lapse over a quiet apartment window with a laptop silhouette on the sill, warm pink and gold light, 24mm lens",
 "A hand pressing a toaster lever down in a morning kitchen, hands only, soft steam, slow close-up, 70mm lens",
 "A wall clock with a calm ticking second hand, close-up, side light, slow push-in, 100mm macro lens",
 "A hand following a printed step-by-step guide with a finger running down each line, hands only, desk lamp light, slow handheld, 50mm lens",
 "A notebook ledger with dated pencil ticks and a mug of tea, top-down, calm evening light, slow slider, 40mm lens",
]
P[15] = [
 "A tangle of blurred yesterday photos pinned across a string with clothespins in a dim room, soft warm fairy light, slow dolly, 35mm lens",
 "A hand closing a laptop lid at the end of the day, hands only, golden evening window light, close-up, 50mm lens",
 "Three small stacks of colored stones on a table sorted by color only, hand pointing to each (hands only), bright minimal light, top-down, 50mm lens",
 "A hand tucking a folded paper note into a numbered daily pocket of a wall calendar organizer, hands only, soft daylight, slow slider, 40mm lens",
 "A sunrise-lit desk with a steaming coffee cup and a note placed in front of an open laptop, morning haze, slow push-in, 35mm lens",
]
P[16] = [
 "A towering stack of thick bound documents on a desk in a quiet office, cool overhead fluorescent light, slow tilt up, 35mm lens",
 "A hand placing a small figurine of a person-shaped wooden mannequin beside a stack of papers, hands only, warm light, macro, 90mm lens",
 "A hand dividing a loaf of bread into three equal slices on a wooden board, hands only, kitchen light, close-up, 70mm lens",
 "Two printed pages laid side by side, a hand running a ruler across matching lines, hands only, top-down, cool light, 50mm lens",
 "A closed grey filing cabinet with a heavy brass padlock in a dim office, slow push-in, 50mm lens",
]
P[17] = [
 "A parrot-shaped paper origami repeating in a row of identical copies on a shelf, soft light, slow lateral dolly, 70mm lens",
 "A hand sliding a single slim file folder into a drawer of a wooden desk, hands only, warm light, close-up, 50mm lens",
 "Three keys on a ring dangling over a desk, each a different color, swinging gently, macro, 100mm lens",
 "A hand switching on a lamp at a dim desk as the room lights up, hands only, slow rack focus, 35mm lens",
 "A short pencil next to a long unsharpened pencil on a table, hand holding the short one up, hands only, bright minimal light, 85mm lens",
]
P[18] = [
 "A row of candles burning down to nubs on a table, dark room, warm flicker, slow push-in, 85mm lens",
 "A hand tucking a folded paper map into a small backpack pocket, hands only, outdoor trail light, close-up, 50mm lens",
 "A baton being passed from one hand to another in a relay on a track, hands only, golden light, slow motion, 70mm lens",
 "A hand turning a sand timer on a desk and watching it refill, hands only, quiet blue light, macro, 100mm lens",
 "A car dashboard fuel needle pointing at full as a hand holds the wheel, hands only, soft night road light, slow push-in, 35mm lens",
]
P[19] = [
 "A shredder spitting paper strips into a bin in a dim office, side light, slow-motion close-up, 85mm lens",
 "A photocopier lighting up and printing an identical stack of papers, hands only, bright office light, slow handheld, 35mm lens",
 "A hand holding a printed list on a clipboard and ticking a line with a pen, hands only, daylight, close-up, 50mm lens",
 "A hand placing a cardboard box into a blue recycling bin, hands only, outdoors morning light, slow tilt, 40mm lens",
 "Two identical lockboxes in different rooms, one on a shelf and one in a closet, slow dolly between them, warm light, 28mm lens",
]
P[20] = [
 "A calendar page for one month with a pencil circle on the first date, top-down, soft daylight, slow push-in, 50mm lens",
 "A hand writing a list of annoying chores on a notepad, hands only, rainy window light, overhead, 35mm lens",
 "A tiny seedling sprouting in a small pot on a windowsill, time-lapse feel, soft morning light, macro 100mm lens",
 "A hand adding a line to a worn diary with a pencil and a bandage nearby, hands only, warm lamp light, slow slider, 50mm lens",
 "A pocket watch next to a stack of coins on a velvet cloth, side light, slow orbit, macro 90mm lens",
 "A stack of crumpled paper balls beside one smoothed flat sheet, hand flattening it, hands only, top-down, bright light, 40mm lens",
]
os.makedirs(DST, exist_ok=True)
files = sorted(glob.glob(SRC + "/[0-9][0-9]-*.json"))
rows = []
for i, f in enumerate(files, 1):
    d = json.load(open(f, encoding="utf-8"))
    assert len(d["scenes"]) == len(P[i]), (i, len(d["scenes"]), len(P[i]))
    for s, p in zip(d["scenes"], P[i]):
        s["prompt"] = p.rstrip(". ") + ", " + SUFFIX
    json.dump(d, open(DST + "/" + os.path.basename(f), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    rows.append((i, d))
with open(DST + "/00-목록.md", "w", encoding="utf-8") as o:
    o.write("# AI빌더 쇼츠 20편 목록 (v2: 장면 영상 지시문 새로 작성)\n\n| 번호 | 제목 | 한 줄 요약 | 대상 | 길이(초) |\n|---|---|---|---|---|\n")
    for i, d in rows:
        summ = d["description"].split(". ")[0].rstrip(".") + "."
        o.write(f"| {i:02d} | {d['title']} | {summ} | {d['target']} | {sum(s['seconds'] for s in d['scenes'])} |\n")
