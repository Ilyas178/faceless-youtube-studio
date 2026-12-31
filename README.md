# Faceless YouTube Studio

A Claude skill that runs a faceless YouTube channel from niche to finished video. Install it once, then ask in plain words. There are no prompts to paste and no blanks to fill.

## Install

### Claude app (web or desktop)

1. Download [faceless-youtube-studio.zip](https://github.com/Ilyas178/faceless-youtube-studio/releases/latest/download/faceless-youtube-studio.zip). Do not unzip it.
2. In Claude, open **Plugins** in the sidebar, or go to [claude.ai/plugins](https://claude.ai/plugins).
3. Click **Add**, then **Upload plugin**, and choose the ZIP.

If your sidebar shows **Customize** instead: **Customize > Skills > + > Create skill > Upload a skill**.

Code execution must be turned on in Claude's settings.

### Claude Code

Run these in your terminal:

```
claude plugin marketplace add Ilyas178/faceless-youtube-studio
claude plugin install faceless-youtube-studio@ilyas178
```

Or give Claude Code this repository's link and ask it to install the plugin.

## Use

Start a new chat and say what you want, in any language:

- "I want to start a faceless YouTube channel. Find me a niche."
- "Make my next video."
- "Write 20 titles for this idea and show me the best 3."
- "Review my channel and tell me what to fix."

## What it does

| Stage | You get |
|---|---|
| 1. Niche finder | 10 scored niches with real small channels, and 1 pick |
| 2. Competitor breakdown | What is winning, and the gap to fill |
| 3. Channel setup | Name, promise, description, colours, banner |
| 4. Video ideas | Up to 30 ranked ideas and the first 5 to make |
| 5. Titles | 20 written, the best 3 shown |
| 6. Thumbnail | 3 concepts with image prompts |
| 7. Research | Facts with sources |
| 8. Script | Full voiceover |
| 9. Retention edit | Boring parts found and fixed |
| 10. Shot list | Scene by scene plan |
| 11. Production | Video and upload pack |
| 12. Channel review | What to stop, keep and improve |

It saves its progress in a channel plan, so you can continue later. It asks before spending money or publishing.

## What you need

Planning, titles, scripts and shot lists work with Claude alone. Web search makes the research real. To make images, voiceovers and video, connect a tool that generates them; without one, the skill gives you ready-to-paste prompts and an edit plan. To review stats, connect YouTube analytics or share a screenshot.

It cannot promise views or income. RPM figures and scores are estimates.

## Credits

The workflow is inspired by the faceless channel prompts shared by [Razvan Paraschiv (@razvanpb)](https://www.instagram.com/razvanpb/), reworked and extended with competitor analysis, research, production and checks. He is not affiliated with this project.

## License

[MIT](LICENSE)
