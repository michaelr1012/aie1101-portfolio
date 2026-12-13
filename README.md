# Michael's portfolio

A personal portfolio built with Streamlit for the AIE1101 final project, with
an English / Chinese switch and a competition project section.

## Live demo

https://michael-portfolio-ldfrj98fpmjvg7citrneut.streamlit.app/

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the page in your browser (usually at http://localhost:8501).

## What is on the page

- **Sidebar** — a rounded-square portrait. The **View full portrait** button
  opens the complete artwork in a modal dialog with a close X in the top-right
  corner (Esc and clicking outside also close it), my introduction, my tech
  stack, and the English / 中文 switch.
- **About Me** tab — who I am, what I am learning, and a few quick facts.
- **My Projects** tab — three course projects with a category filter, a
  click-to-open "highlight" expander, and a full-story panel that remembers
  which project you opened via `st.session_state`.
- **Competition Project** tab — the team project **今日对账 · Today's
  Reckoning**, a live demo link and access code, a 1-minute recorded
  walkthrough, my contribution, and the bilingual README / AI collaboration
  log.
- **Contact** — my email (126091058@link.cuhk.edu.cn) and GitHub profile
  (github.com/michaelr1012).

The language choice and the opened project both live in `st.session_state`,
so they survive reruns and filter changes. Switching language does not reset
either one.

## Competition project

**今日对账 · Today's Reckoning** — a 30-second nightly check-in that turns one
sentence about your day into verifiable entries, then returns an empathetic
testimony and one prescription for tomorrow. It was built by a two-person team
for the 2026 AI Vibe Coding Competition (campus life).

Roles in the two-person team:

- **I led:** backend and data models; the AI pipeline, prompt integration and
  API contracts; the 123-test offline suite; version iteration.
- **We shared:** product discussion and the user journey; front-end
  integration; product usage testing (we both used the product, found
  problems and iterated).
- **My teammate led:** product direction; persona and review prompts;
  Claude-assisted front-end work, page wiring, trial feedback, real-model
  testing, narrow-screen checks and final acceptance.

Links:

- Live demo: https://todays-reckoning-time-management.streamlit.app/
- Access code: `raccoon2026`
- 1-minute recorded walkthrough: https://1drv.ms/v/c/BB72C67555E9514D/IQDzPPeTAmA2QK26WXJ5jGGbAU0NikAj0eexTrnapP7G8xc
- Bilingual README: https://github.com/michaelr1012/todays-reckoning/blob/main/README.md
- AI collaboration log: https://github.com/michaelr1012/todays-reckoning/blob/main/docs/ai_collaboration_log.md

## Design

- A large gradient hero title, written with `st.markdown` and a small
  `<style>` block (no extra packages).
- Browser-style tabs: a gray rounded track with the selected tab in white, so
  the three views are obviously clickable. Choosing a project's "Read the
  full story" scrolls the page down to its detail panel.
- A rounded-square avatar (176 × 176, `object-fit: cover`) with a white rim
  and a soft shadow. The full artwork opens in a medium `st.dialog`, which
  provides the close X, Esc / click-outside dismissal, and a Close button.
- Project cards with rounded screenshots, an emoji title, and a category pill.
- A competition card with team / stack / demo badges, the raccoon cover, the
  contribution list, and a primary live-demo button.
- The email and GitHub icons in the contact section are inline SVG, so they
  need no icon package.

## Peer testing

A classmate was asked to find the Lunar Lander RL project and explain what it
does. He initially did not notice that the three tabs were clickable, and
when he opened a project from the top of the page he could not see the detail
panel that appeared below the cards. I made the tabs look like browser tabs
and added a smooth scroll to the detail panel after a card button is clicked.

## Project data

All content lives in the `PROJECTS` list near the top of `app.py`. Each entry
is a dictionary with these required keys:

| Key | Meaning |
| --- | --- |
| `title` | Project name (also used as a stable widget key) |
| `category` | `AI`, `Web` or `RL` |
| `description` | One short paragraph for the card |
| `image_path` | Path to the cover image |

Extra keys (`icon`, `tools`, `learned`, `next_step`, `highlight`) make the
cards and the detail panel richer. Every text field also has a Chinese twin
with a `_zh` suffix (`title_zh`, `description_zh`, `tools_zh`, ...); the small
`localized()` helper picks the right one for the active language.

Every interface label lives in the `TEXT` dictionary, once under `"en"` and
once under `"zh"`.

## Images and contact details

- The three covers in `images/` are generated placeholders. Replace them with
  real screenshots (keep the same file names, or update `image_path`).
- `images/avatar.jpg` is the portrait; `images/todays_reckoning.png` is the
  competition cover. Both can be replaced directly.
- The contact details are the constants `CONTACT_EMAIL`, `GITHUB_URL` and
  `GITHUB_LABEL` in `app.py`.

The project cards call `st.image(..., width="stretch")`. Streamlit removed the
old `use_column_width=True` parameter in 1.61 (it now only logs a warning and
has no effect); `width="stretch"` is the current way to fill the card width.

## Files

```
app.py                  the whole app, commented section by section
requirements.txt        the package the app needs
.streamlit/config.toml  the colour theme
images/                 three course covers, the portrait, the competition cover
```
