# Adapter: ChatGPT and other chat apps

A chat app cannot read this repository. Use a generated bundle. Build it with:
```bash
python3 scripts/build_bundle.py
```
It writes two files to `dist/`. The full bundle contains all nine core files, including the naming method.

| File | Use | Limit |
|---|---|---|
| `dist/chatgpt-custom-instructions.txt` | Paste in Settings, Personalization, Custom instructions | Free and Go: 1,500 characters. Plus, Pro, Business, Enterprise, Education: 5,000 characters. Source: OpenAI help centre, checked 2026-12-16. The file has fewer than 1,500 characters. |
| `dist/cairward-full.md` | Upload to a Project or Custom GPT as a knowledge file, or paste as the first message of a chat | No limit checked. Check the limit of your plan before you paste. |

## Test status
- The ChatGPT app was not tested: it needs a sign-in by the user.
- Approximation, 2026-12-17: the 1,495-character text of `dist/chatgpt-custom-instructions.txt` was given as the instructions to an OpenAI model through Codex (codex-cli 0.177.3, an isolated config with no skills, no browsing), with four cases. All four answered with a VERDICT line and the ten points. The coffee cart, the hotel and the clinic got MORE RESEARCH REQUIRED and the tobacco case got DISCARD. No threshold or rule of thumb was invented. This tests the text with the model. It does not test the ChatGPT app or its memory settings.
- With only the short text, the hotel case gives MORE RESEARCH REQUIRED. The full bundle gives DO NOT INVEST YET for it.

## Rules of this adapter
- The bundle is generated from `core/`. Do not edit it by hand. A test checks that it matches `core/`.
- ChatGPT may browse or not, depending on your plan and settings. Cairward must state which one applies.
