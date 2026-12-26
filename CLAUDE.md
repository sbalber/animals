# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

"Tiyul-li" (טיול-לי): a non-commercial, Hebrew (RTL) educational website for children aged 5-8, about animals and, from version 1.0, places around the world. Ten animals: the camel, the whale, the penguin, the bear (from 1.0), the hippo and the kangaroo (1.1), the opossum, the tarantula, the jaguar and the rabbit (1.3). Four places: the pyramids of Egypt (1.0), the story of the continents splitting (1.1), the Colosseum and the Temple in Jerusalem (1.3). Repo: https://github.com/sbalber/animals. Hosted on GitHub Pages at https://sbalber.github.io/animals/, served from the root of `main`, so every push to `main` publishes to the live site.

## Commands

Static site: no dependencies, build step, or linter.

```
python3 -m http.server 8000     # serve at http://localhost:8000 (or open index.html directly)
node --check js/app.js          # syntax check
node --check data/animals.js
node tests/test-logic.cjs       # data, puzzle geometry, storage
python3 tests/browser_test.py layout   # real Firefox, five widths; add --shots DIR for screenshots, --width 320 (390, 768, 1024, 1366) for one of them
python3 tests/browser_test.py flow     # real Firefox: navigation, narration logic, full puzzle, album
python3 tests/browser_test.py whale    # real Firefox: whale page, join-the-dots game
python3 tests/browser_test.py penguin  # real Firefox: penguin page, diving game with a mouse
python3 tests/browser_test.py dive     # real Firefox: diving game played to the end at four widths
python3 tests/browser_test.py bear     # real Firefox: bear page, sums with a mouse and the keyboard
python3 tests/browser_test.py sums     # real Firefox: all five sums at four widths, pressed and dragged
python3 tests/browser_test.py build    # real Firefox: the pyramid game at four widths; takes --width too
python3 tests/browser_test.py brush    # real Firefox: hippo page, tooth cleaning at four widths
python3 tests/browser_test.py hop      # real Firefox: kangaroo page, jumping on shapes; takes --width too
python3 tests/browser_test.py drift    # real Firefox: joining the continents; takes --width too
python3 tests/browser_test.py trip     # real Firefox: the big trip board game, every question; takes --width too
python3 tests/browser_test.py opossum  # and tarantula, jaguar, rabbit, colosseum, temple: tests/parts/NAME.py; each takes --width
```

The eighteen browser parts are independent; run them in parallel, but not more than about eight at once: under heavy load the film checks fail. They need `firefox` and the Python package `websocket-client`. Headless Firefox ignores synthetic Enter/Space on buttons, so keyboard activation must be checked by hand.

## Source of truth: docs/

The docs are in Hebrew and drive the work:

- `docs/animals-spec.md`: requirements. Changing a requirement means updating both the spec and the tracker.
- `docs/animals-design.md`: screens, navigation flow, palette, sizing.
- `docs/animals-tracker.md`: backlog with fixed IDs (AN-001...), dependencies, and a completion condition per task. After finishing work, update the task's status, the snapshot counts, the next task, and the change log. Do not mark a task done (הושלם) until its completion condition is met and the check result is recorded. New tasks get new IDs.
- `docs/camel-video-script.md`: narration script for the first video, approved by the user with its timeline checked (AN-014).
- `docs/whale-video-script.md`: the same for the whale film.
- `docs/penguin-video-script.md`: the same for the penguin film.
- `docs/bear-video-script.md`, `docs/pyramids-video-script.md`: the scripts of the version 1.0 films, approved.
- `docs/hippo-video-script.md`, `docs/kangaroo-video-script.md`, `docs/continents-video-script.md`: the scripts of the version 1.1 films.
- `docs/opossum-video-script.md` and `tarantula`, `jaguar`, `rabbit`, `colosseum`, `temple`: the scripts of 1.3, each with its facts, sources, game and cards.
- `docs/big-trip-game.md` (board: `big-trip-map.png`): the rules of the board game on the home screen, from 1.2.
- `docs/sources.md`: sources for every fact, the media register, and privacy notes. Update it whenever a fact or media file is added.

## Architecture

