# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A non-commercial, Hebrew (RTL) educational website about animals for children aged 5-8. The current scope is a prototype with one animal, the camel. Repo: https://github.com/sbalber/animals. Hosted on GitHub Pages at https://sbalber.github.io/animals/, served from the root of `main`, so every push to `main` publishes to the live site.

## Commands

Static site: no dependencies, build step, or linter.

```
python3 -m http.server 8000     # serve at http://localhost:8000 (or open index.html directly)
node --check js/app.js          # syntax check
node --check data/animals.js
node docs/test-navigation.cjs   # simulated routing test (no browser; does not cover layout)
```

## Source of truth: docs/

The docs are in Hebrew and drive the work:

- `docs/animals-spec.md`: requirements. Changing a requirement means updating both the spec and the tracker.
- `docs/animals-design.md`: screens, navigation flow, palette, sizing.
- `docs/animals-tracker.md`: backlog with fixed IDs (AN-001...), dependencies, and a completion condition per task. After finishing work, update the task's status, the snapshot counts, the next task, and the change log. Do not mark a task done (הושלם) until its completion condition is met and the check result is recorded. New tasks get new IDs.
- `docs/camel-video-script.md`: narration script for the first video, approved by the user but not yet scientifically verified (AN-014).

## Architecture

- `index.html` is only a shell (header, nav, empty `<main id="app">`). It loads `data/animals.js` and then `js/app.js` as deferred classic scripts, not ES modules, so the site also works from `file://`.
- `data/animals.js` sets the globals `window.ANIMALS` and `window.HABITATS`. An animal's `habitat` field refers to a habitat `id`; habitats with no animals are shown as non-clickable "coming later" tiles.
- `js/app.js` is a hash router. `render()` parses `#page/id/origin`, builds an HTML string, and replaces `#app`'s contents. Routes: `home`, `gallery`, `habitats`, `habitat/<id>`, `album`, `animal/<id>/<origin>`. `origin` (`gallery` or `habitat`) decides where the back button goes, because both discovery paths lead to the same animal page.
- UI state is two module variables, `tab` and `difficulty`, which reset on every `hashchange`. Clicks are delegated from `#app` through `data-tab` and `data-level`; after a re-render, focus is restored by hand to keep keyboard use working.
- Adding an animal is meant to need only data, but some camel content is still hard-coded in `app.js`: the puzzle heading, the album sticker, the home hero (`animals[0]`), the habitat banner icon, and the medium/hard label (`n===12`).
- The puzzle engine, fact cards, audio, video player, and sticker saving are placeholders.
- `index.html` loads CSS and JS with a `?v=NN` suffix to get past browser caching. Raise it, and the version in the footer, with each release.

## Project-specific constraints

- Child-facing Hebrew text carries vowel marks (niqqud). Facts and niqqud must be verified before publishing; `facts` is deliberately empty until then (AN-010).
- Children who cannot read must be able to use the site: large touch targets (at least 48px), icons, and audio instructions. Audio plays only after a user interaction.
- Never show missing content as available; say clearly that it is in preparation.
- Games have two difficulty levels (12 and 30 pieces), with no timer, losing, or scores. Do not lock learning content behind rewards.
- Use relative paths only, since GitHub Pages serves the site from the `/animals/` subfolder.
- No ads, analytics, sign-up, collection of children's data, or uncontrolled external links. Progress is saved only in Local Storage, and the site must still work when that is blocked.
- Record the source, license, and attribution of every image, video, sound, and music file. `assets/camel-placeholder.svg` is a temporary original drawing.
