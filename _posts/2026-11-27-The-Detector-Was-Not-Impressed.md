---
layout: post
title: "The Detector Was Not Impressed"
date: 2026-11-27 08:30:00 +0100
tags: [fine-tuning]
theme: ml
summary: "One rewrite by the voice model still scores as fully AI, and ten rounds start bending the facts. Guards, a judge and rollbacks got the same text rated human in five runs out of five."
cover: /images/covers/2026-11-27-the-detector-was-not-impressed.jpg
cover_alt: "Illustration: A stern oversized inspector with a giant magnifying glass examining a page held up by a nervous small figure, a rubber stamp in the inspector's other hand."
---

<style>
  .chart { margin: 2.2em 0 1.6em; padding: 22px 24px 18px; background: var(--paper, #fff) var(--grain-img, none); border: 1px solid var(--line); border-radius: 14px; }
  .chart figcaption { margin: 0 0 14px; }
  .chart figcaption strong { display: block; color: var(--ink); font: 600 18px/1.3 var(--ui); letter-spacing: -.01em; }
  .chart figcaption span { display: block; margin-top: 4px; color: var(--grey); font: 14px/1.45 var(--ui); }
  .chart .legend { display: flex; flex-wrap: wrap; gap: 6px 16px; margin: 0 0 10px; padding: 0; list-style: none; font: 13px var(--ui); color: var(--soft); }
  .chart .legend li { display: inline-flex; align-items: center; gap: 7px; margin: 0; }
  .chart .legend i { width: 11px; height: 11px; border-radius: 4px; display: inline-block; }
  .chart svg { display: block; width: 100%; height: auto; overflow: visible; font-family: var(--ui); }
  .chart .t { fill: var(--ink); font-size: 14px; }
  .chart .g { fill: var(--ink); font-size: 13px; font-weight: 600; letter-spacing: .02em; }
  .chart .s { fill: var(--grey); font-size: 12.5px; }
  .chart .v { fill: var(--ink); font-size: 13.5px; font-weight: 600; font-variant-numeric: tabular-nums; }
  .chart .grid { stroke: var(--line); stroke-width: 1; }
  .chart .dash { stroke: var(--line); stroke-width: 1; stroke-dasharray: 2 4; }
  .chart .track { fill: var(--line); opacity: .55; }
  .chart [data-tip] { cursor: default; outline: none; transition: filter .15s; }
  .chart [data-tip]:hover, .chart [data-tip]:focus-visible { filter: brightness(1.1) saturate(1.1); }
  .chart .hit { fill: transparent; }
  .chart-tip { position: fixed; z-index: 20; pointer-events: none; padding: 7px 11px; border-radius: 10px; background: var(--ink); color: var(--bg, #fff); font: 13px/1.35 var(--ui); max-width: 260px; opacity: 0; transform: translateY(4px); transition: opacity .12s, transform .12s; box-shadow: 0 8px 24px -8px rgba(var(--shadow, 28, 31, 58),.5); }
  .chart-tip b { display: block; font-size: 15px; font-variant-numeric: tabular-nums; }
  .flow ol { list-style: none; margin: 0; padding: 0; counter-reset: step; }
  .flow li { position: relative; margin: 0; padding: 0 0 18px 52px; counter-increment: step; }
  .flow li::before { content: counter(step); position: absolute; left: 0; top: 0; width: 34px; height: 34px; border-radius: 50%; background: var(--ink); color: var(--bg, #fff); font: 600 15px/34px var(--ui); text-align: center; }
  .flow li::after { content: ''; position: absolute; left: 16px; top: 40px; bottom: 4px; width: 2px; border-radius: 2px; background: var(--line); }
  .flow li:last-child { padding-bottom: 0; } .flow li:last-child::after { display: none; }
  .flow h4 { margin: 0; padding-top: 5px; font: 600 16px/1.3 var(--ui); color: var(--ink); display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
  .flow .who { font: 600 11.5px/1 var(--ui); letter-spacing: .03em; padding: 5px 9px; border-radius: 999px; color: #fff; }
  .flow .loop { font: 600 11.5px/1 var(--ui); padding: 5px 9px; border-radius: 999px; border: 1px solid var(--line); color: var(--soft); background: var(--paper, #fff); }
  .flow p { margin: 5px 0 0; font: 14.5px/1.5 var(--ui); color: var(--soft); }
  .flow ul { margin: 8px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 6px; }
  .flow ul li { padding: 5px 10px; border-radius: 8px; background: var(--paper, #fff); border: 1px solid var(--line); font: 13px var(--ui); color: var(--ink); counter-increment: none; }
  .flow ul li::before, .flow ul li::after { display: none; }
  .chart circle[stroke="#fff"] { stroke: var(--paper, #fff); }
  .chart text[fill="#1c1f3a"] { fill: #1f1e1b; }
  /* At night the series colours take brighter steps, on fills, strokes and gradient stops alike. */
  :root[data-theme="dark"] .chart :is([fill="#2a78d6"], [style*="#2a78d6"]) { fill: #3987e5; background-color: #3987e5 !important; } :root[data-theme="dark"] .chart [stroke="#2a78d6"] { stroke: #3987e5; } :root[data-theme="dark"] .chart [stop-color="#2a78d6"] { stop-color: #3987e5; }
  :root[data-theme="dark"] .chart :is([fill="#eb6834"], [style*="#eb6834"]) { fill: #d95926; background-color: #d95926 !important; } :root[data-theme="dark"] .chart [stroke="#eb6834"] { stroke: #d95926; } :root[data-theme="dark"] .chart [stop-color="#eb6834"] { stop-color: #d95926; }
  :root[data-theme="dark"] .chart :is([fill="#1baf7a"], [style*="#1baf7a"]) { fill: #199e70; background-color: #199e70 !important; } :root[data-theme="dark"] .chart [stroke="#1baf7a"] { stroke: #199e70; } :root[data-theme="dark"] .chart [stop-color="#1baf7a"] { stop-color: #199e70; }
  :root[data-theme="dark"] .chart :is([fill="#b9b8b3"], [style*="#b9b8b3"]) { fill: #8d8b84; background-color: #8d8b84 !important; } :root[data-theme="dark"] .chart [stroke="#b9b8b3"] { stroke: #8d8b84; } :root[data-theme="dark"] .chart [stop-color="#b9b8b3"] { stop-color: #8d8b84; }
  @media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .chart :is([fill="#2a78d6"], [style*="#2a78d6"]) { fill: #3987e5; background-color: #3987e5 !important; } :root:not([data-theme="light"]) .chart [stroke="#2a78d6"] { stroke: #3987e5; } :root:not([data-theme="light"]) .chart [stop-color="#2a78d6"] { stop-color: #3987e5; }
  :root:not([data-theme="light"]) .chart :is([fill="#eb6834"], [style*="#eb6834"]) { fill: #d95926; background-color: #d95926 !important; } :root:not([data-theme="light"]) .chart [stroke="#eb6834"] { stroke: #d95926; } :root:not([data-theme="light"]) .chart [stop-color="#eb6834"] { stop-color: #d95926; }
  :root:not([data-theme="light"]) .chart :is([fill="#1baf7a"], [style*="#1baf7a"]) { fill: #199e70; background-color: #199e70 !important; } :root:not([data-theme="light"]) .chart [stroke="#1baf7a"] { stroke: #199e70; } :root:not([data-theme="light"]) .chart [stop-color="#1baf7a"] { stop-color: #199e70; }
  :root:not([data-theme="light"]) .chart :is([fill="#b9b8b3"], [style*="#b9b8b3"]) { fill: #8d8b84; background-color: #8d8b84 !important; } :root:not([data-theme="light"]) .chart [stroke="#b9b8b3"] { stroke: #8d8b84; } :root:not([data-theme="light"]) .chart [stop-color="#b9b8b3"] { stop-color: #8d8b84; }
  }
</style>

<div class="view-switch voice-switch" role="group" aria-label="Which version to read">
  <button type="button" data-voice="plain" aria-pressed="false"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 2.5h10A1.5 1.5 0 0 1 14.5 4v5.5A1.5 1.5 0 0 1 13 11H8l-3 2.5V11H3a1.5 1.5 0 0 1-1.5-1.5V4A1.5 1.5 0 0 1 3 2.5z"/></svg>Plain AI</button>
  <button type="button" data-voice="prompt" aria-pressed="false"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4.5" width="8.5" height="10" rx="1.5"/><path d="M5.5 4.5V3A1.5 1.5 0 0 1 7 1.5h5.5A1.5 1.5 0 0 1 14 3v7a1.5 1.5 0 0 1-1.5 1.5h-2M4.5 8h3.5M4.5 10.5h3.5"/></svg>Posts in the prompt</button>
  <button type="button" data-voice="tuned" aria-pressed="true"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10.5 2.5l3 3-8 8-3.5.5.5-3.5zM9 4l3 3"/></svg>In my voice</button>
</div>
<style>
  .voice-switch { display: inline-flex; flex-wrap: wrap; gap: 4px; padding: 4px; margin: 0 0 1.6em; border-radius: 14px; background: var(--wash); }
  .voice-switch button { display: inline-flex; align-items: center; gap: 8px; }
  .voice-switch svg { flex: none; }
  .prose[data-voice="plain"] :is(.v-tuned, .v-prompt), .prose[data-voice="tuned"] :is(.v-plain, .v-prompt), .prose[data-voice="prompt"] :is(.v-plain, .v-tuned) { display: none; }
  .voice-note { color: var(--grey); font-size: 15px; margin-top: -1em; }
  .pipe-example { margin: 1.4em 0; display: grid; gap: 10px; }
  .pipe-example div { padding: 14px 16px; border-radius: 14px; border: 1px solid var(--line); background: var(--paper, #fff); font-size: 15.5px; line-height: 1.55; }
  .pipe-example b { display: block; margin-bottom: 4px; font: 600 12px var(--ui); letter-spacing: .04em; text-transform: uppercase; color: var(--grey); }
  .pipe-example .bad { border-color: color-mix(in srgb, #eb6834 45%, var(--line)); background: color-mix(in srgb, #eb6834 7%, var(--paper, #fff)); } .pipe-example .good { border-color: color-mix(in srgb, #2a78d6 45%, var(--line)); background: color-mix(in srgb, #2a78d6 7%, var(--paper, #fff)); }
  .pipe-example mark { color: inherit; background: color-mix(in srgb, #eb6834 30%, var(--paper, #fff)); padding: 0 3px; border-radius: 4px; }
</style>
<p class="voice-note"><span class="v-plain">You are reading the version a chat model wrote, with no tuning.</span><span class="v-tuned">You are reading the version written by the model trained on my own writing: ten guarded rounds, then a check of every paragraph against the plain version. In a last read, 27 small slips in 24 of the 109 paragraphs were fixed by hand, mostly dropped words and typos. For 37 paragraphs an earlier round was chosen by hand, because the last round read badly. In 11 paragraphs a word or two changed when two posts became three. The opening sentence of the second and third posts was shortened by hand. A fact check then corrected 12 paragraphs in all three versions, and in this version a further 31 sentences in 26 paragraphs where the meaning had drifted from the plain text.</span><span class="v-prompt">You are reading the version a chat model wrote with 22 of my old posts in its system prompt, and no training at all. It is the second technique, described in the first post. It was not checked against the plain version, so its asides and small additions are the model's own. Twelve paragraphs rewritten this way scored 100% AI.</span></p>

<p class="v-plain">This is the third of three posts. The <a href="/I-Did-Not-Write-This-Post/">first post</a> put the author's old posts in the prompt of a chat model, and the second trained a small model to write in the author's voice. Both sounded like the author. This post asks two harder questions about the trained model. Does an AI detector take the result for human writing? And are the facts still right afterwards?</p>
<p class="v-tuned">This is the third of three posts. In the <a href="/I-Did-Not-Write-This-Post/">first post</a> the old posts of the author were placed into the prompt of a chat model and in the second the author trained a small model to write in their voice. Both sounded like the author. In this post two harder questions are asked about the trained model. Does an AI detector take the result for human writing? Are the facts still right after?</p>
<p class="v-prompt">This is the third of three posts. In the <a href="/I-Did-Not-Write-This-Post/">first post</a> I put the author's old posts in the prompt of a chat model, and in the second I trained a small model to write in the author's voice. Both sounded like the author. Now we ask two harder questions about the trained model. Does an AI detector take the result for human writing? And are the facts still right afterwards?</p>

<p class="v-plain">The short answers: not after one rewrite, only sometimes after ten, and the facts survive only with a great deal of help. As before, the switch at the top of the page changes the whole text between the three versions.</p>
<p class="v-tuned">The short answer: not after one rewrite, only sometimes after ten, and the facts survive only with a lot of help. Like the previous exercise the switch at the top of the page will flip between the three versions.</p>
<p class="v-prompt">The short answers: not after one rewrite, only sometimes after ten, and the facts survive only with a great deal of help. As before, the switch at the top of the page changes the whole text between the three versions.</p>


*This is part 3 of three.*

1. [I Didn't Write This Post](/I-Did-Not-Write-This-Post/): the idea, and the easy way
2. [80,000 Words of Me](/80000-Words-Of-Me/): training a model on my own writing
3. **The Detector Was Not Impressed**: the detector and the pipeline (this post)

*The code for all three posts is on GitHub: [cloudmark/in-my-voice](https://github.com/cloudmark/in-my-voice).*



## What a detector says

<p class="v-plain">The test text is twelve paragraphs, about 800 words. They come from an earlier draft of the <a href="/80000-Words-Of-Me/">second post</a>, so the figures they mention are older than the ones there. The model that rewrites them is the finished one. The detector is GPTZero. The plain version, written by a chat model, scored 100% AI. The version rewritten once by the trained model also scored 100% AI.</p>
<p class="v-tuned">The test text is twelve paragraphs, about 800 words. They are taken from a previous draft of the <a href="/80000-Words-Of-Me/">second post</a> so the figures they mention are older than the ones there. The model which rewrites them is the finished one. I will use GPTZero as a detector. The plain text written by a chat model scored 100% AI. The text rewritten once by the trained model also scored 100% AI.</p>
<p class="v-prompt">Our test text is twelve paragraphs, about 800 words. They come from an earlier draft of the <a href="/80000-Words-Of-Me/">second post</a>, so the figures they mention are older than the ones there. The model that rewrites them is the finished one. The detector is GPTZero. The plain version, written by a chat model, scored 100% AI. The version rewritten once by the trained model also scored 100% AI. Ouch!</p>

<p class="v-plain">The twelve paragraphs are not part of the held-back set from the <a href="/80000-Words-Of-Me/">second post</a>. That set, and the 50 paragraphs taken from it, were used to measure the voice. This post measures something else, so it has a test text of its own. Every score below is for these same twelve paragraphs.</p>
<p class="v-tuned">Ok now let's see these twelve paragraphs. These twelve paragraphs are not from the held back set from the <a href="/80000-Words-Of-Me/">second post</a>. We have used the set and the 50 paragraphs from it to measure the voice. Now we want to measure something else thus we have our own test text. Each score below is for these twelve paragraphs.</p>
<p class="v-prompt">The twelve paragraphs are not part of the held-back set from the <a href="/80000-Words-Of-Me/">second post</a>. That set, and the 50 paragraphs taken from it, were used to measure the voice. In this post we measure something else, so it gets a test text of its own. Every score below is for these same twelve paragraphs.</p>


| In this post | Count |
|---|---|
| Model doing the rewriting | The tuned adapter from the second post, trained on 1,259 pairs |
| Test paragraphs | 12, the text being rewritten |
| Runs: separate ten-round rewrites of those paragraphs, each from the plain version | 5 |
| Rewritten paragraphs checked for facts by a chat model | 60, which is 5 runs of 12 |
| Detector that scores each text as human or AI | GPTZero |
| Held-back paragraphs from the second post | none are used here |


<p class="v-plain">Two different things read the rewritten text in this post, and it helps to keep them apart.</p>
<p class="v-tuned">So, two things read the rewritten text in this post and it helps to keep them apart.</p>
<p class="v-prompt">Two different things read the rewritten text in this post, and it helps to keep them apart. Let us look at each in turn.</p>

<p class="v-plain"><strong>The detector</strong> This is GPTZero. It reads a whole text and estimates how much of it was written by a person and how much by AI. It does not know whether the text is correct.</p>
<p class="v-tuned"><strong>The detector</strong> This is GPTZero. GPTZero reads a whole text and estimates how much of it was written by a person and how much by AI. It does not know whether the text is correct.</p>
<p class="v-prompt"><strong>The detector</strong> The first one is GPTZero. It reads a whole text and estimates how much of it was written by a person and how much by AI. Note that it has no idea whether the text is correct.</p>

<p class="v-plain"><strong>The judge</strong> This is a chat model. It reads each rewritten paragraph next to its plain version and says whether the facts are still the same. It does not know whether the text sounds human.</p>
<p class="v-tuned"><strong>The judge</strong> This is a chat model. Given a rewritten paragraph and the plain version side by side it will state whether the facts are still the same. It will not state whether the text sounds human.</p>
<p class="v-prompt"><strong>The judge</strong> The second one is a chat model. It reads each rewritten paragraph next to its plain version and tells us whether the facts are still the same. Note that it has no idea whether the text sounds human.</p>

<p class="v-plain">A fair question is whether GPTZero simply calls everything AI. It does not. Seven samples of the author's real writing, from 2011 to 2021, were scanned as well. Six of them scored 100% human and one scored 99% human. So the detector can tell the author's real writing from the model's imitation of it, even though the imitation uses the same words and the same habits.</p>
<p class="v-tuned">So a fair question is does the GPTZero just say everything is AI. No. I also scanned seven samples of my own real writing (2011 - 2021). Six of them scored 100% human and one scored 99% human. So the detector can tell the authors real writing from the model’s imitation of the writing, even though it uses the same words and the same habits.</p>
<p class="v-prompt">A fair question to ask is whether GPTZero simply calls everything AI. It does not. I scanned seven samples of the author's real writing, from 2011 to 2021, as well. Six of them scored 100% human and one scored 99% human. So the detector can tell the author's real writing from the model's imitation of it, even though the imitation uses the same words and the same habits.</p>


<figure class="chart " role="group" aria-label="Stacked bars of GPTZero scores for each text">
<figcaption><strong>The detector knows my real writing from the imitation</strong><span>GPTZero verdict for each text, as shares of human, mixed and AI.</span></figcaption>
<ul class="legend"><li><i style="background:#2a78d6"></i>Human</li><li><i style="background:#b9b8b3"></i>Mixed</li><li><i style="background:#eb6834"></i>AI</li></ul>
<svg viewBox="0 0 640 328" role="img" aria-label="Stacked bars of GPTZero scores for each text">
<clipPath id="c20"><rect x="200" y="10.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="25.0" text-anchor="end">Plain AI version</text><g clip-path="url(#c20)">
<rect x="200.0" y="10.0" width="432.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Plain AI version"/>
<text x="209.0" y="24.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c21"><rect x="200" y="46.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="61.0" text-anchor="end">Rewritten once</text><g clip-path="url(#c21)">
<rect x="200.0" y="46.0" width="432.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Rewritten once"/>
<text x="209.0" y="60.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c22"><rect x="200" y="82.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="97.0" text-anchor="end">My writing, 2011</text><g clip-path="url(#c22)">
<rect x="200.0" y="82.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2011"/>
<text x="209.0" y="96.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c23"><rect x="200" y="118.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="133.0" text-anchor="end">My writing, 2016 (a)</text><g clip-path="url(#c23)">
<rect x="200.0" y="118.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2016 (a)"/>
<text x="209.0" y="132.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c24"><rect x="200" y="154.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="169.0" text-anchor="end">My writing, 2016 (b)</text><g clip-path="url(#c24)">
<rect x="200.0" y="154.0" width="425.7" height="20" fill="#2a78d6" tabindex="0" data-tip="99% human|My writing, 2016 (b)"/>
<text x="209.0" y="168.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">99%</text>
<rect x="627.7" y="154.0" width="4.3" height="20" fill="#eb6834" tabindex="0" data-tip="1% AI|My writing, 2016 (b)"/>
</g>
<clipPath id="c25"><rect x="200" y="190.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="205.0" text-anchor="end">My writing, 2016 (c)</text><g clip-path="url(#c25)">
<rect x="200.0" y="190.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2016 (c)"/>
<text x="209.0" y="204.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c26"><rect x="200" y="226.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="241.0" text-anchor="end">My writing, 2017</text><g clip-path="url(#c26)">
<rect x="200.0" y="226.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2017"/>
<text x="209.0" y="240.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c27"><rect x="200" y="262.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="277.0" text-anchor="end">My writing, 2019</text><g clip-path="url(#c27)">
<rect x="200.0" y="262.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2019"/>
<text x="209.0" y="276.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c28"><rect x="200" y="298.0" width="432" height="20" rx="7"/></clipPath>
<text class="t" x="186" y="313.0" text-anchor="end">My writing, 2021</text><g clip-path="url(#c28)">
<rect x="200.0" y="298.0" width="432.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2021"/>
<text x="209.0" y="312.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
</svg>
</figure>



| Text scanned with GPTZero | Words | AI | Mixed | Human |
|---|---|---|---|---|
| Earlier draft, plain AI version | 1,080 | 100% | 0% | 0% |
| Twelve paragraphs of it, rewritten once | 797 | 100% | 0% | 0% |
| My writing, 2011 | 270 | 0% | 0% | 100% |
| My writing, 2016 (a) | 260 | 0% | 0% | 100% |
| My writing, 2016 (b) | 260 | 1% | 0% | 99% |
| My writing, 2016 (c) | 300 | 0% | 0% | 100% |
| My writing, 2017 | 260 | 0% | 0% | 100% |
| My writing, 2019 | 260 | 0% | 0% | 100% |
| My writing, 2021 | 260 | 0% | 0% | 100% |

*The plain version was scanned as a whole draft of 1,080 words. The twelve test paragraphs are about 800 of those words.*



## Then I ran it again, and again

<p class="v-plain">The method in the paper is iterative: the rewriter is run on its own output several times. So the trained model was run over the twelve paragraphs for ten rounds in a row. Every round moves the wording a little further from what the chat model wrote. After one round the rewrite still shares 77% of its words with the plain version. After five rounds it shares 65%, and after ten rounds 63%.</p>
<p class="v-tuned">One thing which we can note here is that the method in the paper is iterative - the rewriter is applied to it's own output several times. So we have applied the trained model to the twelve paragraphs for ten rounds. Each round will move the wording further from what the chat model wrote. After one round the rewrite still shares 77% of it's words with the plain version. After five rounds it shares 65% and after ten rounds it shares 63%.</p>
<p class="v-prompt">The method in the paper is iterative: we run the rewriter on its own output several times. So I ran the trained model over the twelve paragraphs for ten rounds in a row. Every round moves the wording a little further away from what the chat model wrote. After one round the rewrite still shares 77% of its words with the plain version. After five rounds it shares 65% and after ten rounds 63%.</p>

<p class="v-plain">The model does not write the same thing twice. Every candidate is drawn at random, so rewriting the same twelve paragraphs for ten rounds a second time gives a different text. One text would prove little. So the ten rounds were repeated five times, each time starting again from the plain version with a different random seed. That gives five separate rewrites of the same twelve paragraphs, and each one is called a run here.</p>
<p class="v-tuned">Our model will not write the same thing twice. We draw a candidate randomly and if we ran the same twelve paragraphs for ten rounds we would get another text. One text would prove little. We have decided to repeat the ten rounds five times each time starting off with the original twelve paragraphs again but each time with a different random seed. This will give us five different rewrites of the same twelve paragraphs. We will refer to each of the five rewrites as a run.</p>
<p class="v-prompt">The model does not write the same thing twice. Every candidate is drawn at random, so rewriting the same twelve paragraphs for ten rounds a second time gives you a different text. One text would prove very little. So I repeated the ten rounds five times, each time starting again from the plain version with a different random seed. That gives us five separate rewrites of the same twelve paragraphs and we will call each one a run.</p>

<div class="v-plain"><p>Every run was scanned twice, after five rounds and after ten. After five rounds the five runs scored 69%, 81%, 43%, 0% and 70% human. After ten rounds the same five scored 89%, 74%, 0%, 81% and 96%. Repetition is what moves the detector, but it does not move it reliably.</p><ul><li>One run fell from 81% to 74% between round five and round ten.</li><li>One was rated fully AI at round five and 81% human at round ten.</li><li>And one went the other way, from 43% human to fully AI.</li></ul></div>
<div class="v-tuned"><p>So let us now go back to our runs and scan the runs twice - after five and after ten. After five the five runs scored 69%, 81%, 43%, 0%, 70% human. After ten the five scored 89%, 74%, 0%, 81% and 96%. Repetition is what moves the detector but not reliably.</p><ul><li>One run fell from 81% to 74%.</li><li>One rated fully AI at round five but rated as 81% human at round ten.</li><li>And one went the other way from 43% human to fully AI.</li></ul></div>
<p class="v-prompt">Every run was scanned twice, after five rounds and after ten. After five rounds the five runs scored 69%, 81%, 43%, 0% and 70% human. After ten rounds the same five scored 89%, 74%, 0%, 81% and 96%. Repetition is what moves the detector, but it does not move it reliably. One run fell from 81% to 74% between round five and round ten. One was rated fully AI at round five and 81% human at round ten. And one went the other way, from 43% human to fully AI. Go figure!</p>


<figure class="chart " role="group" aria-label="Dot chart of GPTZero human scores at each stage of rewriting">
<figcaption><strong>More rounds move the detector, but not reliably</strong><span>GPTZero human score for the same twelve paragraphs at each stage. Each dot is one scanned run.</span></figcaption>

<svg viewBox="0 0 640 268" role="img" aria-label="Dot chart of GPTZero human scores at each stage of rewriting">
<line class="grid" x1="150.0" y1="0" x2="150.0" y2="240"/><text class="s" x="150.0" y="258" text-anchor="middle">0%</text>
<line class="dash" x1="249.5" y1="0" x2="249.5" y2="240"/><text class="s" x="249.5" y="258" text-anchor="middle">25%</text>
<line class="dash" x1="349.0" y1="0" x2="349.0" y2="240"/><text class="s" x="349.0" y="258" text-anchor="middle">50%</text>
<line class="dash" x1="448.5" y1="0" x2="448.5" y2="240"/><text class="s" x="448.5" y="258" text-anchor="middle">75%</text>
<line class="grid" x1="548.0" y1="0" x2="548.0" y2="240"/><text class="s" x="548.0" y="258" text-anchor="middle">100%</text>
<rect x="349.0" y="0" width="199.0" height="240" fill="#2a78d6" opacity=".045"/>
<text class="s" x="448.5" y="11" text-anchor="middle">rated human</text>
<text class="s" x="640" y="11" text-anchor="end">mean</text>
<text class="t" x="136" y="54.0" text-anchor="end">Plain AI</text>
<rect x="141.0" y="40.0" width="18.0" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="150.0" y1="34.0" x2="150.0" y2="64.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="54.0" text-anchor="end" font-size="15">0%</text>
<circle cx="150.0" cy="49.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="150.0" cy="49.0" r="12" tabindex="0" data-tip="0% human|Plain AI, run 1"/>
<text class="t" x="136" y="108.0" text-anchor="end">Rewritten once</text>
<rect x="141.0" y="94.0" width="18.0" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="150.0" y1="88.0" x2="150.0" y2="118.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="108.0" text-anchor="end" font-size="15">0%</text>
<circle cx="150.0" cy="103.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="150.0" cy="103.0" r="12" tabindex="0" data-tip="0% human|Rewritten once, run 1"/>
<text class="t" x="136" y="162.0" text-anchor="end">Five rounds</text>
<rect x="141.0" y="148.0" width="340.4" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="359.3" y1="142.0" x2="359.3" y2="172.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="162.0" text-anchor="end" font-size="15">53%</text>
<circle cx="424.6" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="424.6" cy="157.0" r="12" tabindex="0" data-tip="69% human|Five rounds, run 1"/>
<circle cx="472.4" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="472.4" cy="157.0" r="12" tabindex="0" data-tip="81% human|Five rounds, run 2"/>
<circle cx="321.1" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="321.1" cy="157.0" r="12" tabindex="0" data-tip="43% human|Five rounds, run 3"/>
<circle cx="150.0" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="150.0" cy="157.0" r="12" tabindex="0" data-tip="0% human|Five rounds, run 4"/>
<circle cx="428.6" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="428.6" cy="157.0" r="12" tabindex="0" data-tip="70% human|Five rounds, run 5"/>
<text class="t" x="136" y="216.0" text-anchor="end">Ten rounds</text>
<rect x="141.0" y="202.0" width="400.1" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="420.6" y1="196.0" x2="420.6" y2="226.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="216.0" text-anchor="end" font-size="15">68%</text>
<circle cx="504.2" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="504.2" cy="211.0" r="12" tabindex="0" data-tip="89% human|Ten rounds, run 1"/>
<circle cx="444.5" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="444.5" cy="211.0" r="12" tabindex="0" data-tip="74% human|Ten rounds, run 2"/>
<circle cx="150.0" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="150.0" cy="211.0" r="12" tabindex="0" data-tip="0% human|Ten rounds, run 3"/>
<circle cx="472.4" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="472.4" cy="211.0" r="12" tabindex="0" data-tip="81% human|Ten rounds, run 4"/>
<circle cx="532.1" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="532.1" cy="211.0" r="12" tabindex="0" data-tip="96% human|Ten rounds, run 5"/>
</svg>
</figure>



| Stage | Runs scanned | Human score of each | Words shared with the plain version |
|---|---|---|---|
| Plain AI | 1 | 0% | 1.000 |
| Rewritten once | 1 | 0% | 0.774 |
| Five rounds | 5 | 69%, 81%, 43%, 0%, 70% | 0.653 |
| Ten rounds | 5 | 89%, 74%, 0%, 81%, 96% | 0.631 |



## What goes wrong

<p class="v-plain">Ten rounds of rewriting damage a text in three different ways. Each one is shown below with an example from the runs.</p>
<p class="v-tuned">Let us see how the text is damaged in three ways by rewriting the text in ten rounds. Here is an illustration (taken from the runs).</p>
<p class="v-prompt">Ten rounds of rewriting damage a text in three different ways. Let's go through each one below with an example from the runs.</p>

<p class="v-plain"><strong>It changes facts.</strong> The model does not know which words carry the meaning, so it rewords them as freely as the rest. One paragraph of the test text says that extra training passes make the model memorise the posts instead of learning from them. After ten rounds, one run had it saying that further passes will result in the model learning from the posts rather than simply memorising them. The sentence reads well and says the opposite.</p>
<p class="v-tuned"><strong>It changes facts.</strong> The model does not know which words carry the meaning. It rewords them as freely as the rest. In one of the paragraphs in the text it states that more training passes will result in the model starting to memorise the posts rather than learning from the posts. After ten rounds, one run gave this sentence and states that the additional passes will make the model learn from the posts rather than memorise the posts. The sentence flows nicely and says the opposite.</p>
<p class="v-prompt"><strong>It changes facts.</strong> Here is the catch - the model has no idea which words carry the meaning, so it rewords them as freely as everything else. One paragraph of the test text says that extra training passes make the model memorise the posts instead of learning from them. After ten rounds, one run had it saying that further passes will result in the model learning from the posts rather than simply memorising them. Read it again, the sentence reads really well and says the exact opposite! Ouch.</p>

<p class="v-plain"><strong>It invents.</strong> One run added that the GPU was faster than the CPU, which nobody had said. Another began a paragraph with Observing Figure 50, when the plain version speaks of 50 held-back pairs and there is no figure. A third defined a base model as one that is first trained to continue text and then trained to follow instructions. That is the definition of an instruction-tuned model, which is exactly what a base model is not.</p>
<p class="v-tuned"><strong>It invents.</strong> One run added that the GPU was faster than the CPU; this nobody has stated. Another started a paragraph with Observing Figure 50, when the plain version mentions 50 held-back pairs and there is no figure. A third defined a base model as one which is first trained to continue text and then trained to follow instructions. This is the definition of an instruction-tuned model, which is exactly what a base model is not.</p>
<p class="v-prompt"><strong>It invents.</strong> It gets better. One run added that the GPU was faster than the CPU, which nobody had said. Another began a paragraph with Observing Figure 50, when the plain version speaks of 50 held-back pairs and there is no figure to observe. A third defined a base model as one that is first trained to continue text and then trained to follow instructions. That is the definition of an instruction-tuned model, which is exactly what a base model is not (my tongue hurts just reading it!).</p>

<p class="v-plain"><strong>It drops words.</strong> In earlier experiments with the first, smaller attempt at the model, nine wrong paragraphs out of ten were sentences with a hole in them, such as I will be using a of 0.00005 with a cosine. The words learning rate and schedule had simply gone. These are easy for a reader to spot. A reversed meaning in a smooth sentence is not.</p>
<p class="v-tuned"><strong>It drops words.</strong> So when we tried this with the first, smaller attempt at the model early on, nine out of ten wrong paragraphs were a sentence with a hole in them such as I will be using a of 0.00005 with a cosine. The words learning rate and schedule had simply gone. These are easy for a reader to spot. A reversed meaning in a smooth sentence is not.</p>
<p class="v-prompt"><strong>It drops words.</strong> In earlier experiments with the first, smaller attempt at the model, nine wrong paragraphs out of ten were sentences with a hole in them, such as I will be using a of 0.00005 with a cosine. The words learning rate and schedule had simply gone. These are easy for a reader to spot - you stumble on them straight away. A reversed meaning in a smooth sentence is a whole different beast.</p>


## The whole pipeline

<div class="v-plain"><p>Left alone, ten rounds of rewriting get past the detector only some of the time, and they damage the facts on the way. So the rewriting was wrapped in a pipeline: a fixed sequence of five steps that runs from one command.</p><ul><li>What goes in is a list of plain paragraphs.</li><li>What comes out is the same paragraphs in the author's voice, each with a short report that says which round it came from and whether anything had to be repaired.</li></ul></div>
<div class="v-tuned"><p>When we run the ten rounds of rewriting left alone it is interesting to note that only sometimes a rewriting gets by the detector. And it hurts the facts on the way.</p><ul><li>So what we did was to place rewriting behind a pipeline; a fixed sequence of five steps which can be run from one command.</li><li>Given a list of plain paragraphs as input the pipeline outputs the same paragraphs in the author’s voice - each with a short report indicating which round it came from, and whether or not anything had to be fixed.</li></ul></div>
<p class="v-prompt">So what happens if we leave it alone? Ten rounds of rewriting get past the detector only some of the time, and they damage the facts on the way. Let's fix this by wrapping the rewriting in a pipeline: a fixed sequence of five steps that runs from one command. What goes in is a list of plain paragraphs. What comes out is the same paragraphs in the author's voice, each with a short report that tells us which round it came from and whether anything had to be repaired.</p>

<p class="v-plain">Two models take part, and they have very different jobs. The voice model, the one trained in the <a href="/80000-Words-Of-Me/">second post</a>, writes all of the prose. A chat model never writes prose. It lists the key terms of each paragraph before the rewriting starts, and it checks each finished paragraph against the plain version afterwards. There is one exception: if a paragraph is still wrong after everything else has been tried, the chat model may change a few words in it.</p>
<p class="v-tuned">We will have two models. They will have very different roles. The voice model (the one we trained in the <a href="/80000-Words-Of-Me/">second post</a>) will write all the prose. The chat model will never write prose. The chat model will list the key terms of each paragraph prior to rewriting and will check each rewritten paragraph against the plain version afterwards. One exception - if a paragraph is still wrong after all else is done, a chat model can change a few words in it.</p>
<p class="v-prompt">Two models take part and they have very different jobs. The voice model, the one we trained in the <a href="/80000-Words-Of-Me/">second post</a>, writes all of the prose. A chat model never writes prose. It lists the key terms of each paragraph before the rewriting starts and checks each finished paragraph against the plain version afterwards. There is one exception: if a paragraph is still wrong after everything else has been tried, the chat model is allowed to change a few words in it.</p>


<figure class="chart flow" role="group" aria-label="The five steps of the pipeline in order">
<figcaption><strong>One command, five steps</strong><span>Blue steps write prose. Orange steps only read it, except the last.</span></figcaption>

<ol><li><h4>List the key terms <span class="who" style="background:#eb6834">chat model</span><span class="loop">once per paragraph</span></h4><p>Four to eight words that carry the facts of the paragraph. A rewrite that loses them no longer says the same thing.</p></li><li><h4>Rewrite <span class="who" style="background:#2a78d6">voice model</span><span class="loop">10 rounds × 5 candidates</span></h4><p>The model rewrites the paragraph, then rewrites its own output. A candidate must pass every guard. Among those that pass, the least machine-like one is kept.</p><ul><li>same numbers</li><li>similar length</li><li>no broken sentences</li><li>key terms present</li></ul></li><li><h4>Judge <span class="who" style="background:#eb6834">chat model</span><span class="loop">newest round first</span></h4><p>Each paragraph is read against the plain version and marked correct, blurred or wrong. Only the facts count, not the style.</p></li><li><h4>Roll back <span class="who" style="background:#6b6f8c">no model</span></h4><p>A paragraph marked wrong is replaced by its newest earlier round that was not wrong. Every word still comes from the voice model.</p></li><li><h4>Patch <span class="who" style="background:#eb6834">chat model</span><span class="loop">last resort</span></h4><p>If every round was wrong, a few words are changed to repair the fact. If that fails too, the plain paragraph is used.</p></li></ol>
</figure>



## Step 2: the guards

<p class="v-plain">Each round the voice model writes five candidates for every paragraph. A candidate is kept only if it passes every one of the checks below. None of them uses a model. They are plain comparisons of the candidate with the original paragraph.</p>
<p class="v-tuned">The voice model will write five candidates for each paragraph for each round. We will only save a candidate if it passes all the following check. Note that none of these will use a model. These are simply a comparison between the candidate and paragraph.</p>
<p class="v-prompt">Each round the voice model writes five candidates for every paragraph. A candidate is only kept if it passes every one of the checks below. Note that none of them uses a model - they are plain comparisons of the candidate with the original paragraph.</p>

<p class="v-plain"><strong>Same numbers.</strong> Every number in the original must appear in the candidate, the same number of times, and the candidate must contain no other number. If the original says 22 posts and 26,282 words, a candidate that says 23 posts is thrown out, and so is one that adds a year.</p>
<p class="v-tuned"><strong>Same numbers.</strong> The candidate must have the same numbers as the original, the same number of times. It cannot have other numbers. If our original has 22 posts and 26,282 words we would discard a candidate with 23 posts and we would also discard a candidate which adds a year.</p>
<p class="v-prompt"><strong>Same numbers.</strong> Numbers first. Every number in the original must appear in the candidate, the same number of times, and the candidate must contain no other number. If the original says 22 posts and 26,282 words, a candidate that says 23 posts is thrown out, and so is one that sneaks in a year.</p>

<p class="v-plain"><strong>Similar length.</strong> The candidate must have between 75% and 135% as many words as the original. This stops the model from quietly dropping a sentence, and from padding the paragraph with new ones.</p>
<p class="v-tuned"><strong>Similar length.</strong> The candidate should have 75% to 135% of the words of the original. This will prevent our model from silenty dropping a sentence and also prevent from padding the paragraph with new ones.</p>
<p class="v-prompt"><strong>Similar length.</strong> Next comes length. The candidate must have between 75% and 135% as many words as the original. This stops the model from quietly dropping a sentence, and also from padding the paragraph with new ones.</p>

<p class="v-plain"><strong>Same questions.</strong> The candidate must have as many question marks as the original, so that a statement cannot turn into a question.</p>
<p class="v-tuned"><strong>Same questions.</strong> NB Note that the candidate must have as many question marks as the original statement (so a statement cannot become a question).</p>
<p class="v-prompt"><strong>Same questions.</strong> Question marks are next. The candidate must have as many question marks as the original, so that a statement cannot magically turn into a question.</p>

<p class="v-plain"><strong>No holes.</strong> A pattern looks for the marks that a dropped word leaves behind: a small word followed directly by a full stop, two small words that cannot sit together, or a space before a comma. A candidate containing with a cosine followed by a full stop, or a of 0.00005, is thrown out.</p>
<p class="v-tuned"><strong>No holes.</strong> The pattern searches for the traces of a dropped word: small word followed by a full stop, two small words which cannot be sitting together, or a space before a comma. A candidate containing with a cosine followed by a full stop or a of 0.00005 is thrown out.</p>
<p class="v-prompt"><strong>No holes.</strong> Now for the holes. A pattern looks for the marks that a dropped word leaves behind: a small word followed directly by a full stop, two small words that cannot sit together, or a space before a comma. A candidate containing with a cosine followed by a full stop, or a of 0.00005, is thrown out.</p>

<p class="v-plain"><strong>A proper opening.</strong> The candidate must start with a capital letter and a full first sentence. This check was added after reading the output, because the model sometimes dropped the first word of a paragraph, or opened with a note of two words.</p>
<p class="v-tuned"><strong>A proper opening.</strong> The candidate must begin with a capital letter and a full first sentence. This was added after I have read the output from the model due to the fact that the model sometimes drops the first word from the paragraph or begins with a note of two words.</p>
<p class="v-prompt"><strong>A proper opening.</strong> The candidate must also start with a capital letter and a full first sentence. I added this check after reading the output, since the model sometimes dropped the first word of a paragraph, or opened with a little note of two words.</p>

<p class="v-plain"><strong>Key terms present.</strong> The words that carry the facts of the paragraph must still be there. Where these words come from is explained next.</p>
<p class="v-tuned"><strong>Key terms present.</strong> Note that the words which bear the facts of the paragraph must still be there. Where these words are coming from will be explained next.</p>
<p class="v-prompt"><strong>Key terms present.</strong> Finally, the words that carry the facts of the paragraph must still be there. Where do these words come from? Read on!</p>

<p class="v-plain">The key terms come from step 1. A chat model reads each plain paragraph once and lists four to eight single words that carry its facts, such as cosine, adapter or GPTZero. It is told to prefer words that have no synonym, because the voice model is supposed to change the others. One term may be missing from a list of five or more, and only the first five letters are compared, so that vocab still counts as vocabulary.</p>
<p class="v-tuned">The key terms are from step 1. Use a chat model to read each of the plain paragraphs and list four to eight single words which contains your facts (e.g. cosine, adapter, GPTZero). Tell the model to prefer words which have no synonyms since we expect the voice model to make the others change. One word might be missing from a list of five or more words and we only compare the first five letters - vocab still counts as vocabulary.</p>
<p class="v-prompt">The key terms come from step 1. A chat model reads each plain paragraph once and lists four to eight single words that carry its facts, such as cosine, adapter or GPTZero. It is told to prefer words that have no synonym, since the voice model is supposed to change the others. One term may be missing from a list of five or more, and only the first five letters are compared, so that vocab still counts as vocabulary.</p>


```python
BROKEN = re.compile(r"\b(a|an|the|of|with|between|using|and|to|in|for|by|from|called|named|was|is)\s*[.,;:!?](\s|$)"   # "with a cosine ."
                    r"|\b(a|an|the|of|with|between|using|and|to|was|is|in|for|by|from|called|named)\s+(of|and|or|with)\b"   # "a of 0.00005"
                    r"|\s[.,;:](\s|$)|\(\s*\)|\bbetween and\b", re.I)

def has_terms(terms, cand):
    low = cand.lower()                                   # first five letters, so that "vocab" still counts as "vocabulary"
    missing = sum(1 for w in terms if w.lower()[:5] not in low)
    return missing <= (1 if len(terms) >= 5 else 0)

def ok(orig, terms, cur, cand):
    if not cand or cand == cur or '\n' in cand: return False
    r = len(cand.split()) / len(orig.split())
    return (nums(orig) == nums(cand)                     # every number, and nothing but those numbers
            and 0.75 <= r <= 1.35                        # not much shorter or longer
            and orig.count('?') == cand.count('?')
            and not BROKEN.search(cand)                  # no hole where a word dropped out
            and has_terms(terms, cand))                  # the words that carry the facts
```


<p class="v-plain">Two details matter. The candidate is always compared with the original plain paragraph, never with the previous round, so small losses cannot add up over ten rounds. And the checks are deliberately crude. They cannot tell whether a sentence means the same thing. They only catch damage that leaves a mark. A candidate that fails is thrown away, and if all five fail the paragraph stays as it was until the next round.</p>
<p class="v-tuned">Two things matter. Always compare the candidate to the plain paragraph (not to the previous round) so small losses cannot add up over ten rounds. These checks are crude on purpose. They cannot tell if a sentence is conveying the same meaning. All they can catch is the damage which leaves a mark. If any candidate fails we simply throw it away. If all five candidates fail then the paragraph stays as it was until the next round.</p>
<p class="v-prompt">Two details are worth stressing. The candidate is always compared with the original plain paragraph, never with the previous round, so small losses cannot add up over ten rounds. And the checks are deliberately crude. They cannot tell whether a sentence means the same thing, they only catch damage that leaves a mark. A candidate that fails is thrown away, and if all five fail the paragraph simply stays as it was until the next round.</p>


## Choosing among the survivors

<p class="v-plain">Often several candidates pass. The papers that do best against detectors let a detector choose. In <a href="https://arxiv.org/abs/2506.07001">Adversarial Paraphrasing</a> by Cheng and colleagues, a detector scores the candidate next words at every step of the writing, and the least machine-like one is kept. This pipeline does something similar with whole candidates, using what is already loaded. The plain base model, with the adapter switched off, acts as the detector: machine text is the text a language model finds most predictable, so the candidate it finds most surprising is preferred. This is the loss from the <a href="/80000-Words-Of-Me/">second post</a>, used the other way round.</p>
<p class="v-tuned">Note that we can have more than one candidate which passes. The papers which performs best on the detectors gives the option to the detector. In <a href="https://arxiv.org/abs/2506.07001">Adversarial Paraphrasing</a> by Cheng and colleagues a detector is used which scores the candidate next words at every step of the writing and the least machine like one is kept. The pipeline will do something similar on whole candidates with whatever is already loaded. The plain base model (with the adapter switched off) will act as the detector: machine text is the text which the language model finds most predictable so we prefer the candidate which the language model finds most surprising. This is the loss from the <a href="/80000-Words-Of-Me/">second post</a> (used the other way round).</p>
<p class="v-prompt">Often several candidates pass, so how do we pick one? The papers that do best against detectors let a detector choose. In <a href="https://arxiv.org/abs/2506.07001">Adversarial Paraphrasing</a> by Cheng and colleagues, a detector scores the candidate next words at every step of the writing, and the least machine-like one is kept. Our pipeline does something similar with whole candidates, using what is already loaded. The plain base model, with the adapter switched off, acts as the detector: machine text is the text a language model finds most predictable, so we prefer the candidate it finds most surprising. This is the loss from the <a href="/80000-Words-Of-Me/">second post</a>, just used the other way round.</p>

<div class="v-plain"><p>Two more signals are ranked with it.</p><ul><li>One is how few words the candidate shares with the plain version.</li><li>The other is how uneven its sentence lengths are, because people mix short and long sentences more than chat models do.</li></ul><p>The candidate with the best three ranks together is kept.</p></div>
<div class="v-tuned"><p>Two other signals are ranked together with it.</p><ul><li>How few words does the candidate share with the plain version.</li><li>How uneven are the sentence lengths of the candidate, because people use a mix of short and long sentences more than chat models do.</li></ul><p>The candidate with the best three ranks together is kept.</p></div>
<div class="v-prompt"><p>Two more signals are ranked alongside it.</p><ul><li>One is how few words the candidate shares with the plain version.</li><li>The other is how uneven its sentence lengths are, since people mix short and long sentences more than chat models do.</li></ul><p>We add the three ranks together and the candidate with the best result is the one we keep.</p></div>


```python
def surprise(text):
    # mean loss per token under the base model with the adapter switched off: a zero-shot detector
    e = tok(text, return_tensors='pt').to('mps')
    with torch.no_grad(), model.disable_adapter():
        return model(**e, labels=e['input_ids']).loss.item()

def burst(text):
    n = [len(s.split()) for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    m = sum(n) / len(n)
    return (sum((x - m) ** 2 for x in n) / len(n)) ** 0.5 / m          # spread of sentence lengths

def choose(orig, good):
    keys = [[overlap(orig, c) for c in good],            # fewer words shared with the plain version
            [-surprise(c) for c in good],                # less predictable to a language model
            [-burst(c) for c in good]]                   # more uneven sentences
    rank = lambda v: [sorted(v).index(x) for x in v]
    total = [sum(r) for r in zip(*(rank(v) for v in keys))]
    return good[total.index(min(total))]
```



## Steps 3 to 5: judge, roll back, patch

<p class="v-plain">The guards cannot see a changed meaning. A sentence that says the model learns when it should say memorises has all its numbers and all its terms. So after the last round a chat model reads every paragraph against the plain version and marks it correct, blurred or wrong. Blurred means a small qualifier was lost and a reader would not be misled. This idea comes from <a href="https://arxiv.org/abs/2606.00392">DEPO</a> by Wang and colleagues, where the rewriter is trained to keep its rewrites, on average, above a fixed level of similarity to the original.</p>
<p class="v-tuned">Guards are unable to see a change in meaning. A sentence which states that the model learns instead of memorises will contain all the numbers and all the terms. After the final round a chat model will go through all the paragraphs and read the paragraphs to the plain one and mark each paragraph as correct, blurred or wrong. Blurred means that a small qualifier was lost but the reader would not be mislead. This idea was initially proposed by Wang et al in <a href="https://arxiv.org/abs/2606.00392">DEPO</a> where the rewriter is trained to keep its rewrites, on average, above a fixed level of similarity to the original.</p>
<p class="v-prompt">The guards cannot see a changed meaning. A sentence that says the model learns when it should say memorises still has all its numbers and all its terms, so everything looks fine! To catch this, after the last round a chat model reads every paragraph against the plain version and marks it correct, blurred or wrong. Blurred means a small qualifier was lost and a reader would not be misled. This idea comes from <a href="https://arxiv.org/abs/2606.00392">DEPO</a> by Wang and colleagues, where the rewriter is trained to keep its rewrites, on average, above a fixed level of similarity to the original.</p>

<p class="v-plain">A paragraph marked wrong is not rewritten by the chat model, because that would bring the chat voice back. It is rolled back to its newest earlier round that was not wrong. All ten rounds are kept, so nothing has to be generated again. Only if every round is wrong does the chat model change a few words, and if that fails the plain paragraph is used.</p>
<p class="v-tuned">When a paragraph is wrong we do not want to use the chat model because this will restore the chat model voice. When we detect a wrong paragraph we will roll back to the most recent paragraph from an earlier round which is not wrong. All ten rounds are saved so we do not have to regenerate anything. We only use the chat model as a fallback when all rounds are wrong in order to rewrite a few words - if this fails we fallback to the plain paragraph.</p>
<p class="v-prompt">A paragraph marked wrong is not rewritten by the chat model - that would bring the chat voice right back. Instead it is rolled back to its newest earlier round that was not wrong. Since all ten rounds are kept, nothing has to be generated again. Only if every round is wrong does the chat model change a few words, and if that fails we simply use the plain paragraph.</p>


```python
for k, orig in enumerate(original):
    pick = None
    for r in range(len(rounds) - 1, -1, -1):             # newest round first
        verdict, why = judge(orig, rounds[r][k])         # chat model: "ok", "minor" or "wrong", with one sentence of reason
        if verdict != 'wrong':
            pick = rounds[r][k]; break                   # round ten if it is fine, else the newest round that is
    if pick is None:
        pick = patch(orig, rounds[-1][k], why)           # change as few words as possible
        if judge(orig, pick)[0] == 'wrong': pick = orig  # give up: the plain paragraph
    final.append(pick)
```


<p class="v-plain">Here is one paragraph going through it. After ten rounds the model had reversed the point about memorising. The judge caught it, and the paragraph was rolled back to round five, which still reads like the author and says the right thing.</p>
<p class="v-tuned">So this is one paragraph going through it. After ten rounds the model has flipped the point about memorising. The judge caught it and the paragraph has been reverted to round five which still reads like the author and says the right thing.</p>
<p class="v-prompt">Let us look at one paragraph going through the process. After ten rounds the model had reversed the point about memorising. The judge caught it and the paragraph was rolled back to round five, which still reads like the author and says the right thing. Pretty neat huh?</p>


<div class="pipe-example">
<div><b>Plain version</b>The 50 held-back pairs show when to stop. Before training, the loss on them was 1.006. After the first pass it fell to 0.808. After the second pass it rose to 0.834, and after the third to 0.991, while the loss on the training pairs kept falling to 0.259. With only 328 examples, extra passes make the model memorise the posts instead of learning from them. The adapter saved after the first pass was used for everything that follows.</div>
<div class="bad"><b>Round ten · judged wrong</b>The 50 pairs which we have withheld will help us to understand when we should stop. Before we started training on the pairs our loss was 1.006 after the first pass this dropped to 0.808 and after the second pass we were at 0.834 and after the third pass we were at 0.991 on the held back pairs and on the training pairs we had a loss of 0.259. Our training set only consists of 328 examples so <mark>further passes will result in the model learning from the posts rather than simply memorising them</mark>. We will continue to use the adapter saved after the first pass.</div>
<div class="good"><b>Rolled back to round five · judged correct</b>The 50 pairs we have withheld will give us some indication on when to stop. Before we started training on the pairs our loss was 1.006, after the first pass this dropped to 0.808 and after the second pass we were at 0.834 and after the third pass we were at 0.991 on the held back pairs and on the training pairs we had a loss of 0.259. Given that our training set only has 328 examples further passes will result in the model memorising the posts rather than learning from them. We will use the adapter saved after the first pass for everything which follows.</div>
</div>


*The paragraph is from an earlier draft, so its figures are not the ones in the second post.*



## What the pipeline scores

<p class="v-plain">The five runs were then passed through the judge. Each run is a rewrite of the same twelve test paragraphs, so five runs make 60 rewritten paragraphs in all. Of those 60, 47 were kept as they were after round ten, 12 were rolled back to an earlier round and 1 needed a few words changed. None fell back to the plain version. Afterwards the judge marked 28 paragraphs correct, 32 blurred and none wrong.</p>
<p class="v-tuned">So now we can run the five runs through the judge. Each run is a rewrite of the same twelve test paragraphs and so five runs make 60 rewritten paragraphs in all. Of these 60, 47 were kept as they were after round ten, 12 were rolled back to an earlier round and 1 needed a few words changed. None fell back to the plain version. Afterwards the judge marked 28 paragraphs correct, 32 blurred and none wrong.</p>
<p class="v-prompt">Now we passed the five runs through the judge. Each run is a rewrite of the same twelve test paragraphs, so five runs make 60 rewritten paragraphs in all. Of those 60, 47 were kept as they were after round ten, 12 were rolled back to an earlier round and 1 needed a few words changed. None fell back to the plain version. Afterwards the judge marked 28 paragraphs correct, 32 blurred and none wrong.</p>


<figure class="chart " role="group" aria-label="Stacked bars of paragraphs kept, rolled back and patched for five runs">
<figcaption><strong>Four paragraphs in five survive ten rounds untouched</strong><span>What the judge did with the twelve paragraphs of each run after ten rounds.</span></figcaption>
<ul class="legend"><li><i style="background:#2a78d6"></i>Kept at round ten</li><li><i style="background:#b9b8b3"></i>Rolled back to an earlier round</li><li><i style="background:#eb6834"></i>Patched</li></ul>
<svg viewBox="0 0 640 184" role="img" aria-label="Stacked bars of paragraphs kept, rolled back and patched for five runs">
<clipPath id="c29"><rect x="80" y="10.0" width="552" height="20" rx="7"/></clipPath>
<text class="t" x="66" y="25.0" text-anchor="end">Run 1</text><g clip-path="url(#c29)">
<rect x="80.0" y="10.0" width="552.0" height="20" fill="#2a78d6" tabindex="0" data-tip="12 kept at round ten|Run 1"/>
<text x="89.0" y="24.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">12</text>
</g>
<clipPath id="c30"><rect x="80" y="46.0" width="552" height="20" rx="7"/></clipPath>
<text class="t" x="66" y="61.0" text-anchor="end">Run 2</text><g clip-path="url(#c30)">
<rect x="80.0" y="46.0" width="458.0" height="20" fill="#2a78d6" tabindex="0" data-tip="10 kept at round ten|Run 2"/>
<text x="89.0" y="60.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">10</text>
<rect x="540.0" y="46.0" width="92.0" height="20" fill="#b9b8b3" tabindex="0" data-tip="2 rolled back|Run 2"/>
<text x="549.0" y="60.5" fill="#1c1f3a" font-size="12.5" font-weight="600" pointer-events="none">2</text>
</g>
<clipPath id="c31"><rect x="80" y="82.0" width="552" height="20" rx="7"/></clipPath>
<text class="t" x="66" y="97.0" text-anchor="end">Run 3</text><g clip-path="url(#c31)">
<rect x="80.0" y="82.0" width="320.0" height="20" fill="#2a78d6" tabindex="0" data-tip="7 kept at round ten|Run 3"/>
<text x="89.0" y="96.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">7</text>
<rect x="402.0" y="82.0" width="182.0" height="20" fill="#b9b8b3" tabindex="0" data-tip="4 rolled back|Run 3"/>
<text x="411.0" y="96.5" fill="#1c1f3a" font-size="12.5" font-weight="600" pointer-events="none">4</text>
<rect x="586.0" y="82.0" width="46.0" height="20" fill="#eb6834" tabindex="0" data-tip="1 patched|Run 3"/>
<text x="595.0" y="96.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">1</text>
</g>
<clipPath id="c32"><rect x="80" y="118.0" width="552" height="20" rx="7"/></clipPath>
<text class="t" x="66" y="133.0" text-anchor="end">Run 4</text><g clip-path="url(#c32)">
<rect x="80.0" y="118.0" width="458.0" height="20" fill="#2a78d6" tabindex="0" data-tip="10 kept at round ten|Run 4"/>
<text x="89.0" y="132.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">10</text>
<rect x="540.0" y="118.0" width="92.0" height="20" fill="#b9b8b3" tabindex="0" data-tip="2 rolled back|Run 4"/>
<text x="549.0" y="132.5" fill="#1c1f3a" font-size="12.5" font-weight="600" pointer-events="none">2</text>
</g>
<clipPath id="c33"><rect x="80" y="154.0" width="552" height="20" rx="7"/></clipPath>
<text class="t" x="66" y="169.0" text-anchor="end">Run 5</text><g clip-path="url(#c33)">
<rect x="80.0" y="154.0" width="366.0" height="20" fill="#2a78d6" tabindex="0" data-tip="8 kept at round ten|Run 5"/>
<text x="89.0" y="168.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">8</text>
<rect x="448.0" y="154.0" width="184.0" height="20" fill="#b9b8b3" tabindex="0" data-tip="4 rolled back|Run 5"/>
<text x="457.0" y="168.5" fill="#1c1f3a" font-size="12.5" font-weight="600" pointer-events="none">4</text>
</g>
</svg>
</figure>

| Twelve paragraphs per run | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | All |
|---|---|---|---|---|---|---|
| Kept at round ten | 12 | 10 | 7 | 10 | 8 | 47 |
| Rolled back to an earlier round | 0 | 2 | 4 | 2 | 4 | 12 |
| Patched | 0 | 0 | 1 | 0 | 0 | 1 |
| Plain version used | 0 | 0 | 0 | 0 | 0 | 0 |


<p class="v-plain">Then the cleaned texts were scanned. The five runs scored 89%, 80%, 66%, 81% and 97% human: 83% on average, with every run rated human. The plain version of the same text scored 0%.</p>
<p class="v-tuned">Step three we cleaned the text and scanned it. The five runs scored 89%, 80%, 66%, 81% and 97% human: 83% on average with every run scored human. The plain version of the same text scored 0%.</p>
<p class="v-prompt">Next, we scanned the cleaned texts. The five runs scored 89%, 80%, 66%, 81% and 97% human: 83% on average, with every run rated human. The plain version of the same text scored 0%.</p>


<figure class="chart " role="group" aria-label="Dot chart of GPTZero human scores at each stage including the full pipeline">
<figcaption><strong>With the check, all five runs are rated human</strong><span>GPTZero human score at each stage, with the full pipeline in the last row. Each dot is one scanned run.</span></figcaption>

<svg viewBox="0 0 640 322" role="img" aria-label="Dot chart of GPTZero human scores at each stage including the full pipeline">
<line class="grid" x1="210.0" y1="0" x2="210.0" y2="294"/><text class="s" x="210.0" y="312" text-anchor="middle">0%</text>
<line class="dash" x1="294.5" y1="0" x2="294.5" y2="294"/><text class="s" x="294.5" y="312" text-anchor="middle">25%</text>
<line class="dash" x1="379.0" y1="0" x2="379.0" y2="294"/><text class="s" x="379.0" y="312" text-anchor="middle">50%</text>
<line class="dash" x1="463.5" y1="0" x2="463.5" y2="294"/><text class="s" x="463.5" y="312" text-anchor="middle">75%</text>
<line class="grid" x1="548.0" y1="0" x2="548.0" y2="294"/><text class="s" x="548.0" y="312" text-anchor="middle">100%</text>
<rect x="379.0" y="0" width="169.0" height="294" fill="#2a78d6" opacity=".045"/>
<text class="s" x="463.5" y="11" text-anchor="middle">rated human</text>
<text class="s" x="640" y="11" text-anchor="end">mean</text>
<text class="t" x="196" y="54.0" text-anchor="end">Plain AI</text>
<rect x="201.0" y="40.0" width="18.0" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="210.0" y1="34.0" x2="210.0" y2="64.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="54.0" text-anchor="end" font-size="15">0%</text>
<circle cx="210.0" cy="49.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="210.0" cy="49.0" r="12" tabindex="0" data-tip="0% human|Plain AI, run 1"/>
<text class="t" x="196" y="108.0" text-anchor="end">Rewritten once</text>
<rect x="201.0" y="94.0" width="18.0" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="210.0" y1="88.0" x2="210.0" y2="118.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="108.0" text-anchor="end" font-size="15">0%</text>
<circle cx="210.0" cy="103.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="210.0" cy="103.0" r="12" tabindex="0" data-tip="0% human|Rewritten once, run 1"/>
<text class="t" x="196" y="162.0" text-anchor="end">Five rounds</text>
<rect x="201.0" y="148.0" width="291.8" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="387.8" y1="142.0" x2="387.8" y2="172.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="162.0" text-anchor="end" font-size="15">53%</text>
<circle cx="443.2" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="443.2" cy="157.0" r="12" tabindex="0" data-tip="69% human|Five rounds, run 1"/>
<circle cx="483.8" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="483.8" cy="157.0" r="12" tabindex="0" data-tip="81% human|Five rounds, run 2"/>
<circle cx="355.3" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="355.3" cy="157.0" r="12" tabindex="0" data-tip="43% human|Five rounds, run 3"/>
<circle cx="210.0" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="210.0" cy="157.0" r="12" tabindex="0" data-tip="0% human|Five rounds, run 4"/>
<circle cx="446.6" cy="157.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="446.6" cy="157.0" r="12" tabindex="0" data-tip="70% human|Five rounds, run 5"/>
<text class="t" x="196" y="216.0" text-anchor="end">Ten rounds</text>
<rect x="201.0" y="202.0" width="342.5" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="439.8" y1="196.0" x2="439.8" y2="226.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="216.0" text-anchor="end" font-size="15">68%</text>
<circle cx="510.8" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="510.8" cy="211.0" r="12" tabindex="0" data-tip="89% human|Ten rounds, run 1"/>
<circle cx="460.1" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="460.1" cy="211.0" r="12" tabindex="0" data-tip="74% human|Ten rounds, run 2"/>
<circle cx="210.0" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="210.0" cy="211.0" r="12" tabindex="0" data-tip="0% human|Ten rounds, run 3"/>
<circle cx="483.8" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="483.8" cy="211.0" r="12" tabindex="0" data-tip="81% human|Ten rounds, run 4"/>
<circle cx="534.5" cy="211.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="534.5" cy="211.0" r="12" tabindex="0" data-tip="96% human|Ten rounds, run 5"/>
<text class="t" x="196" y="270.0" text-anchor="end">Ten rounds, then the check</text>
<rect x="424.1" y="256.0" width="122.8" height="18" rx="9" fill="#2a78d6" opacity=".14"/>
<line x1="489.2" y1="250.0" x2="489.2" y2="280.0" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/>
<text class="v" x="640" y="270.0" text-anchor="end" font-size="15">83%</text>
<circle cx="510.8" cy="265.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="510.8" cy="265.0" r="12" tabindex="0" data-tip="89% human|Ten rounds, then the check, run 1"/>
<circle cx="480.4" cy="265.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="480.4" cy="265.0" r="12" tabindex="0" data-tip="80% human|Ten rounds, then the check, run 2"/>
<circle cx="433.1" cy="265.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="433.1" cy="265.0" r="12" tabindex="0" data-tip="66% human|Ten rounds, then the check, run 3"/>
<circle cx="483.8" cy="265.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="483.8" cy="265.0" r="12" tabindex="0" data-tip="81% human|Ten rounds, then the check, run 4"/>
<circle cx="537.9" cy="265.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="537.9" cy="265.0" r="12" tabindex="0" data-tip="97% human|Ten rounds, then the check, run 5"/>
</svg>
</figure>



| GPTZero human score, twelve paragraphs | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Mean | Spread (s.d.) | Rated human |
|---|---|---|---|---|---|---|---|---|
| Five rounds | 69% | 81% | 43% | 0% | 70% | 53% | 32.5 | 3 of 5 |
| Ten rounds, before the check | 89% | 74% | 0% | 81% | 96% | 68% | 38.9 | 4 of 5 |
| Ten rounds, after the check | 89% | 80% | 66% | 81% | 97% | 83% | 11.5 | 5 of 5 |
| Words shared with the plain version | 0.658 | 0.653 | 0.611 | 0.642 | 0.648 | 0.642 | | |


<div class="v-plain"><p>The surprise is what the check does to the score. Rolling a paragraph back puts it closer to the plain wording, so the check was expected to cost something. It never did.</p><ul><li>The run with no wrong paragraphs kept its 89%, and another stayed at 81%.</li><li>Two others went from 74% to 80% and from 96% to 97%.</li><li>And the run that had scored 0% after ten rounds scored 66% once its five wrong paragraphs were replaced.</li></ul><p>Text that is wrong is not thereby more human.</p></div>
<div class="v-tuned"><p>What is surprising is what the check did to the score. Rolling back a paragraph puts it close to plain wording and thus we thought that the check would have cost something. It never did.</p><ul><li>The run with no wrong paragraphs managed to keep its 89%, another run managed to keep its 81%.</li><li>Two others managed to score from 74% to 80% and from 96% to 97%.</li><li>The run which has managed to score 0% after ten rounds managed to score 66% after its five wrong paragraphs were replaced.</li></ul><p>Wrong paragraphs do not make it more human.</p></div>
<div class="v-prompt"><p>Here is the surprise: what does the check do to the score? Rolling a paragraph back puts it closer to the plain wording, so we expected the check to cost us something. It never did.</p><ul><li>The run with no wrong paragraphs kept its 89%, and another stayed at 81%.</li><li>Two others went from 74% to 80% and from 96% to 97%.</li><li>And the run that had scored 0% after ten rounds scored 66% once its five wrong paragraphs were replaced.</li></ul><p>Text that is wrong is not thereby more human.</p></div>


<figure class="chart " role="group" aria-label="Chart of GPTZero human scores before and after the check for five runs">
<figcaption><strong>The check never lowered a score, and rescued one run</strong><span>GPTZero human score of the same run after ten rounds, before and after the check replaced its wrong paragraphs.</span></figcaption>
<ul class="legend"><li><i style="background:#b9b8b3"></i>Ten rounds, before the check</li><li><i style="background:#2a78d6"></i>After the check</li></ul>
<svg viewBox="0 0 640 216" role="img" aria-label="Chart of GPTZero human scores before and after the check for five runs">
<line class="grid" x1="110.0" y1="0" x2="110.0" y2="188"/><text class="s" x="110.0" y="206" text-anchor="middle">0%</text>
<line class="dash" x1="228.5" y1="0" x2="228.5" y2="188"/><text class="s" x="228.5" y="206" text-anchor="middle">25%</text>
<line class="dash" x1="347.0" y1="0" x2="347.0" y2="188"/><text class="s" x="347.0" y="206" text-anchor="middle">50%</text>
<line class="dash" x1="465.5" y1="0" x2="465.5" y2="188"/><text class="s" x="465.5" y="206" text-anchor="middle">75%</text>
<line class="grid" x1="584.0" y1="0" x2="584.0" y2="188"/><text class="s" x="584.0" y="206" text-anchor="middle">100%</text>
<rect x="347.0" y="0" width="237.0" height="188" fill="#2a78d6" opacity=".045"/>
<text class="s" x="465.5" y="11" text-anchor="middle">rated human</text>
<text class="g" x="0" y="41.0">The five runs</text>
<text class="s" x="96" y="69.0" text-anchor="end">Run 1</text>
<circle cx="531.9" cy="65.0" r="5.5" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle cx="531.9" cy="65.0" r="6.5" fill="#2a78d6" stroke="#fff" stroke-width="2"/><text class="v" x="544.9" y="69.5">89%</text><rect class="hit" x="110" y="52" width="474" height="26" tabindex="0" data-tip="89% → 89% human|The five runs, run 1"/>
<text class="s" x="96" y="95.0" text-anchor="end">Run 2</text>
<line x1="460.8" y1="91.0" x2="489.2" y2="91.0" stroke="#2a78d6" stroke-opacity=".3" stroke-width="5" stroke-linecap="round"/>
<circle cx="460.8" cy="91.0" r="5.5" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle cx="489.2" cy="91.0" r="6.5" fill="#2a78d6" stroke="#fff" stroke-width="2"/><text class="v" x="502.2" y="95.5">80%</text><rect class="hit" x="110" y="78" width="474" height="26" tabindex="0" data-tip="74% → 80% human|The five runs, run 2"/>
<text class="s" x="96" y="121.0" text-anchor="end">Run 3</text>
<line x1="110.0" y1="117.0" x2="422.8" y2="117.0" stroke="#2a78d6" stroke-opacity=".3" stroke-width="5" stroke-linecap="round"/>
<circle cx="110.0" cy="117.0" r="5.5" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle cx="422.8" cy="117.0" r="6.5" fill="#2a78d6" stroke="#fff" stroke-width="2"/><text class="v" x="435.8" y="121.5">66%</text><rect class="hit" x="110" y="104" width="474" height="26" tabindex="0" data-tip="0% → 66% human|The five runs, run 3"/>
<text class="s" x="96" y="147.0" text-anchor="end">Run 4</text>
<circle cx="493.9" cy="143.0" r="5.5" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle cx="493.9" cy="143.0" r="6.5" fill="#2a78d6" stroke="#fff" stroke-width="2"/><text class="v" x="506.9" y="147.5">81%</text><rect class="hit" x="110" y="130" width="474" height="26" tabindex="0" data-tip="81% → 81% human|The five runs, run 4"/>
<text class="s" x="96" y="173.0" text-anchor="end">Run 5</text>
<line x1="565.0" y1="169.0" x2="569.8" y2="169.0" stroke="#2a78d6" stroke-opacity=".3" stroke-width="5" stroke-linecap="round"/>
<circle cx="565.0" cy="169.0" r="5.5" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle cx="569.8" cy="169.0" r="6.5" fill="#2a78d6" stroke="#fff" stroke-width="2"/><text class="v" x="582.8" y="173.5">97%</text><rect class="hit" x="110" y="156" width="474" height="26" tabindex="0" data-tip="96% → 97% human|The five runs, run 5"/>
</svg>
</figure>



## The three techniques compared

<p class="v-plain">The <a href="/I-Did-Not-Write-This-Post/">first post</a> tried a much simpler technique: the author's old posts in the prompt of a chat model, and no training. It matched the habits of the author well, and it was scored 100% AI. The two techniques can now be set side by side.</p>
<p class="v-tuned">The <a href="/I-Did-Not-Write-This-Post/">first post</a> tried a much simpler technique; the authors previous posts in the prompt of the chat model and no training. This technique was able to emulate the authors habits quite well and received a score of 100% AI. Let us compare the two techniques.</p>
<p class="v-prompt">The <a href="/I-Did-Not-Write-This-Post/">first post</a> tried a much simpler technique: the author's old posts in the prompt of a chat model, and no training at all. It matched the habits of the author really well, and it was scored 100% AI. Now we can finally set the two techniques side by side.</p>


**The three versions side by side**

| | Plain AI | Posts in the prompt | Trained model, whole pipeline |
|---|---|---|---|
| What it needs | Nothing | My old posts, pasted into the prompt | My old writing, one training run, a large GPU |
| Time for one paragraph | Seconds | Seconds | About a minute |
| Words kept from the plain version | 100% | 94% | 64% |
| "we" per 1,000 words (mine: 29.5) | 5.1 | 20.7 to 28.4 | 21.8 |
| Common-word distance (mine: 11.0) | 27.8 | 11.6 to 13.9 | 10.8 |
| GPTZero human score | 0% | 0%, all three models | 83% on average, five runs |
| Facts | The reference | Every number kept; small asides added | Checked against the plain version; still needs a read |



<figure class="chart " role="group" aria-label="Bar chart of the share of plain words kept by each technique">
<figcaption><strong>The prompt decorates the text; the rounds rewrite it</strong><span>How much of the plain wording each technique leaves in place, on the twelve test paragraphs. The first three rows were all scored 100% AI.</span></figcaption>

<svg viewBox="0 0 640 226" role="img" aria-label="Bar chart of the share of plain words kept by each technique">
<text class="t" x="236" y="31.0" text-anchor="end">Plain AI</text>
<rect class="track" x="250" y="15.0" width="330" height="22" rx="6"/>
<path d="M250,15.0 h324.0 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-324.0 z" fill="#2a78d6" tabindex="0" data-tip="100 % of the plain words kept|Plain AI — no rewriting"/>
<text class="v" x="589.0" y="31.0">100</text>
<text class="t" x="236" y="75.0" text-anchor="end">Posts in the prompt (three models)</text>
<rect class="track" x="250" y="59.0" width="330" height="22" rx="6"/>
<path d="M250,59.0 h304.2 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-304.2 z" fill="#2a78d6" tabindex="0" data-tip="94 % of the plain words kept|Posts in the prompt (three models) — Qwen 4 Max 94%, Claude Sonnet 5.5 94%, GPT-5.6 Luna 94%"/>
<text class="v" x="569.2" y="75.0">94</text>
<text class="t" x="236" y="119.0" text-anchor="end">Trained model, one round</text>
<rect class="track" x="250" y="103.0" width="330" height="22" rx="6"/>
<path d="M250,103.0 h248.1 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-248.1 z" fill="#2a78d6" tabindex="0" data-tip="77 % of the plain words kept|Trained model, one round"/>
<text class="v" x="513.1" y="119.0">77</text>
<text class="t" x="236" y="163.0" text-anchor="end">Trained model, ten rounds</text>
<rect class="track" x="250" y="147.0" width="330" height="22" rx="6"/>
<path d="M250,147.0 h201.9 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-201.9 z" fill="#2a78d6" tabindex="0" data-tip="63 % of the plain words kept|Trained model, ten rounds"/>
<text class="v" x="466.9" y="163.0">63</text>
<text class="t" x="236" y="207.0" text-anchor="end">Ten rounds, after the check</text>
<rect class="track" x="250" y="191.0" width="330" height="22" rx="6"/>
<path d="M250,191.0 h205.2 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-205.2 z" fill="#2a78d6" tabindex="0" data-tip="64 % of the plain words kept|Ten rounds, after the check"/>
<text class="v" x="470.2" y="207.0">64</text>
</svg>
</figure>

| Twelve test paragraphs | Words kept from the plain version | GPTZero human score | Numbers intact |
|---|---|---|---|
| Qwen 4 Max, posts in prompt | 0.943 | 0% | 12 of 12 |
| Claude Sonnet 5.5, posts in prompt | 0.941 | 0% | 12 of 12 |
| GPT-5.6 Luna, posts in prompt | 0.936 | 0% | 12 of 12 |
| Trained model, ten rounds and the check (five runs) | 0.642 | 83% on average | 12 of 12, enforced by the guards |


<p class="v-plain">The simple technique has two real advantages. It takes seconds and costs a few cents, where the pipeline takes minutes on a large GPU. And because it changes so little, it breaks very little: all three models kept every number in all twelve paragraphs, with no guards at all. So the two techniques answer different questions. To make a text read like the author to a person, the prompt is nearly enough. To make it read to a detector as written by a person, it does nothing.</p>
<p class="v-tuned">The simple technique has two real advantages. It takes seconds and costs a few cents where the pipeline takes minutes on a large GPU. And because it changes so little it breaks very little - all three models kept every number in all twelve paragraphs with no guards at all. So the two techniques answer different questions. To make a text read like the author to a person the prompt is nearly enough. To make it read to a detector as written by a person it does nothing.</p>
<p class="v-prompt">The simple technique has two real advantages. It takes seconds and costs a few cents, whereas the pipeline takes minutes on a large GPU. And because it changes so little, it breaks very little: all three models kept every number in all twelve paragraphs, with no guards at all. So the two techniques answer different questions. If you want a text to read like the author to a person, the prompt is nearly enough. If you want it to read to a detector as written by a person, it does nothing.</p>


<div class="pipe-example">
<div><b>Plain AI</b>Text produced by chat models has a recognisable voice. The sentences are balanced, the vocabulary is polished, and nothing is ever slightly wrong. Readers notice this, and so do AI detectors. The question behind this experiment was simple: can a model learn the voice of one specific person, given only a modest amount of that person's writing?</div>
<div class="good"><b>In my voice · trained model, ten rounds and the check</b>The text from the Chat models has a recognisable voice. The text is well balanced, the vocabulary is polished and nothing is ever a little bit wrong. Readers can tell and so can AI detectors. The question which I am trying to answer through this experiment is simple; Can a model learn the voice of a particular person just by observing some text written by that person?</div>
<div class="bad"><b>Posts in the prompt · Claude Sonnet 5.5, no training</b>Text produced by chat models has a recognisable voice. The sentences are balanced, the vocabulary is polished, and nothing is ever slightly wrong. Readers notice this and so do AI detectors. The question behind this experiment was simple: can a model learn the voice of one specific person, given only a modest amount of that person's writing?</div>
</div>

*The same paragraph three ways. It is the opening of the section "Why bother" in the first post.*



| On 50 held-back paragraphs, per 1,000 words | Bland paraphrase | Trained model | Qwen 4 Max, posts in prompt | Claude Sonnet 5.5, posts in prompt | GPT-5.6 Luna, posts in prompt | What I really wrote |
|---|---|---|---|---|---|---|
| "we" | 5.1 | 21.8 | 28.4 | 25.5 | 20.7 | 29.5 |
| "I" | 0.4 | 0.8 | 1.9 | 1.1 | 0.7 | 2.6 |
| Contractions | 0.4 | 1.5 | 1.5 | 3.0 | 0.4 | 3.4 |
| Exclamation marks | 0.0 | 0.4 | 3.0 | 1.9 | 0.0 | 0.7 |
| Sentences of 6 words or fewer | 5% | 11% | 4% | 6% | 4% | 6% |
| Common-word profile, distance from my other writing | 27.8 | 10.8 | 12.8 | 11.6 | 13.9 | 11.0 |
| Words shared with the real paragraph | 0.600 | 0.634 | 0.716 | 0.728 | 0.695 | 1.000 |



## What this does not show

<div class="v-plain"><p><strong>The numbers are small.</strong> There are five runs of one text of twelve paragraphs, on one detector. The scores before the check range from 0% to 96%, so one more run could move any of the averages. The single rewrite was scanned only once.</p></div>
<div class="v-tuned"><p><strong>The numbers are small.</strong> Five runs of one text of twelve paragraphs, on one detector. The scores before the check varies between 0% and 96% hence one more run can influence the average in any way. The rewrite was scanned only once.</p></div>
<div class="v-prompt"><p><strong>Before we conclude, a word of caution - the numbers are small.</strong> There are five runs of one text of twelve paragraphs, on one detector. The scores before the check range from 0% to 96%, so one more run could move any of the averages. The single rewrite was scanned only once.</p></div>

<div class="v-plain"><p><strong>The judge is a model.</strong> None wrong means none that it could find, and 32 paragraphs of 60 lost some small detail on the way. A person who knows what the text should say still has to read it. The pipeline makes that read short. It does not replace it.</p></div>
<div class="v-tuned"><p><strong>Judge is a model.</strong> None wrong means none that it could find and 32 paragraphs of 60 lost some small detail on the way. A person who knows what the text should say still has to read it. The pipeline makes that read short. It does not replace it.</p></div>
<div class="v-prompt"><p><strong>The judge is a model too.</strong> None wrong means none that it could find, and 32 paragraphs of 60 lost some small detail on the way. A person who knows what the text should say still has to read it. The pipeline makes that read short. It does not replace it.</p></div>

<div class="v-plain"><p><strong>And none of the papers borrowed from here tested this setting.</strong> <a href="https://arxiv.org/abs/2606.00392">DEPO</a> was measured against five open detectors and <a href="https://arxiv.org/abs/2505.15337">CoPA</a> against eight, on texts from standard detection benchmarks, and neither used GPTZero. Two of their ideas are used here in a simpler form, and two papers are not used at all.</p></div>
<div class="v-tuned"><p><strong>And none of the papers which were borrowed from here tested this setting.</strong> <a href="https://arxiv.org/abs/2606.00392">DEPO</a> was tested against five open detectors and <a href="https://arxiv.org/abs/2505.15337">CoPA</a> against eight on texts from standard detection benchmarks and neither used GPTZero. Two of their ideas are used here in a simpler form and two papers are not used at all.</p></div>
<div class="v-prompt"><p><strong>And none of the papers borrowed from here tested this setting.</strong> <a href="https://arxiv.org/abs/2606.00392">DEPO</a> was measured against five open detectors and <a href="https://arxiv.org/abs/2505.15337">CoPA</a> against eight, on texts from standard detection benchmarks, and neither used GPTZero. Two of their ideas are used here in a simpler form, and two papers are not used at all.</p></div>


| Paper | Its idea | In this pipeline |
|---|---|---|
| [Xu et al., Base Models Look Human To AI Detectors](https://arxiv.org/abs/2605.19516) (2026) | A base model with an adapter, run again and again on its own output | Used as it is, with the adapter tuned on my own writing |
| [Cheng et al., Adversarial Paraphrasing](https://arxiv.org/abs/2506.07001) (2025) | At every step of the writing, a detector picks the least machine-like next word | The idea only: the base model's surprise stands in for the detector |
| [Wang et al., DEPO](https://arxiv.org/abs/2606.00392) (2026) | The rewriter is trained to keep its rewrites, on average, above a fixed similarity to the original | The idea only: a judge reads each rewrite against the original afterwards, and nothing is trained |
| Factual error correction with minimal edits ([LIFE](https://arxiv.org/abs/2312.07049), [GenAudit](https://arxiv.org/abs/2402.12566)) | Find the error against the source and change as few words as possible | The patch step, through a prompt |
| [CoPA](https://arxiv.org/abs/2505.15337) (2025) | Push each word away from what a chat model would write | Not used |
| [StealthRL](https://arxiv.org/abs/2602.08934) (2026) | Train the rewriter against detectors with reinforcement learning | Not used |



## Running it on exo

<p class="v-plain">The adapter needs a base model of 28 GB underneath it. To serve it from exo on a Mac, the two were folded into one model and converted to MLX at 8 bits per weight, which gives 16 GB. That copy is published as <a href="https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b-mlx"><code>cloudmark/cloudmark-voice-qwen3-14b-mlx</code></a>.</p>
<p class="v-tuned">This adapter will expect the 28GB model under the hood. I wanted to serve from exo on my Mac so I have fused these two models together into one model converting to MLX at 8 bits per weight - results in 16 GB. It is available on <a href="https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b-mlx"><code>cloudmark/cloudmark-voice-qwen3-14b-mlx</code></a>.</p>
<p class="v-prompt">Let us now talk about serving. The adapter needs a base model of 28 GB underneath it. To serve it from exo on a Mac, I folded the two into one model and converted it to MLX at 8 bits per weight, which gives 16 GB. That copy is published as <a href="https://huggingface.co/cloudmark/cloudmark-voice-qwen3-14b-mlx"><code>cloudmark/cloudmark-voice-qwen3-14b-mlx</code></a>.</p>


```python
# 1. fold the adapter into the base model (28 GB, 16-bit floats)
base = AutoModelForCausalLM.from_pretrained('Qwen/Qwen3-14B-Base', dtype=torch.float16)
model = PeftModel.from_pretrained(base, 'voice-adapter/epoch-1').merge_and_unload()
model.save_pretrained('merged')
AutoTokenizer.from_pretrained('Qwen/Qwen3-14B-Base').save_pretrained('merged')
```

```bash
# 2. convert to MLX at 8 bits per weight (16 GB) and publish
python -m mlx_lm convert --hf-path merged --mlx-path voice-mlx-8bit -q --q-bits 8
hf upload cloudmark/cloudmark-voice-qwen3-14b-mlx ./voice-mlx-8bit . --repo-type model
```


<p class="v-plain">exo keeps a list of the models it knows. A model that is not on the list has to be added by its Hugging Face name first, and then exo is asked to load it. Two calls to exo do this.</p>
<p class="v-tuned">exo knows which models it knows. If the model is not one of the models that exo knows we will add the model to the list of known models (provide the model Hugging Face model name) and then we will ask exo to load it. Two calls to exo will do that.</p>
<p class="v-prompt">exo keeps a list of the models it knows. A model that is not on the list has to be added by its Hugging Face name first, and then we ask exo to load it. Two calls to exo do this.</p>


```bash
# 1. tell exo about the model
curl -X POST http://localhost:52415/models/add -H 'Content-Type: application/json' \
  -d '{"model_id": "cloudmark/cloudmark-voice-qwen3-14b-mlx"}'

# 2. ask exo to load it
curl -X POST http://localhost:52415/place_instance -H 'Content-Type: application/json' \
  -d '{"model_id": "cloudmark/cloudmark-voice-qwen3-14b-mlx"}'
```


<p class="v-plain">The first attempt to load it failed with the error below. The setting it names, <code>rope_theta</code>, is a single number that tells the model how to mark the position of each word in the text. For this model the value is 1,000,000.</p>
<p class="v-tuned">So the first time we try to load it the model fails with the following error. So what the error refers to is a setting called <code>rope_theta</code> which is a single number which tells the model how to mark the position of each word in the text. For this model the value is 1,000,000.</p>
<p class="v-prompt">Our first attempt to load the model failed with the error below. The setting it complains about, <code>rope_theta</code>, is just a single number which tells the model how to mark the position of each word in the text (for this model the value is 1,000,000).</p>


```text
RunnerFailed: ModelArgs.__init__() missing 1 required positional argument: 'rope_theta'
```


<p class="v-plain">The number was in the configuration file of the model, but not where exo looked for it. The library that saved the merged model writes it inside a group called <code>rope_parameters</code>. The loader in exo reads it from the top level of the file, found nothing there, and stopped. The fix was to write the same value in both places. That is one extra line in <code>config.json</code>, in the published copy and in the copy exo had already downloaded.</p>
<p class="v-tuned">The number was in the config of the model but not in the place that exo looks for it. The library that saved the merged model writes it inside a group called <code>rope_parameters</code>. The loader in exo looks for it at the top level of the file, finds nothing there and stops. We fixed it by writing the same value in both places. One extra line in <code>config.json</code> both in the published copy and in the copy exo has already downloaded.</p>
<p class="v-prompt">So the number was in the configuration file of the model, just not where exo expected to find it. The library which saved the merged model writes it inside a group called <code>rope_parameters</code> whilst the loader in exo reads it from the top level of the file, finds nothing there and gives up. The fix is simple - write the same value in both places. That is one extra line in <code>config.json</code>, in the published copy and also in the copy which exo had already downloaded.</p>


```json
"rope_parameters": { "rope_theta": 1000000, "rope_type": "default" },
"rope_theta": 1000000,
```

*The first line is what the file already had. The second line is the one that was added.*


<p class="v-plain">One more thing is different from an ordinary chat model. A base model has no chat format, so sending it a chat message does nothing useful. It has to be called through the raw completion endpoint, with the source and target tags written out by hand, exactly as they were in training.</p>
<p class="v-tuned">One thing which differs from a normal chat model is that a base model has no chat format. If we send a chat message to a base model then the model doesn’t do anything useful. We need to call the model by using the raw completion endpoint. We need to include the source and target tags in the input exactly as they are in the training as shown below:</p>
<p class="v-prompt">There is one more thing which is different from an ordinary chat model. A base model has no chat format and hence sending it a chat message does nothing useful. What we need to do is call it through the raw completion endpoint and write out the source and target tags by hand, exactly as they were used in training.</p>


```bash
curl http://localhost:52415/ollama/api/generate -H 'Content-Type: application/json' -d '{
  "model": "cloudmark/cloudmark-voice-qwen3-14b-mlx",
  "raw": true, "stream": false,
  "prompt": "<source_text>\nKubernetes treats applications running within pods as black boxes, lacking visibility into their internal operations.\n</source_text>\n\n<target_text>\n",
  "options": { "temperature": 1.0, "top_p": 0.95, "num_predict": 120, "stop": ["</target_text>"] }
}'
```

```text
Kubernetes treat the application running inside pods as black boxes; they do not have any
insight as to what is happening inside these applications.
```



## Closing

<p class="v-plain">A small model can learn to sound like one person from about 80,000 words of their writing. Sounding like them is not enough to be taken for them. Rewriting ten times over is enough, some of the time, and it breaks the facts on the way. With guards during the rewriting and a check afterwards, the same text was rated human in five runs out of five, with nothing left that the check could call wrong.</p>
<p class="v-tuned">With around 80,000 words of their writing a small model can be trained which can sound like one person. Sounding like them is not enough to be taken for them. Rewriting ten times over is enough, some of the time and it breaks the facts on the way. If there are guards during the rewriting and a check after the same text was judged human in five out of five attempts and nothing was left that the check could label as wrong.</p>
<p class="v-prompt">A small model can learn to sound like one person from about 80,000 words of their writing. Sounding like them, however, is not enough to be taken for them. Rewriting ten times over is enough, some of the time, but it breaks the facts on the way! With guards during the rewriting and a check afterwards, the same text was rated human in five runs out of five, and there was nothing left which the check could call wrong.</p>


**In short**

- One rewrite by the trained model still scores 100% AI. Ten rewrites in a row score anywhere from 0% to 96% human.
- Rewriting ten times breaks facts: it reverses meanings, invents details and drops words.
- Guards on every round and a check at the end remove the wrong paragraphs. With them, five runs out of five were rated human, 83% on average.
- The check never lowered a score.
- Posts in the prompt is cheap and sounds like me, and scores 0% human. The trained model with the pipeline is slow and scores 83%.
- A person still has to read the result.



## References

1. [Xu et al., Base Models Look Human To AI Detectors, 2026](https://arxiv.org/abs/2605.19516)
2. [Cheng et al., Adversarial Paraphrasing: A Universal Attack for Humanizing AI-Generated Text, 2025](https://arxiv.org/abs/2506.07001)
3. [Wang, Shen, Bu and Zou, Detector-Evasive LLM Paraphrasing via Constrained Policy Optimization (DEPO), 2026](https://arxiv.org/abs/2606.00392)
4. [Improving Factual Error Correction by Learning to Inject Factual Errors (LIFE), 2023](https://arxiv.org/abs/2312.07049)
5. [GenAudit, 2024](https://arxiv.org/abs/2402.12566)
6. [Your Language Model Can Secretly Write Like Humans: Contrastive Paraphrase Attacks on LLM-Generated Text Detectors (CoPA), 2025](https://arxiv.org/abs/2505.15337)
7. [Ranganath and Ramesh, StealthRL, 2026](https://arxiv.org/abs/2602.08934)
8. [The code: cloudmark/in-my-voice](https://github.com/cloudmark/in-my-voice)


As always, stay safe, keep hacking!


*This was the last of three. Start again at [I Didn't Write This Post](/I-Did-Not-Write-This-Post/).*

<script>
  (function () {
    var prose = document.querySelector('.prose'), buttons = document.querySelectorAll('.voice-switch button');
    function show(voice) {
      prose.setAttribute('data-voice', voice);
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.voice === voice)); });
    }
    buttons.forEach(function (b) { b.addEventListener('click', function () { show(b.dataset.voice); }); });
    show('tuned');
  })();
</script>

<script>
  (function () {
    var tip = document.createElement('div'); tip.className = 'chart-tip'; tip.setAttribute('role', 'status');
    var value = document.createElement('b'), label = document.createElement('span'); tip.appendChild(value); tip.appendChild(label);
    document.body.appendChild(tip);
    function show(el, x, y) {
      var parts = el.getAttribute('data-tip').split('|');
      value.textContent = parts[0]; label.textContent = parts[1] || '';
      tip.style.opacity = 1; tip.style.transform = 'none';
      var w = tip.offsetWidth, left = Math.min(Math.max(8, x + 14), window.innerWidth - w - 8);
      tip.style.left = left + 'px'; tip.style.top = Math.max(8, y - tip.offsetHeight - 12) + 'px';
    }
    function hide() { tip.style.opacity = 0; tip.style.transform = ''; }
    document.querySelectorAll('.chart [data-tip]').forEach(function (el) {
      el.addEventListener('pointermove', function (e) { show(el, e.clientX, e.clientY); });
      el.addEventListener('pointerleave', hide);
      el.addEventListener('focus', function () { var r = el.getBoundingClientRect(); show(el, r.left + r.width / 2, r.top); });
      el.addEventListener('blur', hide);
    });
  })();
</script>
