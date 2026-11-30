---
layout: post
title: "I Didn't Write This Post"
date: 2026-11-27 08:10:00 +0100
tags: [fine-tuning]
theme: ml
summary: "Give a chat model 22 of my old posts and it rewrites plain text close to my voice, for cents. A detector still calls it all AI, and the unchanged words show why."
cover: /images/covers/2026-11-27-i-did-not-write-this-post.jpg
cover_alt: "Illustration: A person relaxing in an armchair while a paper cut-out double of them types on a typewriter that is fed by stacks of their old letters."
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

<p class="v-plain">This post was written with AI. A chat model produced a plain version of every paragraph, and then a second, much smaller model rewrote each paragraph so that it sounds like the author. That second model was trained on things the author wrote years ago. The switch at the top of the page changes the whole text between the versions, so each can be read in full.</p>
<p class="v-tuned">This post was written with AI. I first got a chat model to output a plain version of each paragraph, and then got another - much smaller - model to rewrite each paragraph to sound like me. The second model was trained on things I wrote years ago. The switch at the top of the page swaps the whole text between the versions, allowing you to read each fully.</p>
<p class="v-prompt">This post was written with AI. A chat model produced a plain version of every paragraph, and then a second, much smaller model rewrote each paragraph so that it sounds like the author (that's me!). That second model was trained on things the author wrote years ago. The switch at the top of the page changes the whole text between the versions, so each can be read in full.</p>

<p class="v-plain">This is the first of three posts. This one sets out the idea and tries the simplest technique, which needs no training at all. The <a href="/80000-Words-Of-Me/">second post</a> trains a small model on the author's writing and measures how close it gets. The <a href="/The-Detector-Was-Not-Impressed/">third post</a> puts both in front of an AI detector, and builds the pipeline that was needed to keep the facts straight.</p>
<p class="v-tuned">This is the first of three posts. In this one I will try out the simplest technique, which requires no training at all. In the <a href="/80000-Words-Of-Me/">second post</a> I will train a small model on my own writing and measure how close it gets. In the <a href="/The-Detector-Was-Not-Impressed/">third post</a> I will put both in front of an AI detector and I will build the pipeline that I needed to keep the facts straight.</p>
<p class="v-prompt">This is the first of three posts. In this one I will set out the idea and try the simplest technique, which needs no training at all. In the <a href="/80000-Words-Of-Me/">second post</a> we will train a small model on the author's writing and measure how close it gets. In the <a href="/The-Detector-Was-Not-Impressed/">third post</a> we will put both in front of an AI detector, and I will show you the pipeline we needed to keep the facts straight.</p>


*This is part 1 of three.*

1. **I Didn't Write This Post**: the idea, and the easy way (this post)
2. [80,000 Words of Me](/80000-Words-Of-Me/): training a model on my own writing
3. [The Detector Was Not Impressed](/The-Detector-Was-Not-Impressed/): the detector and the pipeline

*The code for all three posts is on GitHub: [cloudmark/in-my-voice](https://github.com/cloudmark/in-my-voice).*



## Three techniques

<p class="v-plain">These three posts compare three ways of producing text in the voice of one person. Each one sits behind a position of the switch at the top, so the same paragraph can be read all three ways.</p>
<p class="v-tuned">These three posts compare the three methods of producing text in the voice of one person. Each of the three methods is situated behind one position of the switch at the top and thus we can read the same paragraph through all three.</p>
<p class="v-prompt">These three posts compare three ways of producing text in the voice of one person. Each one sits behind a position of the switch at the top, so the same paragraph can be read all three ways. Pretty neat huh?!</p>

<p class="v-plain"><strong>Plain AI.</strong> A chat model writes the text, with no attempt at a voice. This is the starting point, and it is what the other two are measured against. Every paragraph of all three posts began this way.</p>
<p class="v-tuned"><strong>Plain AI.</strong> A chat model will write the text, no attempt at a voice. This is where it starts, and this is what the other two are measured against. Every paragraph of all three posts started this way.</p>
<p class="v-prompt"><strong>Plain AI.</strong> A chat model writes the text, with no attempt at a voice. This is our starting point, and it is what the other two are measured against. Every paragraph of all three posts began this way.</p>

<p class="v-plain"><strong>Posts in the prompt.</strong> The same kind of chat model is first shown 22 of the author's old posts, about 24,000 words, in its system prompt. It is then asked to rewrite each plain paragraph in that voice while keeping every fact. Nothing is trained, and it takes seconds.</p>
<p class="v-tuned"><strong>Posts in the prompt.</strong> First we show 22 of the author's old posts, about 24,000 words, in the model's system prompt. We ask the same kind of chat model to rewrite each plain paragraph in that voice while keeping every fact. Nothing is trained, and it takes seconds.</p>
<p class="v-prompt"><strong>Posts in the prompt.</strong> The same kind of chat model is first shown 22 of the author's old posts - about 24,000 words - in its system prompt. It is then asked to rewrite each plain paragraph in that voice whilst keeping every fact. Nothing is trained and it takes seconds.</p>

<p class="v-plain"><strong>In my voice.</strong> A small base model is trained on pairs of text, so that it turns a bland paragraph into one the author might have written. It then rewrites each plain paragraph ten times over, with guards on every round and a check against the plain version at the end. This is the technique that most of these three posts are about.</p>
<p class="v-tuned"><strong>In my voice.</strong> A small base model is trained on text pairs, so that it can turn a bland paragraph into something the author might have written. Once trained it rewrites each plain paragraph ten times (with guards on each round and checks against the plain version at the end). This is the technique that most of these three posts are about.</p>
<p class="v-prompt"><strong>In my voice.</strong> A small base model is trained on pairs of text, so that it turns a bland paragraph into one the author might have written. It then rewrites each plain paragraph ten times over, with guards on every round and a check against the plain version at the end. This is the technique that most of these three posts are about.</p>

<p class="v-plain">This post covers the second technique, because it is the easiest one to try. The <a href="/80000-Words-Of-Me/">second post</a> covers the training behind the third technique. The <a href="/The-Detector-Was-Not-Impressed/">third post</a> covers the detector, the pipeline around the trained model, and the comparison between all three.</p>
<p class="v-tuned">In this post we will cover the second technique, this one is the easiest to attempt. The <a href="/80000-Words-Of-Me/">second post</a> will discuss the training required for the third technique. Finally, in the <a href="/The-Detector-Was-Not-Impressed/">third post</a> we will cover the detector, the pipeline around the trained model and a comparison of all three.</p>
<p class="v-prompt">In this post we will cover the second technique, because it is the easiest one to try. The <a href="/80000-Words-Of-Me/">second post</a> covers the training behind the third technique. The <a href="/The-Detector-Was-Not-Impressed/">third post</a> covers the detector, the pipeline around the trained model, and the comparison between all three.</p>


## Why bother

<p class="v-plain">Text produced by chat models has a recognisable voice. The sentences are balanced, the vocabulary is polished, and nothing is ever slightly wrong. Readers notice this, and so do AI detectors. The question behind this experiment was simple: can a model learn the voice of one specific person, given only a modest amount of that person's writing?</p>
<p class="v-tuned">The text from the Chat models has a recognisable voice. The text is well balanced, the vocabulary is polished and nothing is ever a little bit wrong. Readers can tell and so can AI detectors. The question which I am trying to answer through this experiment is simple; Can a model learn the voice of a particular person just by observing some text written by that person?</p>
<p class="v-prompt">Text produced by chat models has a recognisable voice. The sentences are balanced, the vocabulary is polished, and nothing is ever slightly wrong. Readers notice this and so do AI detectors. The question behind this experiment was simple: can a model learn the voice of one specific person, given only a modest amount of that person's writing?</p>

<p class="v-plain">The first attempts used prompts. A chat model was asked to rewrite a passage so that it read as if a person had written it, with light rewrites, heavy rewrites and a spoken style. Three models were tried, including a 397 billion parameter model running locally. The wording changed but the voice did not, and GPTZero scored every one of these rewrites as 100% AI.</p>
<p class="v-tuned">First attempts - we tried prompts. We asked a chat model to rewrite a passage in such a way that it is as if a person wrote it. We tried out light, heavy and spoken style. We tried out three different models - one of the three was a 397 billion parameter model running locally. The wording changed but the voice did not, and GPTZero scored all these rewrites as 100% AI.</p>
<p class="v-prompt">My first attempts used prompts. I asked a chat model to rewrite a passage so that it read as if a person had written it - light rewrites, heavy rewrites and a spoken style. I tried three models, including a 397 billion parameter model running locally. The wording changed but the voice did not, and GPTZero scored every one of these rewrites as 100% AI. Ouch!</p>


## The easy way: posts in the prompt

<p class="v-plain">The first serious attempt needs no training. A chat model can be given a lot of the author's writing to read before it is asked to do anything. So 22 of the author's old posts, about 24,000 words, were placed in the system prompt. That is the part of a conversation which the model reads first and treats as standing instructions. All of these posts were written before chat models existed, so every word in them is the author's own.</p>
<p class="v-tuned">The first serious attempt needs no training. A chat model can be provided with a lot of the authors writing to read and then it can be asked to do something. So 22 of the authors old posts (about 24,000 words) were provided in the system prompt. System prompt is part of a conversation which the model reads first and treats as standing instructions. All of these posts were written before chat models existed, so every word in them is the authors own.</p>
<p class="v-prompt">The first serious attempt needs no training. A chat model can be given a lot of the author's writing to read before it is asked to do anything. So we took 22 of the author's old posts, about 24,000 words, and placed them in the system prompt. This is the part of a conversation which the model reads first and treats as standing instructions. All of these posts were written before chat models existed, so every word in them is the author's own.</p>

<p class="v-plain">After the posts came one instruction, shown below. The model was then given plain paragraphs and asked to rewrite each one. Three chat models were tried in exactly the same way: Qwen 4 Max, Claude Sonnet 5.5 and GPT-5.6 Luna.</p>
<p class="v-tuned">After the posts came one instruction, presented below. Then the plain paragraphs are given to the model and it is asked to rewrite each of these. Three chat models were attempted in the same manner: Qwen 4 Max, Claude Sonnet 5.5 and GPT-5.6 Luna.</p>
<p class="v-prompt">After the posts came one instruction, shown below. We then gave the model plain paragraphs and asked it to rewrite each one. We tried three chat models in exactly the same way: Qwen 4 Max, Claude Sonnet 5.5 and GPT-5.6 Luna.</p>


```text
Below are blog posts written by one author. Study how this author writes: word choice,
sentence rhythm, how they address the reader, their small habits and imperfections.

You will then be given numbered paragraphs written in a neutral style. Rewrite each one so
that it reads as if this author had written it. Keep every fact, number, name and technical
term exactly. Keep one output paragraph per input paragraph, of similar length.

=== THE AUTHOR'S POSTS ===

(22 posts, about 24,000 words)
```



## Does it sound like me

<p class="v-plain">To judge a voice, two texts are needed that say the same thing: one by the model and one by the author. So 50 paragraphs from the old posts were set aside and left out of the prompt. A chat model wrote a bland version of each of them, with the same facts and none of the style. Each of the three models was then asked to rewrite the bland versions, and the results were compared with what the author had really written.</p>
<p class="v-tuned">To judge a voice we need two text which convey the same information - one authored by the model and the other by the author. 50 paragraphs from the old posts were set aside and excluded from the prompt. Then a chat model was asked to write a bland version of each of them - the same facts but none of the style. Each of the three models was asked to rewrite the bland versions. The results were then compared with what the author had really written.</p>
<p class="v-prompt">To judge a voice we need two texts that say the same thing: one by the model and one by the author. So I set aside 50 paragraphs from the old posts and left them out of the prompt. A chat model wrote a bland version of each of them, with the same facts and none of the style. We then asked each of the three models to rewrite the bland versions and compared the results with what the author had really written.</p>

<p class="v-plain">A voice is partly made of small habits, and habits can be counted. The author says we constantly: 29.5 times in every 1,000 words. The bland versions use it 5.1 times. With the posts in the prompt, the three models use it 28.4, 25.5 and 20.7 times. Two of the models also move towards the author on I, and on contractions, which are short forms such as don't and it's, though not as far. The third, GPT-5.6 Luna, hardly moves on either.</p>
<p class="v-tuned">A voice is partly made of small habits. And habits can be counted. The author says we constantly: 29.5 times in every 1,000 words. The bland versions use it 5.1 times. With the posts in the prompt the three models use it 28.4, 25.5 and 20.7 times. Two of the models also move towards the author on I and on contractions such as don't and it's, though not as far. The third, GPT-5.6 Luna, hardly moves on either.</p>
<p class="v-prompt">A voice is partly made of small habits, and habits can be counted. The author says we constantly: 29.5 times in every 1,000 words. The bland versions use it 5.1 times. With the posts in the prompt, the three models use it 28.4, 25.5 and 20.7 times. Two of the models also move towards the author on I, and on contractions, which are short forms such as don't and it's, though not as far. The third, GPT-5.6 Luna, hardly moves on either.</p>


<figure class="chart " role="group" aria-label="Dot chart of five writing habits in the bland version and in three chat models with the posts in the prompt, against the author&#x27;s own rate">
<figcaption><strong>With my posts in the prompt the models move towards me, and two overdo the exclamation marks</strong><span>Five habits in four versions of the same 50 paragraphs, as a multiple of my own rate. A dot on the line at 1 uses the habit exactly as often as I do. The models all read my posts first; the bland version did not.</span></figcaption>
<ul class="legend"><li><i style="background:#b9b8b3"></i>Bland version</li><li><i style="background:#2a78d6"></i>Qwen 4 Max</li><li><i style="background:#eb6834"></i>Claude Sonnet 5.5</li><li><i style="background:#1baf7a"></i>GPT-5.6 Luna</li></ul>
<svg viewBox="0 0 640 206" role="img" aria-label="Dot chart of five writing habits in the bland version and in three chat models with the posts in the prompt, against the author&#x27;s own rate">
<line class="grid" x1="170.0" y1="20" x2="170.0" y2="178"/><text class="s" x="170.0" y="196" text-anchor="middle">0×</text>
<line class="dash" x1="244.3" y1="20" x2="244.3" y2="178"/><text class="s" x="244.3" y="196" text-anchor="middle">0.5×</text>
<line class="dash" x1="318.7" y1="20" x2="318.7" y2="178"/><text class="s" x="318.7" y="196" text-anchor="middle">1×</text>
<line class="dash" x1="393.0" y1="20" x2="393.0" y2="178"/><text class="s" x="393.0" y="196" text-anchor="middle">1.5×</text>
<line class="dash" x1="467.3" y1="20" x2="467.3" y2="178"/><text class="s" x="467.3" y="196" text-anchor="middle">2×</text>
<line class="dash" x1="541.7" y1="20" x2="541.7" y2="178"/><text class="s" x="541.7" y="196" text-anchor="middle">2.5×</text>
<line class="dash" x1="616.0" y1="20" x2="616.0" y2="178"/><text class="s" x="616.0" y="196" text-anchor="middle">3×</text>
<line x1="318.7" y1="20" x2="318.7" y2="178" stroke="var(--ink)" stroke-width="2"/><text class="v" x="325.7" y="14">my own rate</text>
<text class="t" x="156" y="46.0" text-anchor="end" font-weight="600">&quot;we&quot;</text>
<line x1="195.7" y1="41.0" x2="318.7" y2="41.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="195.7" cy="41.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="195.7" cy="41.0" r="11" tabindex="0" data-tip="0.17× my own rate|“&quot;we&quot;” in bland version — I use it 29.5 times per 1,000 words"/>
<circle cx="313.1" cy="41.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="313.1" cy="41.0" r="11" tabindex="0" data-tip="0.96× my own rate|“&quot;we&quot;” in qwen 4 max — I use it 29.5 times per 1,000 words"/>
<circle cx="298.5" cy="41.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="298.5" cy="41.0" r="11" tabindex="0" data-tip="0.86× my own rate|“&quot;we&quot;” in claude sonnet 5.5 — I use it 29.5 times per 1,000 words"/>
<circle cx="274.3" cy="41.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="274.3" cy="41.0" r="11" tabindex="0" data-tip="0.70× my own rate|“&quot;we&quot;” in gpt-5.6 luna — I use it 29.5 times per 1,000 words"/>
<text class="t" x="156" y="76.0" text-anchor="end" font-weight="600">&quot;I&quot;</text>
<line x1="192.9" y1="71.0" x2="318.7" y2="71.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="192.9" cy="71.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="192.9" cy="71.0" r="11" tabindex="0" data-tip="0.15× my own rate|“&quot;I&quot;” in bland version — I use it 2.6 times per 1,000 words"/>
<circle cx="278.6" cy="71.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="278.6" cy="71.0" r="11" tabindex="0" data-tip="0.73× my own rate|“&quot;I&quot;” in qwen 4 max — I use it 2.6 times per 1,000 words"/>
<circle cx="232.9" cy="71.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="232.9" cy="71.0" r="11" tabindex="0" data-tip="0.42× my own rate|“&quot;I&quot;” in claude sonnet 5.5 — I use it 2.6 times per 1,000 words"/>
<circle cx="210.0" cy="71.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="210.0" cy="71.0" r="11" tabindex="0" data-tip="0.27× my own rate|“&quot;I&quot;” in gpt-5.6 luna — I use it 2.6 times per 1,000 words"/>
<text class="t" x="156" y="106.0" text-anchor="end" font-weight="600">Contractions</text>
<line x1="187.5" y1="101.0" x2="318.7" y2="101.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="187.5" cy="101.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="187.5" cy="101.0" r="11" tabindex="0" data-tip="0.12× my own rate|“Contractions” in bland version — I use it 3.4 times per 1,000 words"/>
<circle cx="235.6" cy="101.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="235.6" cy="101.0" r="11" tabindex="0" data-tip="0.44× my own rate|“Contractions” in qwen 4 max — I use it 3.4 times per 1,000 words"/>
<circle cx="301.2" cy="101.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="301.2" cy="101.0" r="11" tabindex="0" data-tip="0.88× my own rate|“Contractions” in claude sonnet 5.5 — I use it 3.4 times per 1,000 words"/>
<circle cx="187.5" cy="101.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="187.5" cy="101.0" r="11" tabindex="0" data-tip="0.12× my own rate|“Contractions” in gpt-5.6 luna — I use it 3.4 times per 1,000 words"/>
<text class="t" x="156" y="136.0" text-anchor="end" font-weight="600">&quot;so&quot;, &quot;hence&quot;, &quot;thus&quot;</text>
<line x1="202.1" y1="131.0" x2="383.0" y2="131.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="202.1" cy="131.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="202.1" cy="131.0" r="11" tabindex="0" data-tip="0.22× my own rate|“&quot;so&quot;, &quot;hence&quot;, &quot;thus&quot;” in bland version — I use it 3.7 times per 1,000 words"/>
<circle cx="383.0" cy="131.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="383.0" cy="131.0" r="11" tabindex="0" data-tip="1.43× my own rate|“&quot;so&quot;, &quot;hence&quot;, &quot;thus&quot;” in qwen 4 max — I use it 3.7 times per 1,000 words"/>
<circle cx="334.7" cy="131.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="334.7" cy="131.0" r="11" tabindex="0" data-tip="1.11× my own rate|“&quot;so&quot;, &quot;hence&quot;, &quot;thus&quot;” in claude sonnet 5.5 — I use it 3.7 times per 1,000 words"/>
<circle cx="318.7" cy="131.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="318.7" cy="131.0" r="11" tabindex="0" data-tip="1.00× my own rate|“&quot;so&quot;, &quot;hence&quot;, &quot;thus&quot;” in gpt-5.6 luna — I use it 3.7 times per 1,000 words"/>
<text class="t" x="156" y="166.0" text-anchor="end" font-weight="600">Exclamation marks</text>
<line x1="170.0" y1="161.0" x2="616.0" y2="161.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="170.0" cy="161.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="170.0" cy="161.0" r="11" tabindex="0" data-tip="0.00× my own rate|“Exclamation marks” in bland version — I use it 0.7 times per 1,000 words"/>
<text class="s" x="606.0" y="152.0" text-anchor="end">off the scale: 4.3×</text>
<circle cx="616.0" cy="161.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="616.0" cy="161.0" r="11" tabindex="0" data-tip="4.29× my own rate|“Exclamation marks” in qwen 4 max — I use it 0.7 times per 1,000 words"/>
<circle cx="573.5" cy="161.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="573.5" cy="161.0" r="11" tabindex="0" data-tip="2.71× my own rate|“Exclamation marks” in claude sonnet 5.5 — I use it 0.7 times per 1,000 words"/>
<circle cx="170.0" cy="161.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="170.0" cy="161.0" r="11" tabindex="0" data-tip="0.00× my own rate|“Exclamation marks” in gpt-5.6 luna — I use it 0.7 times per 1,000 words"/>
</svg>
</figure>



| On the 50 paragraphs set aside, per 1,000 words | Bland version | Qwen 4 Max | Claude Sonnet 5.5 | GPT-5.6 Luna | What I really wrote |
|---|---|---|---|---|---|
| "we" | 5.1 | 28.4 | 25.5 | 20.7 | 29.5 |
| "I" | 0.4 | 1.9 | 1.1 | 0.7 | 2.6 |
| Contractions | 0.4 | 1.5 | 3.0 | 0.4 | 3.4 |
| "so", "hence", "thus" | 0.8 | 5.3 | 4.1 | 3.7 | 3.7 |
| Exclamation marks | 0.0 | 3.0 | 1.9 | 0.0 | 0.7 |


<p class="v-plain">It is not perfect. Two of the models use exclamation marks three to four times as often as the author does, and they add little asides that the author never wrote. But on the habits a reader would notice, the simple technique works.</p>
<p class="v-tuned">It is not perfect. Two of the models use the exclamation mark three to four times as much as the author does and add little asides which the author never wrote. But on the habits a reader would notice, this simple technique works.</p>
<p class="v-prompt">It is not perfect. Two of the models use exclamation marks three to four times as often as the author does, and they add little asides that the author never wrote. But on the habits a reader would notice, the simple technique works.</p>


## A stricter test: the common words

<p class="v-plain">Counting we and I is a narrow test, because those are habits a model can copy on purpose. A stricter test looks at words nobody thinks about. Every writer uses the small common words, such as the, of, which and so, at rates of their own. Nobody chooses these rates, and they do not depend on the subject, so they work like a fingerprint.</p>
<p class="v-tuned">Counting we and I is a narrow test - we and I are habits which a model can reproduce on purpose. A stricter test includes words which no-one really thinks about. Every writer uses small common words such as the, of, which and so on at their own rates. No one chooses these rates and they do not depend on the subject. They work as a fingerprint.</p>
<p class="v-prompt">Counting we and I is a narrow test, because those are habits a model can pick up on purpose. A stricter test looks at the words nobody thinks about. Every writer uses the small common words - the, of, which, so - at rates of their own. Nobody chooses these rates and they do not depend on the subject, so they work like a fingerprint.</p>

<p class="v-plain">To build the fingerprint, take the old posts and find the 150 words the author uses most often. For each word, work out what share of all the words it takes up. The most common one is the, which is 7.2% of everything the author wrote, and we is 2.3%. The result is a list of 150 shares. The same list can be made for any other text, by counting the same 150 words in it.</p>
<p class="v-tuned">To build the fingerprint, take the old posts and find the 150 words the author uses most often. For each word, work out what share of all the words it takes up. The most common one is the - it’s 7.2% of everything the author wrote and we is 2.3%. The result is a list of 150 shares. The same list can be made for any other text, by counting the same 150 words in it.</p>
<p class="v-prompt">To build the fingerprint we take the old posts and find the 150 words the author uses most often. For each word we work out what share of all the words it takes up. The most common one is the, which is 7.2% of everything the author wrote, and we is 2.3%. What we end up with is a list of 150 shares. The same list can be made for any other text by counting the same 150 words in it.</p>

<p class="v-plain">The chart below shows twelve of the 150 words. For each word, the usual share of the author is set to 1. A dot at 2 means that the text uses the word twice as often as the author usually does, and a dot at 0.5 means half as often.</p>
<p class="v-tuned">The chart below contains twelve of the 150 words. Each word will have the usual share set to 1. A dot at 2 means that the text uses the word twice as much as usual, and a dot at 0.5 means that the text uses the word half as much as usual.</p>
<p class="v-prompt">The chart below shows twelve of the 150 words. For each word the usual share of the author is set to 1. A dot at 2 means the text uses the word twice as often as the author usually does, and a dot at 0.5 means half as often.</p>


<figure class="chart " role="group" aria-label="Dot chart of twelve common words in the bland version and in three chat models with the posts in the prompt, against the author&#x27;s usual rate">
<figcaption><strong>The bland text scatters; with my posts in the prompt the models close in</strong><span>How often each text uses twelve common words, as a multiple of my usual rate. Dots near the line at 1 use the word as I do.</span></figcaption>
<ul class="legend"><li><i style="background:#b9b8b3"></i>Bland version</li><li><i style="background:#2a78d6"></i>Qwen 4 Max</li><li><i style="background:#eb6834"></i>Claude Sonnet 5.5</li><li><i style="background:#1baf7a"></i>GPT-5.6 Luna</li></ul>
<svg viewBox="0 0 640 416" role="img" aria-label="Dot chart of twelve common words in the bland version and in three chat models with the posts in the prompt, against the author&#x27;s usual rate">
<line class="grid" x1="90.0" y1="20" x2="90.0" y2="388"/><text class="s" x="90.0" y="406" text-anchor="middle">0×</text>
<line class="dash" x1="195.2" y1="20" x2="195.2" y2="388"/><text class="s" x="195.2" y="406" text-anchor="middle">0.5×</text>
<line class="dash" x1="300.4" y1="20" x2="300.4" y2="388"/><text class="s" x="300.4" y="406" text-anchor="middle">1×</text>
<line class="dash" x1="405.6" y1="20" x2="405.6" y2="388"/><text class="s" x="405.6" y="406" text-anchor="middle">1.5×</text>
<line class="dash" x1="510.8" y1="20" x2="510.8" y2="388"/><text class="s" x="510.8" y="406" text-anchor="middle">2×</text>
<line class="dash" x1="616.0" y1="20" x2="616.0" y2="388"/><text class="s" x="616.0" y="406" text-anchor="middle">2.5×</text>
<line x1="300.4" y1="20" x2="300.4" y2="388" stroke="var(--ink)" stroke-width="2"/><text class="v" x="307.4" y="14">my usual rate</text>
<text class="t" x="76" y="46.0" text-anchor="end" font-weight="600">the</text>
<line x1="273.0" y1="41.0" x2="300.4" y2="41.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="283.6" cy="41.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="283.6" cy="41.0" r="11" tabindex="0" data-tip="0.92× my usual rate|“the” in bland version — 7.2% of my words"/>
<circle cx="273.0" cy="41.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="273.0" cy="41.0" r="11" tabindex="0" data-tip="0.87× my usual rate|“the” in qwen 4 max — 7.2% of my words"/>
<circle cx="275.2" cy="41.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="275.2" cy="41.0" r="11" tabindex="0" data-tip="0.88× my usual rate|“the” in claude sonnet 5.5 — 7.2% of my words"/>
<circle cx="273.0" cy="41.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="273.0" cy="41.0" r="11" tabindex="0" data-tip="0.87× my usual rate|“the” in gpt-5.6 luna — 7.2% of my words"/>
<text class="t" x="76" y="76.0" text-anchor="end" font-weight="600">to</text>
<line x1="270.9" y1="71.0" x2="321.4" y2="71.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="296.2" cy="71.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="296.2" cy="71.0" r="11" tabindex="0" data-tip="0.98× my usual rate|“to” in bland version — 3.19% of my words"/>
<circle cx="270.9" cy="71.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="270.9" cy="71.0" r="11" tabindex="0" data-tip="0.86× my usual rate|“to” in qwen 4 max — 3.19% of my words"/>
<circle cx="287.8" cy="71.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="287.8" cy="71.0" r="11" tabindex="0" data-tip="0.94× my usual rate|“to” in claude sonnet 5.5 — 3.19% of my words"/>
<circle cx="321.4" cy="71.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="321.4" cy="71.0" r="11" tabindex="0" data-tip="1.10× my usual rate|“to” in gpt-5.6 luna — 3.19% of my words"/>
<text class="t" x="76" y="106.0" text-anchor="end" font-weight="600">is</text>
<line x1="283.6" y1="101.0" x2="315.1" y2="101.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="289.9" cy="101.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="289.9" cy="101.0" r="11" tabindex="0" data-tip="0.95× my usual rate|“is” in bland version — 2.06% of my words"/>
<circle cx="294.1" cy="101.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="294.1" cy="101.0" r="11" tabindex="0" data-tip="0.97× my usual rate|“is” in qwen 4 max — 2.06% of my words"/>
<circle cx="315.1" cy="101.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="315.1" cy="101.0" r="11" tabindex="0" data-tip="1.07× my usual rate|“is” in claude sonnet 5.5 — 2.06% of my words"/>
<circle cx="283.6" cy="101.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="283.6" cy="101.0" r="11" tabindex="0" data-tip="0.92× my usual rate|“is” in gpt-5.6 luna — 2.06% of my words"/>
<text class="t" x="76" y="136.0" text-anchor="end" font-weight="600">we</text>
<line x1="136.3" y1="131.0" x2="348.8" y2="131.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="136.3" cy="131.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="136.3" cy="131.0" r="11" tabindex="0" data-tip="0.22× my usual rate|“we” in bland version — 2.32% of my words"/>
<circle cx="348.8" cy="131.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="348.8" cy="131.0" r="11" tabindex="0" data-tip="1.23× my usual rate|“we” in qwen 4 max — 2.32% of my words"/>
<circle cx="321.4" cy="131.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="321.4" cy="131.0" r="11" tabindex="0" data-tip="1.10× my usual rate|“we” in claude sonnet 5.5 — 2.32% of my words"/>
<circle cx="279.4" cy="131.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="279.4" cy="131.0" r="11" tabindex="0" data-tip="0.90× my usual rate|“we” in gpt-5.6 luna — 2.32% of my words"/>
<text class="t" x="76" y="166.0" text-anchor="end" font-weight="600">in</text>
<line x1="199.4" y1="161.0" x2="300.4" y2="161.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="199.4" cy="161.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="199.4" cy="161.0" r="11" tabindex="0" data-tip="0.52× my usual rate|“in” in bland version — 1.96% of my words"/>
<circle cx="239.4" cy="161.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="239.4" cy="161.0" r="11" tabindex="0" data-tip="0.71× my usual rate|“in” in qwen 4 max — 1.96% of my words"/>
<circle cx="254.1" cy="161.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="254.1" cy="161.0" r="11" tabindex="0" data-tip="0.78× my usual rate|“in” in claude sonnet 5.5 — 1.96% of my words"/>
<circle cx="245.7" cy="161.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="245.7" cy="161.0" r="11" tabindex="0" data-tip="0.74× my usual rate|“in” in gpt-5.6 luna — 1.96% of my words"/>
<text class="t" x="76" y="196.0" text-anchor="end" font-weight="600">will</text>
<line x1="201.5" y1="191.0" x2="300.4" y2="191.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="201.5" cy="191.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="201.5" cy="191.0" r="11" tabindex="0" data-tip="0.53× my usual rate|“will” in bland version — 1.26% of my words"/>
<circle cx="216.2" cy="191.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="216.2" cy="191.0" r="11" tabindex="0" data-tip="0.60× my usual rate|“will” in qwen 4 max — 1.26% of my words"/>
<circle cx="233.1" cy="191.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="233.1" cy="191.0" r="11" tabindex="0" data-tip="0.68× my usual rate|“will” in claude sonnet 5.5 — 1.26% of my words"/>
<circle cx="275.2" cy="191.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="275.2" cy="191.0" r="11" tabindex="0" data-tip="0.88× my usual rate|“will” in gpt-5.6 luna — 1.26% of my words"/>
<text class="t" x="76" y="226.0" text-anchor="end" font-weight="600">which</text>
<line x1="123.7" y1="221.0" x2="428.7" y2="221.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="123.7" cy="221.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="123.7" cy="221.0" r="11" tabindex="0" data-tip="0.16× my usual rate|“which” in bland version — 0.74% of my words"/>
<circle cx="388.8" cy="221.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="388.8" cy="221.0" r="11" tabindex="0" data-tip="1.42× my usual rate|“which” in qwen 4 max — 0.74% of my words"/>
<circle cx="428.7" cy="221.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="428.7" cy="221.0" r="11" tabindex="0" data-tip="1.61× my usual rate|“which” in claude sonnet 5.5 — 0.74% of my words"/>
<circle cx="424.5" cy="221.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="424.5" cy="221.0" r="11" tabindex="0" data-tip="1.59× my usual rate|“which” in gpt-5.6 luna — 0.74% of my words"/>
<text class="t" x="76" y="256.0" text-anchor="end" font-weight="600">be</text>
<line x1="226.8" y1="251.0" x2="424.5" y2="251.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="424.5" cy="251.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="424.5" cy="251.0" r="11" tabindex="0" data-tip="1.59× my usual rate|“be” in bland version — 0.64% of my words"/>
<circle cx="226.8" cy="251.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="226.8" cy="251.0" r="11" tabindex="0" data-tip="0.65× my usual rate|“be” in qwen 4 max — 0.64% of my words"/>
<circle cx="275.2" cy="251.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="275.2" cy="251.0" r="11" tabindex="0" data-tip="0.88× my usual rate|“be” in claude sonnet 5.5 — 0.64% of my words"/>
<circle cx="380.4" cy="251.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="380.4" cy="251.0" r="11" tabindex="0" data-tip="1.38× my usual rate|“be” in gpt-5.6 luna — 0.64% of my words"/>
<text class="t" x="76" y="286.0" text-anchor="end" font-weight="600">have</text>
<line x1="102.6" y1="281.0" x2="300.4" y2="281.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="102.6" cy="281.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="102.6" cy="281.0" r="11" tabindex="0" data-tip="0.06× my usual rate|“have” in bland version — 0.61% of my words"/>
<circle cx="273.0" cy="281.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="273.0" cy="281.0" r="11" tabindex="0" data-tip="0.87× my usual rate|“have” in qwen 4 max — 0.61% of my words"/>
<circle cx="245.7" cy="281.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="245.7" cy="281.0" r="11" tabindex="0" data-tip="0.74× my usual rate|“have” in claude sonnet 5.5 — 0.61% of my words"/>
<circle cx="153.1" cy="281.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="153.1" cy="281.0" r="11" tabindex="0" data-tip="0.30× my usual rate|“have” in gpt-5.6 luna — 0.61% of my words"/>
<text class="t" x="76" y="316.0" text-anchor="end" font-weight="600">our</text>
<line x1="180.5" y1="311.0" x2="350.9" y2="311.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="180.5" cy="311.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="180.5" cy="311.0" r="11" tabindex="0" data-tip="0.43× my usual rate|“our” in bland version — 0.55% of my words"/>
<circle cx="350.9" cy="311.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="350.9" cy="311.0" r="11" tabindex="0" data-tip="1.24× my usual rate|“our” in qwen 4 max — 0.55% of my words"/>
<circle cx="218.3" cy="311.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="218.3" cy="311.0" r="11" tabindex="0" data-tip="0.61× my usual rate|“our” in claude sonnet 5.5 — 0.55% of my words"/>
<circle cx="203.6" cy="311.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="203.6" cy="311.0" r="11" tabindex="0" data-tip="0.54× my usual rate|“our” in gpt-5.6 luna — 0.55% of my words"/>
<text class="t" x="76" y="346.0" text-anchor="end" font-weight="600">from</text>
<line x1="188.9" y1="341.0" x2="300.4" y2="341.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="195.2" cy="341.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="195.2" cy="341.0" r="11" tabindex="0" data-tip="0.50× my usual rate|“from” in bland version — 0.47% of my words"/>
<circle cx="241.5" cy="341.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="241.5" cy="341.0" r="11" tabindex="0" data-tip="0.72× my usual rate|“from” in qwen 4 max — 0.47% of my words"/>
<circle cx="239.4" cy="341.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="239.4" cy="341.0" r="11" tabindex="0" data-tip="0.71× my usual rate|“from” in claude sonnet 5.5 — 0.47% of my words"/>
<circle cx="188.9" cy="341.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="188.9" cy="341.0" r="11" tabindex="0" data-tip="0.47× my usual rate|“from” in gpt-5.6 luna — 0.47% of my words"/>
<text class="t" x="76" y="376.0" text-anchor="end" font-weight="600">it</text>
<line x1="300.4" y1="371.0" x2="607.6" y2="371.0" stroke="var(--line)" stroke-width="2"/>
<circle cx="578.1" cy="371.0" r="6" fill="#b9b8b3" stroke="#fff" stroke-width="2"/><circle class="hit" cx="578.1" cy="371.0" r="11" tabindex="0" data-tip="2.32× my usual rate|“it” in bland version — 0.46% of my words"/>
<circle cx="472.9" cy="371.0" r="6" fill="#2a78d6" stroke="#fff" stroke-width="2"/><circle class="hit" cx="472.9" cy="371.0" r="11" tabindex="0" data-tip="1.82× my usual rate|“it” in qwen 4 max — 0.46% of my words"/>
<circle cx="607.6" cy="371.0" r="6" fill="#eb6834" stroke="#fff" stroke-width="2"/><circle class="hit" cx="607.6" cy="371.0" r="11" tabindex="0" data-tip="2.46× my usual rate|“it” in claude sonnet 5.5 — 0.46% of my words"/>
<circle cx="500.3" cy="371.0" r="6" fill="#1baf7a" stroke="#fff" stroke-width="2"/><circle class="hit" cx="500.3" cy="371.0" r="11" tabindex="0" data-tip="1.95× my usual rate|“it” in gpt-5.6 luna — 0.46% of my words"/>
</svg>
</figure>


<p class="v-plain">The grey dots are the bland versions, and they are scattered. They use we about a fifth as often as the author, which about a sixth as often, and have almost never. The coloured dots are the three models with the posts in the prompt. On we they sit at 1.23, 1.10 and 0.90, next to the line. They are not perfect here either: all three use which about one and a half times as often as the author does.</p>
<p class="v-tuned">The grey dots are the bland versions and they are scattered. These use we about a fifth as often as the author does, which about a sixth as often and have almost never. The coloured dots are the three models with the posts in the prompt. On we they sit at 1.23, 1.10 and 0.90, next to the line. Note that these are not perfect either here: all three use which about one and a half times as often as the author does.</p>
<p class="v-prompt">The grey dots are the bland versions and they are all over the place. They use we about a fifth as often as the author, which about a sixth as often, and have almost never. The coloured dots are the three models with the posts in the prompt. On we they sit at 1.23, 1.10 and 0.90, right next to the line. They are not perfect here either: all three use which about one and a half times as often as the author does.</p>


| Word | Share of my words | My own 50 paragraphs | Bland version | Qwen 4 Max | Claude Sonnet 5.5 | GPT-5.6 Luna |
|---|---|---|---|---|---|---|
| "the" | 7.20% | 0.83× | 0.92× | 0.87× | 0.88× | 0.87× |
| "to" | 3.19% | 0.96× | 0.98× | 0.86× | 0.94× | 1.10× |
| "is" | 2.06% | 0.98× | 0.95× | 0.97× | 1.07× | 0.92× |
| "we" | 2.32% | 1.27× | 0.22× | 1.23× | 1.10× | 0.90× |
| "in" | 1.96% | 0.87× | 0.52× | 0.71× | 0.78× | 0.74× |
| "will" | 1.26% | 1.07× | 0.53× | 0.60× | 0.68× | 0.88× |
| "which" | 0.74% | 1.00× | 0.16× | 1.42× | 1.61× | 1.59× |
| "be" | 0.64% | 1.16× | 1.59× | 0.65× | 0.88× | 1.38× |
| "have" | 0.61% | 0.86× | 0.06× | 0.87× | 0.74× | 0.30× |
| "our" | 0.55% | 1.15× | 0.43× | 1.24× | 0.61× | 0.54× |
| "from" | 0.47% | 1.10× | 0.50× | 0.72× | 0.71× | 0.47× |
| "it" | 0.46% | 1.80× | 2.32× | 1.82× | 2.46× | 1.95× |

*Each figure is the word's rate in that text divided by its rate in the rest of my old posts. Each text is about 2,600 words, so single words wobble: my own paragraphs are not at 1 either.*


<p class="v-plain">To compare all 150 words at once, the gaps are added up into one distance. Zero means that a text uses all 150 words at exactly the rates of the author, and a bigger number means it is further away. No two samples of one person match exactly, so the 50 real paragraphs were measured too: they are at a distance of 11.0 from the rest of the old posts. The bland versions are at 27.8. The three models are at 11.6, 12.8 and 13.9. Even on words that nobody chooses, a chat model that has read the posts lands almost as close to the author as the author does. The <a href="/80000-Words-Of-Me/">second post</a> explains how the distance is calculated.</p>
<p class="v-tuned">So in order to compare all 150 words at once we will sum all the gaps together into one distance. Zero implies that the text uses all 150 words at the same rate as the author while larger numbers imply that the text is further away. Note that two samples of the same person never match. We have also measured the 50 real paragraphs, they have a distance of 11.0 from the rest of the old posts. The bland versions are at 27.8. The three models are at 11.6, 12.8 and 13.9. Note that even on words that nobody has chosen a chat model which has read the posts lands almost as close to the author as the author. The <a href="/80000-Words-Of-Me/">second post</a> explains how the distance is calculated.</p>
<p class="v-prompt">To compare all 150 words at once, the gaps are added up into one distance. Zero means a text uses all 150 words at exactly the rates of the author, and a bigger number means it is further away. No two samples of one person match exactly, so the 50 real paragraphs were measured too: they are at a distance of 11.0 from the rest of the old posts. The bland versions are at 27.8. The three models are at 11.6, 12.8 and 13.9. Even on words that nobody chooses, a chat model that has read the posts lands almost as close to the author as the author does. The <a href="/80000-Words-Of-Me/">second post</a> explains how the distance is calculated.</p>


<figure class="chart " role="group" aria-label="Bar chart of common-word distance for the bland version, three chat models and the author">
<figcaption><strong>On common words, the models land almost as close to me as I do</strong><span>Distance between each text and the rest of my old posts, over my 150 most used words. Lower is closer; my own paragraphs mark the best a model can do.</span></figcaption>

<svg viewBox="0 0 640 226" role="img" aria-label="Bar chart of common-word distance for the bland version, three chat models and the author">
<text class="t" x="236" y="31.0" text-anchor="end">Bland version</text>
<rect class="track" x="250" y="15.0" width="330" height="22" rx="6"/>
<path d="M250,15.0 h299.8 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-299.8 z" fill="#2a78d6" tabindex="0" data-tip="27.8 (distance over 150 words)|Bland version — chat model, no posts"/>
<text class="v" x="564.8" y="31.0">27.8</text>
<text class="t" x="236" y="75.0" text-anchor="end">GPT-5.6 Luna, posts in prompt</text>
<rect class="track" x="250" y="59.0" width="330" height="22" rx="6"/>
<path d="M250,59.0 h146.9 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-146.9 z" fill="#2a78d6" tabindex="0" data-tip="13.9 (distance over 150 words)|GPT-5.6 Luna, posts in prompt"/>
<text class="v" x="411.9" y="75.0">13.9</text>
<text class="t" x="236" y="119.0" text-anchor="end">Qwen 4 Max, posts in prompt</text>
<rect class="track" x="250" y="103.0" width="330" height="22" rx="6"/>
<path d="M250,103.0 h134.8 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-134.8 z" fill="#2a78d6" tabindex="0" data-tip="12.8 (distance over 150 words)|Qwen 4 Max, posts in prompt"/>
<text class="v" x="399.8" y="119.0">12.8</text>
<text class="t" x="236" y="163.0" text-anchor="end">Claude Sonnet 5.5, posts in prompt</text>
<rect class="track" x="250" y="147.0" width="330" height="22" rx="6"/>
<path d="M250,147.0 h121.6 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-121.6 z" fill="#2a78d6" tabindex="0" data-tip="11.6 (distance over 150 words)|Claude Sonnet 5.5, posts in prompt"/>
<text class="v" x="386.6" y="163.0">11.6</text>
<text class="t" x="236" y="207.0" text-anchor="end" font-weight="600">My own 50 paragraphs</text>
<rect class="track" x="250" y="191.0" width="330" height="22" rx="6"/>
<path d="M250,191.0 h115.0 a6,6 0 0 1 6,6 v10 a6,6 0 0 1 -6,6 h-115.0 z" fill="var(--ink)" tabindex="0" data-tip="11 (distance over 150 words)|My own 50 paragraphs — the author against the author"/>
<text class="v" x="380.0" y="207.0">11</text>
</svg>
</figure>



## What a detector says

<p class="v-plain">An AI detector is a service that reads a text and estimates how likely it is that a machine wrote it. The one used throughout these posts is GPTZero. It gives three numbers that add up to 100%: the share it thinks was written by AI, the share written by a person, and a mixed share.</p>
<p class="v-tuned">An AI detector is a service that takes a piece of text and estimates how likely it is that a machine wrote it. The one we are going to use throughout these posts is GPTZero. It provides three numbers which sum up to 100%, the share it thinks was written by AI, the share written by a person and a mixed share.</p>
<p class="v-prompt">An AI detector is a service that reads a text and estimates how likely it is that a machine wrote it. The one we will use throughout these posts is GPTZero. It gives three numbers that add up to 100%: the share it thinks was written by AI, the share written by a person, and a mixed share.</p>

<p class="v-plain">First, a check that the detector is worth listening to. Seven samples of the author's real writing, from 2011 to 2021, were scanned. Six of them scored 100% human and one scored 99% human. So the detector does not simply call everything AI.</p>
<p class="v-tuned">So first let us check whether the detector is worth listening to. I took seven samples of my real writing from 2011-2021 and scanned them through the detector. Six of them scored 100% human and one scored 99% human. The detector does not just detect everything as AI.</p>
<p class="v-prompt">First, let us check that the detector is worth listening to. I scanned seven samples of the author's real writing, from 2011 to 2021. Six of them scored 100% human and one scored 99% human. So the detector does not simply call everything AI. Good!</p>

<p class="v-plain">Then twelve plain paragraphs, about 800 words, were rewritten by each of the three models with the posts in the prompt, and scanned. All three scored 100% AI and 0% human. The plain draft that these paragraphs come from, with no rewriting at all, scored the same. For the detector, nothing had changed.</p>
<p class="v-tuned">Then twelve plain paragraphs, about 800 words, were rewritten by each of the three models with the posts in the prompt and were scanned. All three scored 100% AI and 0% human. The plain draft that these paragraphs come from, with no rewriting at all, scored the same. For the detector, nothing had changed.</p>
<p class="v-prompt">Then we took twelve plain paragraphs, about 800 words, had each of the three models rewrite them with the posts in the prompt, and scanned the results. All three scored 100% AI and 0% human. The plain draft that these paragraphs come from, with no rewriting at all, scored the same. For the detector, nothing had changed.</p>


<figure class="chart " role="group" aria-label="Stacked bars of GPTZero scores for plain text, three rewrites and real writing">
<figcaption><strong>The detector knows my real writing from all three rewrites</strong><span>GPTZero verdict for each text, as shares of human, mixed and AI.</span></figcaption>
<ul class="legend"><li><i style="background:#2a78d6"></i>Human</li><li><i style="background:#b9b8b3"></i>Mixed</li><li><i style="background:#eb6834"></i>AI</li></ul>
<svg viewBox="0 0 640 400" role="img" aria-label="Stacked bars of GPTZero scores for plain text, three rewrites and real writing">
<clipPath id="c34"><rect x="230" y="10.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="25.0" text-anchor="end">Plain AI draft</text><g clip-path="url(#c34)">
<rect x="230.0" y="10.0" width="402.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Plain AI draft"/>
<text x="239.0" y="24.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c35"><rect x="230" y="46.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="61.0" text-anchor="end">Rewritten by Qwen 4 Max</text><g clip-path="url(#c35)">
<rect x="230.0" y="46.0" width="402.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Rewritten by Qwen 4 Max"/>
<text x="239.0" y="60.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c36"><rect x="230" y="82.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="97.0" text-anchor="end">Rewritten by Claude Sonnet 5.5</text><g clip-path="url(#c36)">
<rect x="230.0" y="82.0" width="402.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Rewritten by Claude Sonnet 5.5"/>
<text x="239.0" y="96.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c37"><rect x="230" y="118.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="133.0" text-anchor="end">Rewritten by GPT-5.6 Luna</text><g clip-path="url(#c37)">
<rect x="230.0" y="118.0" width="402.0" height="20" fill="#eb6834" tabindex="0" data-tip="100% AI|Rewritten by GPT-5.6 Luna"/>
<text x="239.0" y="132.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c38"><rect x="230" y="154.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="169.0" text-anchor="end">My writing, 2011</text><g clip-path="url(#c38)">
<rect x="230.0" y="154.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2011"/>
<text x="239.0" y="168.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c39"><rect x="230" y="190.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="205.0" text-anchor="end">My writing, 2016 (a)</text><g clip-path="url(#c39)">
<rect x="230.0" y="190.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2016 (a)"/>
<text x="239.0" y="204.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c40"><rect x="230" y="226.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="241.0" text-anchor="end">My writing, 2016 (b)</text><g clip-path="url(#c40)">
<rect x="230.0" y="226.0" width="396.0" height="20" fill="#2a78d6" tabindex="0" data-tip="99% human|My writing, 2016 (b)"/>
<text x="239.0" y="240.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">99%</text>
<rect x="628.0" y="226.0" width="4.0" height="20" fill="#eb6834" tabindex="0" data-tip="1% AI|My writing, 2016 (b)"/>
</g>
<clipPath id="c41"><rect x="230" y="262.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="277.0" text-anchor="end">My writing, 2016 (c)</text><g clip-path="url(#c41)">
<rect x="230.0" y="262.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2016 (c)"/>
<text x="239.0" y="276.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c42"><rect x="230" y="298.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="313.0" text-anchor="end">My writing, 2017</text><g clip-path="url(#c42)">
<rect x="230.0" y="298.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2017"/>
<text x="239.0" y="312.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c43"><rect x="230" y="334.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="349.0" text-anchor="end">My writing, 2019</text><g clip-path="url(#c43)">
<rect x="230.0" y="334.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2019"/>
<text x="239.0" y="348.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
<clipPath id="c44"><rect x="230" y="370.0" width="402" height="20" rx="7"/></clipPath>
<text class="t" x="216" y="385.0" text-anchor="end">My writing, 2021</text><g clip-path="url(#c44)">
<rect x="230.0" y="370.0" width="402.0" height="20" fill="#2a78d6" tabindex="0" data-tip="100% human|My writing, 2021"/>
<text x="239.0" y="384.5" fill="#fff" font-size="12.5" font-weight="600" pointer-events="none">100%</text>
</g>
</svg>
</figure>



| Text scanned with GPTZero | Words | AI | Mixed | Human |
|---|---|---|---|---|
| Earlier draft, plain AI version | 1,080 | 100% | 0% | 0% |
| Twelve paragraphs, Qwen 4 Max with my posts | 801 | 100% | 0% | 0% |
| Twelve paragraphs, Claude Sonnet 5.5 with my posts | 815 | 100% | 0% | 0% |
| Twelve paragraphs, GPT-5.6 Luna with my posts | 796 | 100% | 0% | 0% |
| My writing, 2011 | 270 | 0% | 0% | 100% |
| My writing, 2016 (a) | 260 | 0% | 0% | 100% |
| My writing, 2016 (b) | 260 | 1% | 0% | 99% |
| My writing, 2016 (c) | 300 | 0% | 0% | 100% |
| My writing, 2017 | 260 | 0% | 0% | 100% |
| My writing, 2019 | 260 | 0% | 0% | 100% |
| My writing, 2021 | 260 | 0% | 0% | 100% |

*The plain version was scanned as a whole draft of 1,080 words. The twelve test paragraphs are about 800 of those words.*



## Why it fails

<p class="v-plain">Why does the detector see no difference? One more measurement answers that. Take a rewritten paragraph and the plain paragraph it started from, and count how many of their words the two have in common. The result is a share. At 100% the rewrite uses exactly the words of the plain version, and at 0% it uses none of them.</p>
<p class="v-tuned">Ok but how come the detector thinks there is no difference? Let’s do another measurement. Starting from the rewritten paragraph and the plain paragraph it was rewritten from let’s count how many of the words of these paragraphs are present in the two. The result is a share. 100% means that the rewrite contains exactly the same words of the plain paragraph and 0% means that the rewrite contains none of the words from the plain paragraph.</p>
<p class="v-prompt">So why does the detector see no difference? One more measurement should answer that. Let us take a rewritten paragraph and the plain paragraph it started from, and count how many of their words the two have in common. The result is a share. At 100% the rewrite uses exactly the words of the plain version, and at 0% it uses none of them - pretty simple huh?</p>

<p class="v-plain">For the three models with the posts in the prompt, that share is 94%. Almost every word of the plain version is still there. The models add a we, a so and an exclamation mark, and leave the sentences underneath exactly as they were. Here is one paragraph before and after.</p>
<p class="v-tuned">So now for the three models with the posts in the prompt the share is 94%. Almost every word of the plain version is still there. The models add a we, a so and an exclamation mark, and leave the sentences underneath exactly as they were. Here is one paragraph before and after.</p>
<p class="v-prompt">For the three models with the posts in the prompt, that share is 94%. Yes, you read that right! Almost every word of the plain version is still there. The models sprinkle in a we, a so and an exclamation mark, but the sentences underneath are left exactly as they were. Below you can see one paragraph before and after.</p>


<div class="pipe-example">
<div><b>Plain AI</b>The first attempts used prompts. A chat model was asked to rewrite a passage so that it read as if a person had written it, with light rewrites, heavy rewrites and a spoken style. Three models were tried, including a 397 billion parameter model running locally. The wording changed but the voice did not, and GPTZero scored every one of these rewrites as 100% AI.</div>
<div class="bad"><b>Claude Sonnet 5.5 with my posts in the prompt</b>My first attempts used prompts. I asked a chat model to rewrite a passage so that it read as if a person had written it - light rewrites, heavy rewrites and a spoken style. I tried three models, including a 397 billion parameter model running locally. The wording changed but the voice did not, and GPTZero scored every one of these rewrites as 100% AI. Ouch!</div>
</div>


<p class="v-plain">A detector does not count how often a text says we. It looks at the sentences themselves, and at how predictable each word is, given the words before it. Text from a chat model is very predictable, and a few borrowed habits on top do not change that. To move the detector, the sentences have to be written differently, not decorated.</p>
<p class="v-tuned">The detector does not count how often we is said in the text. It looks at the sentences themselves and the predictability of each word given the words that come before it. A chat model text is very predictable, a few borrowed habits on top do not make the text any less predictable. In order to move the detector the sentences need to be written differently, not decorated.</p>
<p class="v-prompt">A detector does not count how often a text says we. It looks at the sentences themselves, and at how predictable each word is given the words before it. Text from a chat model is very predictable, and a few borrowed habits on top do not change that. To move the detector, the sentences have to be written differently, not decorated.</p>


## Where this leaves us

<p class="v-plain">The simple technique has real strengths. It takes seconds and costs a few cents. It needs no special hardware. And because it changes so little, it breaks very little: all three models kept every number in all twelve paragraphs. If the goal is a text that reads like the author to a person, it is nearly enough.</p>
<p class="v-tuned">The simple technique has real strengths. It takes seconds and costs a few cents. It needs no special hardware. And because it changes so little, it breaks very little: all three models kept every number in all twelve paragraphs. If your aim is to get a text which reads like the author to a person, simple is nearly enough.</p>
<p class="v-prompt">The simple technique has real strengths. It takes seconds and costs a few cents. It needs no special hardware. And because it changes so little, it breaks very little: all three models kept every number in all twelve paragraphs. If the goal is a text that reads like the author to a person, it is nearly enough.</p>

<p class="v-plain">If the goal is a text that a detector takes for human writing, it does nothing. That needs a different kind of model, one that was never taught to write like a chat model in the first place. The <a href="/80000-Words-Of-Me/">second post</a> trains one.</p>
<p class="v-tuned">If you want a text that the detector takes for human writing, it will do nothing. That needs a different type of model; one that was never taught to write like a chat model in the first place. The <a href="/80000-Words-Of-Me/">second post</a> trains one.</p>
<p class="v-prompt">If the goal is a text that a detector takes for human writing, it does nothing. For that we need a different kind of model, one that was never taught to write like a chat model in the first place. In the <a href="/80000-Words-Of-Me/">second post</a> we will train one.</p>


**In short**

- Putting my old posts in the prompt of a chat model takes seconds and needs no training.
- The result picks up my habits: the three models say *we* 20.7 to 28.4 times per 1,000 words, against my 29.5.
- On the 150 common words nobody chooses, the models are at a distance of 11.6 to 13.9 from my writing. My own paragraphs are at 11.0 and the bland text at 27.8.
- It keeps 94% of the plain wording, so the sentences underneath are unchanged.
- GPTZero scored all three models 100% AI, and scored my real writing 99% to 100% human.



## References

1. [The code: cloudmark/in-my-voice](https://github.com/cloudmark/in-my-voice)


As always, stay safe, keep hacking!


*Next: [80,000 Words of Me](/80000-Words-Of-Me/), on training a model on my own writing.*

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
