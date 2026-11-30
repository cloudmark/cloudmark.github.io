---
published: false  # draft: hidden on the live site; shown by the jekyll-drafts preview. Delete this line to publish.
layout: post
title: "How Sure Are We? The Bootstrap, One Resample at a Time"
date: 2026-12-06 00:01:00 +0100
theme: ml
summary: "The bootstrap, built from scratch on real scores from the skill experiment. Resample, score, repeat, and you get a range around each result and a fair way to tell a real difference from noise."
cover: /images/covers/2026-12-06-how-sure-are-we.jpg
cover_alt: "Illustration: A person reaching into a huge glass jar full of round marbles, pulling out a handful, while behind them a long ruler-like bar shows a highlighted band; another small figure sits on the bar holding one marble to the light."
---

In the [last post]({{ site.baseurl }}/Skill-Or-State-Machine/) we compared two ways of giving an agent a research procedure, across 36 runs. Every score in that post had a little bar around it, and every comparison was called either *clearly ahead* or *too close to call*. Those bars come from a technique called the **bootstrap**, and it is the part which took me longest to get comfortable with. In this post we will build it up from scratch, one resample at a time, on the real data from that experiment.

## The problem

A quick reminder of the setup. The task was binary classification: each example is a pair of two short strings of letters (a microRNA and a target site), labelled 1 if they bind and 0 if not. Every run trained a model on 8,140 labelled pairs and handed in a probability for each of 1,018 test pairs, which we scored with AU-PRC (average precision; 1 is perfect, guessing gets about 0.49).

Take one run: Claude Opus 5.5 with the skill and reasoning off. On the test pairs it scored an AU-PRC of 0.903.

Now imagine the person who built the dataset had picked a different 1,018 pairs for the test set. The same model would score a bit higher or a bit lower. So the honest question is not "what did it score?" but "how much could that score move?" We cannot collect a second test set, so we need another way to see the wobble.

## The trick: pretend the test set is the world

The bootstrap makes one bold assumption. The 1,018 pairs we have are our best picture of all the pairs we *could* have had. So we treat them as the whole world and draw new test sets from them:

1. Pick one of the 1,018 pairs at random and write it down.
2. Put it back, and pick again. Do this 1,018 times.
3. Score the model's predictions on this new list of 1,018 pairs.

Because we put each pair back, some pairs come up twice or three times, and some do not come up at all. The new list is the same size as the original but a little different in what it contains - exactly like a test set somebody else might have picked. Nothing is trained again. The model and its predictions stay as they are; only the pairs we score them on change.

{% include figs/boot-anim.html %}

## Why about a third is always left out

When we drew the first resample, 388 of the 1,018 pairs never came up. That is not bad luck. On each of the 1,018 draws, a given pair has a chance of 1 − 1/1018 of *not* being picked, so the chance it is never picked at all is

(1 − 1/1018)¹⁰¹⁸ ≈ 0.368

which is about 37%, or 375 pairs on average. (As the test set grows, this number creeps towards 1/*e*.) So every resample leaves out roughly a third of the pairs and counts others twice, and that reshuffling is the wobble we are after.

## Try it yourself

Below are the real 2,000 resample scores of that run, in the order the experiment drew them. Draw a few one at a time first, then draw the rest, and watch the middle 95% settle down:

{% include figs/boot-widget.html %}

A single resample tells us very little. A hundred start to show the shape. With 2,000 the range barely moves any more: 0.881 to 0.923 around the run's 0.903. Across all 36 runs these ranges were about ±0.025 wide, from ±0.019 to ±0.047.

## The range is just two cut-offs

Once we have 2,000 scores, the range is the simplest thing in the world. Sort them, throw away the lowest 2.5% and the highest 2.5%, and read off the two ends. This is the **percentile** method, and it is the one the experiment used. The whole thing fits in a few lines of the [real script](https://github.com/cloudmark/agentomics-paper/blob/main/bootstrap.py):

```python
B = 2000
rng = np.random.default_rng(20261119)
draws = rng.integers(0, len(ids), size=(B, len(ids)))  # the same resamples for every run

def ap(s, idx=None):
    return average_precision_score(y if idx is None else y[idx], s if idx is None else s[idx])

boot = np.array([ap(s, d) for d in draws])             # 2,000 scores for one run
lo, hi = np.percentile(boot, 2.5), np.percentile(boot, 97.5)
```

Notice the seed. Every number in the experiment can be reproduced exactly, down to the last decimal, by running the script again.

## Comparing two runs: pairing

Here is the bit which matters most, and the reason for that comment on the third line. To compare the state machine with the skill on the same model, we could bootstrap each run on its own and see whether the two bars overlap. That throws away a lot of information.

The two runs were scored on the *same* test pairs. Some pairs are easy for both, some are hard for both. So instead we apply **the same 2,000 resamples** to both runs. On each resample we get a state-machine score and a skill score on exactly the same pairs, and we take their difference. That gives us 2,000 differences, and their middle 95% is the range for the difference itself.

- If that range crosses zero, the two runs are **too close to call**. Opus 5.5 with reasoning off is like this: the state machine minus the skill is −0.004, with a range of −0.015 to +0.006.
- If the whole range sits on one side, that method is **clearly ahead**. Haiku 4.5 with reasoning off is like this: +0.095, with a range of +0.056 to +0.136.

Pairing is what makes small differences visible. Two bars which overlap a lot can still give a difference whose range sits entirely on one side, because the shared easy and hard pairs cancel out.

## One more test across all the match-ups

The bootstrap tells us about each of the 18 match-ups (each model at each reasoning setting, skill against state machine) on its own. To ask whether one method wins *overall*, we used a Wilcoxon signed-rank test on the 18 differences. It ranks the differences by size, ignoring their sign, and asks whether the positive ones add up to more than chance would allow. The state machine came out higher in 10 of the 18, with a median difference of +0.004, and the test gave p = 0.32. In plain words: across all the pairs, the lean towards the state machine is well within what chance could produce.

## What the bootstrap does not tell us

This is the part which is easy to forget. The bootstrap measures one kind of noise only: the noise from *which test pairs we happened to have*. It says nothing about how much a fresh run of the same agent would differ. Agents are not deterministic - run the same configuration again and you get different code, different features, a different model. In the experiment, nine configurations were run twice. Their two scores differed by a median of 0.014, and by as much as 0.062 - more than the whole width of a typical bootstrap bar. So a bar of ±0.025 is a lower bound on how uncertain we should be, not the whole story. The real fix is more runs per configuration, and that costs money.

## Wrapping up

The bootstrap is one of those ideas which sounds like cheating the first time you meet it - we make new test sets out of the one we have! - and then turns out to be both simple and honest. Draw with replacement, score, repeat 2,000 times, cut off the tails. When comparing, use the same draws for both sides and look at the difference. And always remember what it does not measure.

As always, stay safe, keep hacking!