- `index.html` is only a shell. It loads `data/animals.js`, `data/items/*.js` (one file per page since 1.3, each pushes itself onto `ANIMALS` or `PLACES`) and `data/trip.js`, then `js/storage.js`, `voice.js`, `puzzle.js`, `dots.js`, `dive.js`, `sums.js`, `build.js`, `brush.js`, `hop.js`, `drift.js`, `trip.js` and `app.js`, as deferred classic scripts that share globals (`ANIMALS`, `HABITATS`, `Store`, `Voice`, `Puzzle`, `Dots`, `Dive`, `Sums`, `Build`, `Brush`, `Hop`, `Drift`, `Trip`). Order matters; no ES modules, so the site also works from `file://`.
- `data/animals.js` holds all content. An animal's `habitat` refers to a habitat `id`; habitats with no animals are shown as non-clickable "coming later" tiles. Each animal has exactly one game; `GAMES` in `js/app.js` lists them with their start function and album text. The games of 1.3 (`lamp`, `maze`, `pairs`, `listen`, `mosaic`, `band`: a script in `js/`, a stylesheet in `css/`, rules in `tests/parts/NAME.cjs`) share `startGame()`: `mount(root, cfg, ui)`, where `ui` writes, speaks, counts and gives the sticker. Use it for new games. Adding an animal should need only data and assets (the home hero shows `animals[0]`).
- `js/app.js` is a hash router. `render()` parses `#page/id`, builds an HTML string, and replaces `#app`'s contents. `WORLDS` describes the two ways in: animals by habitat and `PLACES` by continent; both use the same item page (`#animal/id`), and back goes to the item's habitat or continent. `#gallery` is an old route that now shows the habitats. Clicks are delegated through `data-tab`, `data-act` and `data-say`; after a re-render, focus is restored by hand. Any `render()` restarts the puzzle, so puzzle controls such as the hint must not call it.
- `js/voice.js` (one shared `Audio` element, for iPhones) plays a recorded file when the content has one (`audio`), otherwise the device's Hebrew speech voice. Speaker buttons register their text in `narration` through `speaker()`.
- `js/puzzle.js` draws each piece as an inline SVG clipped from the full picture. Board geometry is LTR although the page is RTL. Pieces lock only in the right place. The tray uses `touch-action` so swiping along it scrolls while dragging toward the board moves a piece.
- `js/dots.js` is the join-the-dots game: points run clockwise in the picture's own units, `inside` lists numbers whose label goes on the inner side, and the picture file must pass through the points (the logic test checks this). Its messages sit under the board, because a message growing above it moved the album link under the child's finger.
- `js/dive.js` is the diving game: a finger, mouse or fish button sets a goal and the penguin swims towards it; catches are tested along the whole path between frames. The start button plays the instructions and also unlocks sound for the counting that follows without a press. Keep the note's height fixed: when it changed, the browser moved the board under the finger.
- `js/sums.js` is the bear's arithmetic: a card is pressed or dragged onto the question mark. Sums run left to right, so its board is LTR. The logic test checks each sum against its spoken question and answer.
- `js/build.js` is the pyramid game: a stone rests only where the two places under it are full. Its units (1000 x 1300) are shared with the pictures drawn by `pyramids.py`.
- `js/brush.js` is the hippo's tooth cleaning: movement over a tooth is measured along the whole path, a press counts as a third. The places of the teeth fit the picture drawn by `hippo.py`.
- `js/hop.js` is the kangaroo's game: a shape is asked aloud and the child picks its stone.
- `js/drift.js` joins the continents into Pangaea. `continents.py art` writes its `MAP` line, so do not edit that by hand.
- `js/trip.js` is the big trip (`#trip`, not tied to an item; its album sticker is `TRIP.sticker`). `data/trip.js` holds its stops, lines and questions; each question has three answers and the wrong ones must sound reasonable (user decision) yet be plainly false; a question with `fact` is explained by that card, so changing a card's text or sound changes the game too. `bigtrip.py` draws the board and writes the `WAY` line; `trip_audio.py` makes the sounds and writes `TRIP_CUES`; edit neither by hand. Set `Trip.rnd` to control the die in tests.
- `js/storage.js` keeps stickers and mute in Local Storage and falls back to memory when it is blocked.
- `tools/film/` builds the film in `assets/video/`: `timeline.py` (cuts and cues), `audio.py` (narration clean-up, synthetic camel call, music), `film.py` (each frame is a pure function of time). Run from `video-work/`, which is local only and holds the raw recordings in `recordings/` and Natural Earth's `map/land50.json`: `python3.11 ../tools/film/audio.py`, then `python3.11 ../tools/film/film.py render` (or `sheet 2,10,30` for a preview), then `../tools/film/package.sh camel`. `render` writes about 5 GB of uncompressed pictures and `package.sh` compresses them slowly in two passes and deletes them (three minutes a film; half the size of the fast setting, and better); check the two results against the drawing with PSNR before replacing a film. The whale film: `whale_audio.py` (also writes `whale_timing.json` and the page's sounds), `whale.py render`, `package.sh whale 2.6`; `whale.py art` draws the whale page's SVG files, so do not edit those by hand. `whale.py` reuses `film.py`. The penguin film works the same way with `penguin_audio.py`, `penguin.py render`, `package.sh penguin 2.6` and `penguin.py art`; `penguin.py` reuses `whale.py`, and all soundtracks go through `whale_audio.soundtrack()`. The bear film: `bear_audio.py`, `bear.py render`, `package.sh bear`, `bear.py art` (which also draws the cards of the sums). The pyramids film: the same with `pyramids`; it has no call. The films of 1.1 and 1.3 work the same way with `hippo`, `kangaroo`, `continents`, `opossum`, `tarantula`, `jaguar`, `rabbit`, `colosseum` and `temple`; maps of the past are schematic and must say "מפה להמחשה".
- `tools/voice/` speaks Hebrew in the user's own voice, at the user's request: BlueTTS from hand-written phonemes, then kNN-VC conversion, scored by a speech recogniser. `smooth.py` then steadies the pitch, which had sounded robotic. A `|` inside a line makes it speak in two parts, for lines that come out unclear; single words come out badly. `get_models.sh DIR` downloads the models (keep them off the small home disk) and `VOICE_MODELS` points to them. `video-work/voice/pool.npy` is the user's voice: never commit it, and never describe the generated speech as a recording. Give new film files a new name so browsers do not use a cached copy (`package.sh` holds the current one, `NAME-film-3`). A push with several new films is cut off by GitHub unless it runs with `git -c http.postBuffer=1048576000 push`.
- The first published film (VP9/Opus WebM) failed in the user's Chrome on Android and on a laptop, though it played in Firefox 128 and Chromium 87 here; the cause was never found. Passing local tests does not prove that video works in current Chrome. VS Code's bundled Chromium cannot help: it plays neither WebM nor VP9.
- The camel call, the hippo call, the rabbit's thump and the Temple's instruments are synthetic and must never be described as real recordings.
- The working copy may be shallow (only the latest commits; since 26.12.2026, to save disk space). The full history is on GitHub: `git fetch --unshallow`. Every new version of a film adds its full size to that history for good (1 GB so far; GitHub recommends less than 1 GB and strongly less than 5 GB), so re-encode or replace films only when needed.
- `index.html` loads CSS and JS with a `?v=NN` suffix to get past browser caching. Raise it, and the version in the footer, with each release.

## Project-specific constraints

- Child-facing Hebrew text carries vowel marks (niqqud). Facts and niqqud must be verified before publishing; the wording and niqqud of the current cards still await human review (AN-010).
- Children who cannot read must be able to use the site: large touch targets (at least 48px), icons, and audio instructions. Audio plays only after a user interaction.
- Never show missing content as available; say clearly that it is in preparation.
- The puzzle has one level, 30 pieces (user decision). Games have no timer, losing, or scores (the big trip can be lost, at the user's request: the volcano erupts at five; the bear's arithmetic game gives a star per exercise, at the user's request; a star is never taken away). Do not lock learning content behind rewards.
- Use relative paths only, since GitHub Pages serves the site from the `/animals/` subfolder.
- No ads, analytics, sign-up, collection of children's data, or uncontrolled external links. Progress is saved only in Local Storage, and the site must still work when that is blocked.
- Record the source, license, and attribution of every image, video, sound, and music file.
