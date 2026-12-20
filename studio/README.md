# Loads video studio

Everything needed to make the @loadspickup Instagram videos, plus the rules for what goes out and how we judge it. The weekly content run and the Monday report both work from this folder.

## Setup (fresh machine)

```
pip install --break-system-packages playwright numpy scipy soundfile
python3 -m playwright install chromium     # only if /usr/bin/google-chrome is missing
# ffmpeg must be on PATH
```

## How a video is made

1. **Scene.** Copy the closest existing scene (`never.html` for lists, `towels.html` for loops, `sock.html` for story episodes, `hours.html` for stat hooks, `spa.html` for explainers). Every scene loads `lib.js` and defines `seek(t)`, which draws the exact moment `t` seconds in. No CSS animations: everything is computed in `seek` so renders are frame-exact.
2. **Check frames first.** `python3 still.py scene.html 1080 1920 /tmp/x 0 1.5 3 ...` and look at the busiest moments. Fix overlaps before rendering.
3. **Sound.** Copy the closest `*_audio.py`. Everything is synthesized in `synth.py` (no samples, no licensed music). Put a hit on every on-screen event. For loops, wrap the tail back to the start (see `towels_audio.py`).
4. **Render.** `python3 render.py scene.html SECONDS /tmp/a.wav out.mp4` (1080x1920, 30 fps). Then tile-check: `ffmpeg -i out.mp4 -vf "fps=1.5,scale=216:384,tile=9x2" -frames:v 1 tiles.png`.
5. **Host.** Copy the mp4 to `../media/<slug>.mp4`, commit, push, wait about 70 seconds for GitHub Pages. Buffer pulls the video from `https://loadspickup.com/media/<slug>.mp4`.
6. **Schedule.** Buffer `create_post`: org `6b0606bbcdc4b528fb79fc38`, channel `6b0607678541f09ecb915dff` (Instagram @loadspickup), `metadata.instagram = {type: "reel", shouldShareToFeed: true, isAiGenerated: false}`, `mode: customScheduled`, `dueAt` at that day's slot time (below), `video.metadata.thumbnailOffset` at the frame with the hook text fully visible.
7. **Log it.** Add a row to `content-log.csv`.

Posting slots (America/Los_Angeles): Mon 8:23pm, Tue 7:07pm, Wed 6:27pm, Thu 10:47am, Fri 7:59am, Sat 10:08pm, Sun 10:19pm. One post per day (Dimitri's rule). Buffer's free plan holds at most 10 scheduled posts.

## Brand rules (non-negotiable)

- **English only**, on screen and in captions.
- **No laundromat photos or footage.** Dimitri doesn't want the stores shown. Everything is animated.
- **No unprovable claims**: no "fastest", "cheapest", "never lose a sock", "guaranteed stain removal". Fine: pickup and next-day delivery, washed and folded at our own laundromats, folded by hand, first order's pickup and delivery are on us.
- **No AI-generated imagery or video.** Instagram is favoring real, original content in 2026 and labels AI media. Our look is hand-built animation.
- **Original audio only.** Business accounts can't use popular songs.
- **Look**: dark green `#183a2e`, cream `#f3ede2`, mint `#b9d6bb`, pink `#c4235f` / blush `#f2a5c0`, ink outlines `#14251f`. Type: Bricolage Grotesque 800 condensed for headlines, Instrument Serif italic in pink for the punchline word.
- **Safe zone**: keep text between y 250 and 1570 and x 84 to 960 (Instagram's caption and buttons cover the rest).
- **Length** 7 to 15 seconds. The hook must be readable in the very first frame. Make it loop when the format allows (last frame = first frame).

## Characters and running stories

- **Big Load** (`bigLoadSVG`, poses with `blPose`): a stuffed laundry bag in black shades with an iced matcha. Spoiled LA kid who has never done a chore. Catchphrase: "I don't do chores. I do Loads." Running pun: "He just has Loads" (he's rich, and he uses Loads). A pink striped sock always pokes out of his top.
- **Lefty** (`sockSVG`, face with `sockFace`): a pink striped sock who came out of the dryer without his other half, Righty.
- **The Lost Sock Diaries**: ep. 1 "Gone" (posts Sat 11/28) ends with Big Load walking past with a pink striped sock on his head ("Wait... is that Righty?"). Plan: ep. 2 Lefty searches LA (Venice Beach, a Hollywood-style hillside sign that does NOT say Hollywood, Downtown), ep. 3 the reunion: Righty was safe in Big Load's bag the whole time, delivered back folded as a pair. Keep each episode 12 to 15 s with a cliffhanger. Ep. 2 "The Search" (posts Sat 12/5) ends with Big Load strolling past Lefty while the sock in his bag waves ("Did that sock just wave?"). Ep. 3 "The Reunion" (posts Sat 12/12, `sock3.html`) closes the series: Righty pops out of Big Load's bag, the pair reunite and land on a folded stack. Righty is drawn with `sockSVG(id, true)`; in scenes where he is out, hide Big Load's `.sock`.

## Captions

A one-line hook, one or two lines of context, then a prompt that drives sends or comments ("Tag the friend who...", "Send this to...", "What would you do with...?"), then "Link in bio." Three or four hashtags from: #laundrydelivery #washandfold #losangeles #laundryday #oddlysatisfying plus one topical tag.

## How we judge the videos

Instagram ranks Reels mostly on watch time, sends per reach and likes per reach, so those decide what we make more of.

Per post (from Buffer `list_posts` with `includeMetrics`, refreshed daily, about 24 h lag):
- **Watch %** = average watch time ÷ video length. Above 70% is strong for 8 to 15 s videos.
- **Sends per 1,000 reach** (Buffer calls it shares). The single best signal of "people liked this enough to pass it on".
- **Saves, follows, comments** per 1,000 reach.

Business (from the backend, which emails "Loads weekly stats (data)" to mick.mathis@gmail.com every Monday 7-8am, counts only):
- **Visits by source**: `instagram` is link-in-bio taps and Instagram referrals.
- **Bookings and Loads Weekly sign-ups by source**: the real answer to "are the videos working".

Rules:
- Each week: about 4 videos in formats that are working + about 3 experiments (new format, new hook style, new character bit).
- **Folding loops are a weekly fixture** (decided 11/30): the towels loop went to 12k views overnight with no boost. Plan 2 to 3 "POV: someone else folds it." loops a week, one of them in the Sunday 10:19pm slot. Keep the hook, 8 s length, cream palette and seamless loop; change only the item folded (towels, hoodies, fitted sheet, socks, T-shirts, jeans, baby onesies so far; next ideas: a duvet cover, a sweater, pillowcases, gym leggings). They count toward the "working" four. Drop back if their watch % and reach fall below the account median for two weeks.
- A format that sits below the account's median on both watch % and sends for two weeks gets dropped. A format in the top quarter gets a follow-up or a series.
- The first three weeks are directional only: a new account's reach is small and noisy. Look for big gaps, not small ones.
- Change one thing at a time when testing (hook, length, palette, character), and note it in `content-log.csv`.

## Formats so far

| slug | format | notes |
|---|---|---|
| spa-day | explainer | how it works as a spa visit, cream, 15.5 s |
| loading | joke loop | "Sunday, fully loaded", green, 8 s, seamless loop |
| never | list + stamp | "Things Big Load has never done", green, 11 s |
| thanksgiving | seasonal list | survival guide, cream, 11 s |
| 62-hours | stat hook | ATUS stat, what 62 hours buys instead, green, 12 s |
| lost-sock-ep1 | story series | telenovela drama, cliffhanger, 14 s |
| towels | satisfying loop | towels fold onto an endless stack, cream, 8 s |
| holiday-forecast | seasonal list | holiday party "forecast" (wine, glitter, eggnog), weather card, cream, 11 s (`forecast.html`) |
| never-2 | list + stamp | part 2 of never, green, 11 s; item 5 "Found the other sock" winks at the Lost Sock story (`never2.html`) |
| mom-texts | text convo (new) | Big Load texts his mom, chat bubbles, green, 10.5 s (`mom.html`); built but not posted yet (swapped out for fitted-sheet) |
| saturday-calendar | calendar takeover (new) | laundry blocks knock out Saturday plans, Big Load gulps them, cream, 11 s (`calendar.html`); built but not posted yet (swapped out for socks) |
| lost-sock-ep2 | story series | "The Search": Venice, hillside sign that says RIGHTY?, Downtown, the sock waves, 12.5 s (`sock2.html`) |
| which-pile | comment quiz (new) | 2x2 "which laundry pile are you?", seamless loop, green, 10 s (`piles.html`); built but not posted yet (swapped out for hoodies) |
| hoodies | satisfying loop | follow-up to towels after it reached 2,623 unboosted: same hook, 8 s, cream, hoodies fold onto the stack (`hoodies.html`) |
| fitted-sheet | satisfying loop | towels variant: a fitted sheet with elastic corners folds in three onto the stack, 8 s (`sheets.html`) |
| socks | satisfying loop | towels variant: two socks slide in, pair up, fold at the ankle, stack, 8 s (`socks.html`) |
| 10-seconds | explainer | how it works with a live 10 s countdown, cream, 10 s (spa-day cut down; `tenseconds.html`) |
| la-winter | seasonal list | LA winter survival guide: 61° panic, hot matcha, scarf indoors, hoodie pile; cream, 11 s (`winter.html`) |
| tshirts | satisfying loop | T-shirt fold loop + test: "Send this to your roommate." pill near the end, gone before the wrap, 8 s (`tees.html`) |
| the-chair | satisfying transformation (new) | "Everyone has the chair": pile flies off and folds onto a stack, then tosses back on; seamless, cream, 9 s (`chair.html`) |
| guest-room | text convo (new) | Mom lands Friday, guest room not ready; first post of the chat format, green, 10.5 s (`guests.html`) |
| lost-sock-ep3 | story series | finale "The Reunion", 14 s (`sock3.html`) |
| jeans | satisfying loop | plain fold loop (Sunday slot), leg over leg then the knee, 8 s (`jeans.html`) |
| onesies | satisfying loop | fold loop + test: Big Load sipping in the corner, 8 s (`onesie.html`) |
| pillowcases | satisfying loop | fold loop + test: first-order offer line "LA: your first pickup and delivery are on us." 5.55-7.85 s, gone before the wrap, 8 s (`pillow.html`) |
| the-suitcase | satisfying transformation | follow-up to the-chair, one change (the object): the suitcase still not unpacked, same timing and pills, seamless, cream, 9 s (`suitcase.html`) |
| ugly-sweater | satisfying loop | plain fold loop for Ugly Sweater Day (Fri 12/18): knit holiday sweaters, jingle in the audio, 8 s (`sweater.html`) |
| duvet-cover | satisfying loop | plain fold loop (Sunday slot): striped duvet cover with a button placket folds in three, 8 s (`duvet.html`) |
| never-holiday | list + stamp | never cut to 8 s and 3 items (the test: length), "holiday edition", green (`neverhol.html`) |
| santa-texts | text convo | second chat post: Big Load texts Santa, same timing as guest-room, end card "Send this to the naughty list.", green, 10.5 s (`santa.html`) |
| holiday-pajamas | satisfying loop | plain fold loop for Christmas Eve: plaid button-up pajama tops, music-box line in the groove, 8 s (`pajamas.html`) |
| find-the-sock | seek-and-find puzzle (new) | "Find the other sock." in a Christmas-morning pile, 5 s countdown, spotlight reveal, the pair reunites, "Got it before 0? Comment your time.", seamless, cream, 10 s (`findsock.html`) |
| tablecloth | satisfying loop | fold loop + Big Load cameo (second read after onesies): gingham holiday tablecloths, 8 s (`tablecloth.html`) |
| gym-leggings | satisfying loop | plain fold loop (Sunday slot), New Year's week, 8 s (`leggings.html`) |
| fold-or-ball | debate split (new) | "Be honest: fitted sheets." Fold it vs Ball it side by side, "Which one are you? Comment below." on screen the whole time, two rounds, seamless, cream, 9 s (`foldorball.html`) |
| the-drawer | satisfying packing (new) | "POV: it all fits." 12 file-folded items drop into a drawer, it closes, the next opens empty; pill "Folded by hand. Drawer-ready.", seamless, cream, 8 s (`drawer.html`) |
| last-loads | satisfying loop, hook test | towels loop with one change, the hook: "Last loads of 2026." with the counter counting 8 to 0, then "2027: someone else folds it." and confetti, 9.5 s (`lastloads.html`; the towel is tossed in from the left like the later loops so the hook is clear on frame one) |
