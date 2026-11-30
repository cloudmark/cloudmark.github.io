---
published: false  # draft: hidden on the live site; shown by the jekyll-drafts preview. Delete this line to publish.
layout: post
title: "Skill or State Machine? Giving an Agent a Research Procedure"
date: 2026-11-29 00:01:00 +0100
theme: ml
summary: "One ML research procedure, enforced by Agentomics-ML or written as a skill, across nine models. Strong reasoning models matched the state machine with the skill at under half the cost; mid-range models did not."
cover: /images/covers/skill-or-state-machine.jpg
cover_alt: "Illustration: Two big hands: one holds an open hand-written recipe notebook that a small person strolls across freely; the other lays a neat loop of stepping stones that a second small person follows towards a small glowing model on a pedestal."
---

I am a research scientist on the [Agentomics](https://agentomicsml.com/) team at the University of Malta. We build [Agentomics-ML](https://github.com/BioGeMT/agentomics-ml), an agent which does machine-learning research on biomedical data on its own. We give it a labelled dataset and it plans experiments, writes the training code, runs it and checks it. At the end it hands back the best model it found, the scripts which built it and a report of how it got there. The team [published it in Bioinformatics](https://doi.org/10.1093/bioinformatics/btag250) this year :tada:.

Under the hood Agentomics-ML is a **state machine**. The order of work is fixed in code - plan, explore, train, predict, analyse. Every script the language model writes is run and checked before the next step. The language model only ever works inside one step, hence it never decides what happens next. The machine does.

Then agent **skills** came along. A skill is a plain-text document which describes how to do a task. A general-purpose agent loads it when the task calls for it and then follows it on its own. Nothing forces the agent to follow it. This got me thinking. If we write the same research procedure down as a skill, does the enforced structure still pay off? Or are models now good enough that a well-written document does the job?

In this post we will look at how we set up the experiment, what came out of it and what we learnt about writing skills for something as fiddly as ML research. The short answer: strong models with reasoning do just as well with a skill, mid-range models still do better with the state machine, and the skill runs cost well under half as much. It is one experiment on one task though, so read the numbers as directions and not as laws :wink:. For every detail, the full [technical report, the harness, the skill and every run's data](https://github.com/cloudmark/agentomics-paper) are on GitHub.

## The task

For machine learning, the task is a plain **binary classification**. Each example is a **pair** of two strings of letters, written with A, C, G and T: a short one of about 22 letters, called a *microRNA*, and a longer one of 50 letters, called a *target site*. The label is 1 if the two bind together and 0 if they do not. The labels come from a lab experiment (AGO2 CLASH) which caught real microRNAs stuck to their targets. There are 8,140 labelled pairs to learn from and 1,018 held back for testing, and about half of them bind. It is a public benchmark ([miRBench](https://doi.org/10.1093/bioinformatics/btaf233)), so we know how well hand-built models do: the best one scores 0.86 on the score we use, AU-PRC. We will see exactly how that score works further down. For now, higher is better and 1 is perfect.

The only biology the rest of this post needs is this. A microRNA binds by pairing its letters with the target's, A with T and C with G, like the two sides of a zip. The stretch which matters most is letters 2 to 8 of the microRNA, called the **seed**. Here is a real test pair, `test-113`, lined up:

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-pairing.svg %}</div><figcaption>Test pair <code>test-113</code>. The microRNA lies the other way round along the target, and 14 of its 23 letters pair up, including 6 of the 7 seed letters. These two really do bind.</figcaption></figure>

<details class="numbers" markdown="1">
<summary>New to the biology? What a microRNA does, in two minutes</summary>

- **DNA is the cell's recipe book.** Each gene is one recipe, usually for a protein.
- **RNA is a working copy of a recipe.** The cell does not cook straight from the book. It copies the recipe it needs onto a strip of RNA, called a *messenger RNA*, and the cell's machinery reads that strip to build the protein. RNA is written in four letters: A, C, G and U.
- **A microRNA is a tiny strip of RNA, about 22 letters long, which carries no recipe at all.** Its job is to stick to a messenger RNA and stop it being read. Fewer readings means less of that protein, so a microRNA works like a dimmer switch on a gene. When these switches go wrong they are linked to many diseases, cancer among them, which is why biologists want to know which microRNA sticks to what.
- **It sticks by pairing letters,** a bit like the two sides of a zip: A pairs with U, and C pairs with G. The part which matters most is a short stretch near the start of the microRNA, letters 2 to 8, called the **seed**. If the seed pairs up well with a stretch of the target, the two are much more likely to stick.

Here is how that plays out in a cell, one step at a time:

{% include figs/mirna-steps.html %}

</details>

## What the agent actually does

Before we compare the two methods, there is one thing worth making very clear, because it is easy to get wrong. **The AI never looks at a pair and says whether it binds.** It would be slow and expensive to ask a language model about thousands of pairs one by one, and it would not be very good at it either. Instead it does what a data scientist would do: it writes a small program which *learns* from the 8,140 labelled examples, and that program makes the predictions.

To keep the two apart, from here on I will call the AI the **agent**, and the program it builds the **model**. The agent is the researcher. The model is what it hands in, and the model is what gets tested. (When I talk about *model turns* or *model calls*, though, I mean the language model behind the agent.)

So a run is a small research project, and each iteration goes round the same loop:

1. **Plan.** Read the data description, the last iteration's analysis and `lessons.md`, decide on *one* change worth trying, and write it down in `plan.md`.
2. **Write the code.** A `train.py` which turns each pair into a list of numbers (the *features*) and fits a model to them, and an `inference.py` which loads that model and gives a probability for any new pair.
3. **Check.** `check_iteration.py` runs both scripts and scores the model on the validation pairs. The score goes into `metrics.json`, and only that script can write it.
4. **Analyse.** Look at where the model goes wrong, write `analysis.md`, and add a line to `lessons.md` if something is worth remembering.

That sounds abstract, so let us watch a real one. Before the experiment we ran a few pilots of the final setup on DeepSeek V4.1 Flash with the skill. They are not among the 36 runs, but they kept their whole workspace, every plan, script and analysis, so we can see exactly what the agent did.

**First iteration: a baseline.** The data description mentions the seed, letters 2 to 8 of the microRNA, and the agent went straight for it. It turned every pair into 25 numbers, most of them about how well the seed matches somewhere along the 50-letter site. Here is the heart of it, from the agent's own code (trimmed a little):

```python
seed = rc(mir[1:8])                  # the seed, letters 2-8, as the site would need to read
for i in range(0, L - seed_len + 1): # slide it along the 50-letter site
    c = sum(1 for a, b in zip(seed, site[i:i + seed_len]) if a == b)
    counts.append(c)                 # how many of the 7 letters pair up here
f["seed_best"] = max(counts)         # the best match anywhere, from 0 to 7
```

It fed those 25 numbers to gradient-boosted trees, a standard workhorse for this kind of table of numbers, and the check scored it **0.848** on validation. Then came the analysis, which is where the agent earns its keep. When the seed matched all 7 letters the model was right every single time. The mistakes were almost all in pairs where only 4 or 5 of the 7 letters matched, which is 73% of the validation pairs.

**Second iteration: a good idea which did not work.** To help with those 4-or-5 pairs, the agent added 30 more features describing how the rest of the microRNA pairs with the site. Validation went *down*, to 0.841, while the score on the training pairs went up, from 0.909 to 0.937. This is **overfitting**: like a student who memorises the practice answers instead of learning the subject, the model got better at the pairs it had seen and worse at the ones it had not. The agent spotted this in its analysis and wrote it down in `lessons.md`:

> On this dataset, regularise before adding features.

**Third iteration: back to basics.** So it went back to the original 25 features and made the model smaller and more cautious: smaller trees, each of which needs more pairs before it can split, so it cannot chase a handful of odd pairs. It also noticed that some microRNAs appear many times in training, so when deciding when to stop training it held out whole microRNAs rather than random pairs. Validation went up to **0.851**, the best of the three, and the gap between training and validation shrank from 0.061 to 0.023. That model was kept.

Then the agent reported back. Only at that point did the person hand over the 1,018 test inputs. The agent ran the kept model on them once and handed in a file with one probability per pair. We scored it: **0.842** on test.

Every one of the 36 runs in the experiment has this shape. What differs from run to run, and from model to model, is what the agent tries in each iteration and how well it reads its own results. Both methods go round this loop. The difference, which the rest of this post is about, is who drives it: the agent itself, following a skill, or a state machine which starts a fresh model turn for each step and runs the checks itself.

## Two ways to hand over a procedure

**The state machine.** Agentomics-ML gives each stage its own model turn. Five of its states belong to the language model: plan, explore, train, infer (predict) and analyse. The rest are the harness's own code. The harness splits the data, runs the model's `train.py` and `inference.py` on a small sample, checks that the predictions have the right shape, scores the model and keeps the best one so far. If a script fails a check, control goes back to the step which wrote it, up to three times. Every model turn starts a fresh conversation with a written summary of what came before.

**The skill.** For the other side we take a general-purpose agent (a LangGraph agent with tools to read files, write files and run shell commands) and give it a skill called `ml-research`. A skill is just a folder with a `SKILL.md`. It starts with a little front matter which says what the skill is for, so the agent knows when to load it. The procedure follows in plain words. Here is the top of ours:

```
---
name: ml-research
description: Trains the best model you can on a labelled dataset the person
  uploaded, over a few research iterations (plan, explore, represent, design,
  train, infer, check, analyse), keeps the best one and writes a report. ...
---

# ML research

The person will judge your model on a test set you never see. Three rules
always hold:

- Every score you report comes from results/metrics.json, which only the
  scripts here write.
- There is no test set for you. Never look for one.
- Train on data/train/ only. data/validation/ is for scoring and early
  stopping.
```

The body walks through eight stages close to the ones in Agentomics-ML (plan, explore, represent, design, train, infer, check, analyse), one table row each. For each stage it says what the stage writes and what makes it good. The big difference is who drives. With the skill, one model turn carries the whole task and the agent decides for itself when to move on.

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-machines.svg %}</div><figcaption>The two methods side by side. Agentomics-ML gives every stage its own fresh model turn and checks each script in code; the skill hands the whole procedure to one long agent turn. In both, the person hands over the test set only at the very end.</figcaption></figure>

## Meet the agent

The skill needs something to run it, so let us look at the agent itself. It is a plain [LangGraph](https://langchain-ai.github.io/langgraph/) agent which works in a loop. The model reads the conversation and either answers or asks for a tool. The tool runs, its output goes back into the conversation, and the model goes again. That is all. One trip round that loop - one model call and the tools it asks for - is a **round**.

It gets a handful of tools and nothing else: `execute` to run a shell command, `read_file`, `write_file` and `edit_file`, `ls` and `glob` to find files, and `load_skill` to load a skill. Its system prompt names those tools and the skills it can load, and that is it. Apart from the skill's one-line description there is nothing about machine learning in it:

```
You are a general-purpose agent working in a workspace, a folder you share
with the person.

Your tools:
- execute: run a shell command in the workspace
- read_file, write_file, edit_file: read and change files in the workspace
- ls, glob: list and find files in the workspace
- load_skill: load a skill's instructions

Skills you can load:
- ml-research: Trains the best model you can on a labelled dataset ...

When a skill covers the person's task, load it with load_skill and follow it.
```

Then the person (in our runs, a script standing in for the person) sends one message:

```
The dataset is in uploads/AGO2_CLASH_Hejret2023. Use the ml-research skill to
train a model that tells whether a microRNA binds a target site (label 1) or
not (label 0). Run 3 iterations, judged on AUPRC.
```

From there the agent is on its own. A few details matter for a fair comparison:

- **Same machine underneath.** Every command the agent runs goes into a Docker container built from the same image as Agentomics-ML, with the workspace mounted inside. It has internet access, which the agents used only to install Python libraries. Neither side has a web search tool, and no run downloaded data or a pretrained model.
- **Same budget.** The agent gets one turn of up to 600 rounds. That is exactly the state machine's total budget: 40 rounds for each of its five model steps, over three iterations.
- **One long memory.** The agent keeps a single conversation for the whole task, so every iteration is done with everything from the earlier ones in view. The state machine does the opposite - each step starts afresh from a written summary. The agent's runtime would start summarising old turns once a prompt filled 80% of the model's context window. No run came close; the largest prompt was about 105,000 tokens.
- **Same hand-over.** When the agent says its iterations are done, the person gives it the test inputs in the same conversation, exactly as Agentomics-ML asks the person for the test set. More on that next.

## What went into the skill

Writing the skill taught us more than we expected. A few choices did most of the work:

- **Rules first, and few of them.** Three things must always hold, so they sit at the very top, before any procedure. Everything else is advice.
- **Scripts own the numbers.** The agent never reports a score which it worked out itself. A `check_iteration.py` script runs the agent's training and inference scripts, scores the result and records it. A number nobody can reproduce is worse than no number at all.
- **The test set is handed over at the end, by the person.** The agent finishes its iterations and reports. Only then does it get the test inputs (without labels) to predict on once. It cannot overfit to something it never sees.
- **A `lessons.md`.** After any step which crashed, gave a wrong result or wasted time, the agent writes one line about what to do or avoid. It reads the file before each plan. One trial run wrote this after its first iteration:

> Simple sequence encodings fail for binding prediction: one-hot encoding alone (iteration 0) achieved only 0.45 AUPRC on balanced classes. Local sequence patterns matter - k-mers are essential.

This is exactly the kind of thing we want it to remember on iteration two :smile:.

## The experiment

Now for the experiment itself. We keep the task, the data, the procedure and the budget fixed and vary three things:

- **The method:** Agentomics-ML, run unmodified from its published Docker image, or the skill agent in a container of the same image.
- **The language model:** nine of them through OpenRouter, four "top-of-line" (each provider's strongest at the time) and five mid-range.
- **Reasoning effort:** `none` or `high`.

That gives us 9 × 2 × 2 = 36 runs, each planned for three iterations.

## How a run is tested

The test is the part we cared about most, because it is the easiest place for an agent to cheat without meaning to. So let us take it slowly, from the beginning.

### What is the test set for?

The point of building a model is to use it on pairs **nobody has labelled yet**. A biologist has a new microRNA and a stretch of RNA, and wants to know whether they are likely to bind before spending weeks in the lab finding out. A model is only worth something if it gets those new pairs right, and not just the ones it learnt from.

The trouble is that we cannot wait for the future to see how a model does. So we fake it. Before anything starts, some pairs whose answers we *do* know are taken out and locked away. The model never learns from them. At the very end we ask it about those pairs and compare its answers with the truth. Because the model has never seen them, they behave just like brand-new pairs, and its score on them is our best guess at how it would do in real use. That locked-away group is the **test set**, 1,018 pairs in our case.

It has a second job in this experiment. All 36 runs, whatever the model or method, are marked on **the same 1,018 pairs**, and we do the marking ourselves. That is what makes their scores comparable: same questions, same marker.

### Think of it as an exam

The easiest way to picture it is a student preparing for an exam.

- **Practice questions, with the answers.** The run gets 8,140 pairs, and for each one it is told whether they bind. This is the *training* data. It can study these as much as it likes.
- **A mock exam it marks itself.** Before it starts, the run puts 1,628 of those pairs to one side and never studies them. After each attempt at a model it sits this mock exam, the *validation* set, and marks it. That tells it which of its attempts is the best one. A mock exam is only useful if you have not seen the questions, which is why it never trains on them.
- **The final exam, marked by us.** The 1,018 *test* pairs are the final exam. The run only gets the questions once it has stopped studying, and it never gets the answers. It writes one answer per question, hands the sheet in, and we mark it.

That is the whole idea. If a student sees the final exam's answers while studying, even once, their mark stops meaning anything, and the same is true of a model. So the one rule for both methods is that the test answers - the *labels* - never reach the run. Here is one real run going through those steps:

{% include figs/test-anim.html %}

For the careful reader, here is why each step looks the way it does:

- **Training and validation.** The run splits the 8,140 training pairs itself, 80% to train on and 20% to validate on, with a fixed seed and the same share of binders in both halves. We never report a validation score as a result, and with good reason: the random split puts pairs which share a target site on both sides, so validation scores come out higher than test scores. The original state-machine runs of Opus and Sonnet scored 0.96 on validation and 0.91 and 0.89 on test.
- **The hand-over.** Both methods get the test inputs only after their last iteration. The skill's agent gets the inputs without labels. Agentomics-ML's harness receives the labels as well, because its own final step scores the model, but by then it has no model step left to run, and none of the tool calls in those runs refers to the labels file.
- **Predict once.** The run uses the model it already chose and writes one probability per pair. For the skill we checked every run's commands (and, for the three repeated skill runs, their workspaces): after the test inputs arrived, no run trained again or changed its chosen model. The state machine has no model step left at that point, so it cannot.
- **Scored by us.** We take the predictions file and score it ourselves. We also rerun the saved model of *every* iteration on the test inputs, from a copy of the workspace and with no network, so we can see what each run would have handed in after one, two or three iterations. As a sanity check we recomputed every validation score this way too, and each one matched the run's own record to four decimal places.

### How the answer sheet is marked

Remember that the model does not answer "yes, they bind" or "no, they do not". For every pair it gives a number between 0 and 1: how sure it is that they bind. A pair at 0.98 is "almost certainly binds", a pair at 0.10 is "almost certainly not".

So how do we mark that? We do not care much about the exact numbers. What we care about is whether the model puts the pairs which really bind **above** the ones which do not. A good model is one where, if you start from its most confident pair and work your way down, you meet binders first and non-binders later.

The score we use, **AU-PRC** (also called *average precision*), measures exactly that. It is easiest to see on a tiny made-up example. Say the test set had only six pairs, A to F, and the model gave them these numbers. First we sort them from most to least sure:

| Rank | Pair | Model says | Really binds? | Pairs so far | Binders so far | Precision |
|---:|---|---:|:---:|---:|---:|---:|
| 1 | A | 0.95 | <span class="yes">yes</span> | 1 | 1 | 1/1 = 1.00 |
| 2 | B | 0.90 | <span class="yes">yes</span> | 2 | 2 | 2/2 = 1.00 |
| 3 | C | 0.80 | <span class="no">no</span> | 3 | 2 | – |
| 4 | D | 0.70 | <span class="yes">yes</span> | 4 | 3 | 3/4 = 0.75 |
| 5 | E | 0.40 | <span class="no">no</span> | 5 | 3 | – |
| 6 | F | 0.20 | <span class="yes">yes</span> | 6 | 4 | 4/6 = 0.67 |

Now we walk down the list. Every time we reach a pair which really binds, we stop and ask one question: **of all the pairs so far, what share really bind?** That share is called the *precision* at that point.

- At A, one pair so far and it binds: 1/1.
- At B, two pairs so far and both bind: 2/2.
- C does not bind, so we do not stop there. But it is now sitting in the list above everything below it.
- At D, four pairs so far and three bind: 3/4. D is a binder, but the model put a non-binder, C, above it, and that costs it.
- At F, six pairs so far and four bind: 4/6.

The score is simply the average of those four precisions: (1 + 1 + 0.75 + 0.67) / 4 = **0.85**. If the model had put all four binders at the top, every precision would be 1 and the score would be a perfect 1.00. Every non-binder ranked above a binder drags the score down. That is all AU-PRC is.

What does a bad score look like? A model which guesses at random puts binders and non-binders in a random order, so at every binder the share so far is roughly the share of binders overall. In our real test set 495 of the 1,018 pairs bind, so random guessing scores about **0.49**. Hence a score of 0.90 is a long way from guessing, and 0.86 is the best hand-built model reported on this benchmark.

### The same thing, on a real pair

The real test works in exactly the same way, just with 1,018 pairs instead of six. Let us follow one real pair from the Claude Opus 5.5 run (skill, reasoning off). This is test pair `test-113`:

```
microRNA      CAAAGTGCTGTTCGTGCAGGTAG
target site   GAACTGATATGCATGAATGGCACTTAAAATAAATATATTATGTTAACTCT
```

The run's model reads these two sequences and says there is a 0.976 chance that they bind. They do: its true label is 1. We sort all 1,018 test pairs by the number the run gave them, highest first, and walk down the list keeping count, just like before:

| Rank | Pair | Model says | Really binds? | Pairs so far | Binders so far | Precision |
|---:|---|---:|:---:|---:|---:|---:|
| 1 | test‑911 | 0.993 | <span class="yes">yes</span> | 1 | 1 | 1/1 = 1.000 |
| 2 | test‑25 | 0.992 | <span class="yes">yes</span> | 2 | 2 | 2/2 = 1.000 |
| … | … | … | … | … | … | … |
| 68 | test‑454 | 0.976 | <span class="yes">yes</span> | 68 | 68 | 68/68 = 1.000 |
| 69 | test‑830 | 0.976 | <span class="no">no</span> | 69 | 68 | – |
| **70** | **test‑113** | **0.976** | **<span class="yes">yes</span>** | **70** | **69** | **69/70 = 0.986** |
| 71 | test‑74 | 0.976 | <span class="yes">yes</span> | 71 | 70 | 70/71 = 0.986 |
| … | … | … | … | … | … | … |
| 495 | test‑60 | 0.444 | <span class="yes">yes</span> | 495 | 403 | 403/495 = 0.814 |
| … | … | … | … | … | … | … |

The run's 68 most confident pairs all really bind, so each of them scores a perfect 1. Its first mistake comes at rank 69: `test-830` does not bind, even though the model gave it 0.976. Just like C in the toy example, it scores nothing itself but costs every binder below it. Our `test-113`, right behind it at rank 70, is the first to feel it: of the first 70 pairs, 69 bind, so it scores **69/70 = 0.986**.

Further down the list the mistakes pile up. `test-60` really binds, but the model gave it only 0.444, so it lands at rank 495 with 92 non-binders above it. It scores 403/495 = 0.814.

Do this for all 495 binders and take the average: **0.903**. That is the run's AU-PRC, and it is the number you will see for this run in every chart below.

### How sure are we?

A score of 0.903 comes from one particular set of 1,018 test pairs. Had the test set been a different 1,018 pairs, the same model would have scored a little higher or a little lower. So before we say "the skill beat the state machine by 0.01", we need to know how much a score wobbles just because of *which pairs* ended up in the test set. Otherwise we might be celebrating noise.

We cannot collect more test sets, so we use the **bootstrap**, which is simpler than it sounds:

1. Think of the 1,018 test pairs as marbles in a bag.
2. Pull one out at random, write down which one it is, and **put it back**. Do that 1,018 times. Some pairs come up twice, some not at all (about a third), and the result is a believable "other test set".
3. Score the run's predictions on that new list, exactly as above.
4. Repeat 2,000 times, sort the 2,000 scores and cut off the lowest 50 and the highest 50. What is left, the middle 95%, is the range.

For our run that range is **0.881 to 0.923**, around its 0.903. It is the little bar around every score in the charts. Nothing is trained again: the model and its predictions stay as they are, and only the list of pairs we score them on changes.

**Comparing two runs.** On each of the 2,000 lists we score **both** runs, the state machine and the skill, on exactly the same pairs, and take the difference. If the middle 95% of those 2,000 differences crosses zero, the two are **too close to call**. If it sits entirely on one side, that method is **clearly ahead**. Across all 18 match-ups (each model at each reasoning setting, skill against state machine) we also ran a Wilcoxon signed-rank test, which asks whether the differences lean one way more often than chance would explain. We will meet its answer, p = 0.32, in a moment.

One caution: the bootstrap only measures the wobble which comes from the test set, not how much a fresh run of the same agent would differ, which is probably larger. We come back to this in the fine print. The bootstrap gets a post of its own next week, with an animation which builds it up one resample at a time.

## What came out

Every run, on the held-out test set:

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-scores.svg %}</div><figcaption>Test AU-PRC of every run. Circles are the skill, squares the state machine; open markers are reasoning <code>none</code>, filled are <code>high</code>. Each bar is the run's 95% bootstrap interval. The dotted line is the best hand-built model on this benchmark, a CNN at 0.86 (<a href="https://doi.org/10.1093/bioinformatics/btaf233">miRBench</a>). Hover or tap a mark for its numbers; click a legend item to pick out one series.</figcaption></figure>

<details class="numbers" markdown="1">
<summary>All the numbers</summary>

| Model | Skill | State machine | Skill, reasoning high | State machine, reasoning high |
|---|---|---|---|---|
| Claude Opus 5.5 | 0.903 | 0.899 | 0.910 | 0.907 |
| Claude Fable 5.2 | 0.894 | 0.912 | 0.906 | 0.902 |
| Gemini 4 Hydrogen | 0.886 | 0.880 | 0.906 | 0.906 |
| GPT-6.2 Astra | 0.844 | 0.890 | 0.903 | 0.909 |
| Claude Sonnet 5.5 | 0.869 | 0.871 | 0.868 | 0.903 |
| DeepSeek V4.1 Flash | 0.732 | 0.880 | 0.857 | 0.907 |
| Qwen 3.5 122B-A10B | 0.780 | 0.708 | 0.813 | 0.827 |
| Claude Haiku 4.5 | 0.680 | 0.775 | 0.674 | 0.739 |
| GPT-4.1 | 0.781 | 0.666 | 0.754 | 0.726 |

</details>

The top four rows are the top-of-line models. Two things jump out before we compare anything. First, 21 of the 36 runs beat the best hand-built model for this task (0.86). Second, the spread between language models is far bigger than the spread between methods. Let us look at the comparison itself.

**Strong models with reasoning do not need the rails.** With reasoning `high`, the four top-of-line models score 0.902 to 0.910 either way. There is no measurable difference. With reasoning off, the fixed steps still help two of them (Fable and Astra). It is as if the state machine does some of the planning which the model would otherwise have to do itself.

**Mid-range models still benefit from the structure.** Haiku and DeepSeek score higher with Agentomics-ML at both reasoning settings, and so does Sonnet with reasoning on. If we count all 18 match-ups, the state machine is clearly ahead in 7 and the skill in 2. The rest are too close to call. Overall the difference is not statistically significant (p = 0.32), hence we should not lean on it too hard. Qwen with reasoning off and GPT-4.1, the oldest model in the set, went the other way.

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-pairs.svg %}</div><figcaption>Each model and reasoning setting, head to head: the state machine's score minus the skill's, with a 95% paired bootstrap interval. Indigo: the state machine is clearly ahead (the interval misses zero); teal: the skill is; grey: too close to call. Hover or tap a point for both scores.</figcaption></figure>

**It is not that the agents skipped the checks.** That was our first guess, and it is wrong. Nothing forces the skill's agent to run its check script, yet 16 of the 18 skill runs ran it on every iteration and passed. The difference is who drives. Agentomics-ML gives every stage a fresh, focused turn and sends a broken script straight back to the step which wrote it. The skill's agent carries everything in one long conversation.

**The structure matters most on the first attempt.** If we compare only what each run had after its first iteration, the state machine is clearly ahead in 10 match-ups and the skill in 3, with 4 ties. As the iterations go on the gap shrinks. The skill's agent catches up once it has had a chance to see its own mistakes.

**Two iterations get us most of the way.** Stopping after two iterations instead of three lowers the mean score by just 0.020, for 62% of the cost and 55% of the training time.

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-iterations.svg %}</div><figcaption>Mean test AU-PRC of the model each run would have submitted after one, two and three iterations. The state machine starts stronger, especially with mid-range models; the skill closes most of the gap by the third iteration. Click a legend item to follow one line.</figcaption></figure>

**The skill is a lot cheaper.** The eighteen skill runs cost USD 53 and took 4.4 hours of training in total. The eighteen Agentomics-ML runs cost USD 141 and took 17 hours. Much of that is structural - a fresh model turn per stage means sending the context again every time. The skill's runs made 890 model calls between them, while the Agentomics-ML runs made 3,590.

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-cost.svg %}</div><figcaption>Total model fees and training time across each method's 18 runs. Hover or tap a bar for the per-run averages by model tier.</figcaption></figure>

Per run, the picture is more interesting than the totals. Cost spans more than three orders of magnitude, from a few cents to over USD 70, and past a point it buys surprisingly little. DeepSeek V4.1 Flash with Agentomics-ML scored 0.907 for 34 cents, the same as runs which cost a hundred times more.

<figure class="fig"><div class="fig-scroll">{% include figs/skill-sm-costscore.svg %}</div><figcaption>What every run cost against how well it scored; none and high are the reasoning settings. Up and to the left is good value. Hover or tap a mark for its cost, time and number of model calls; click a legend item to pick out one series.</figcaption></figure>

So what is the practical takeaway? **Give a strong reasoning model a skill and a two-iteration budget, and keep the state machine for mid-range models**, or for when the first try has to be right.

## The fine print

Before we wrap up, here are the weaknesses, in plain view:

- **One run per configuration.** Runs of the same setup vary. Agentomics-ML's own five GPT-4.1 runs on this dataset spread by 0.033. Differences of a few hundredths between single runs are directions, not results.
- **Nine runs were repeated** with a second version of the harness, after their first scores were known. Two had stopped after two iterations and two scored far higher on validation than on test (the random validation split shares target sites with training). One had been finished by hand and one result simply looked wrong. With the original nine runs in their place, the state machine is ahead in 9 match-ups instead of 7 (p = 0.12).
- **Some runs were finished by hand.** In 10 of the original 27 runs (9 of them Agentomics-ML runs) the run stopped before predicting on the test set. For these I ran the selected model's own inference script on the test inputs. The model and its selection are the run's own.
- **One task, nine models, one provider.** This is mostly down to cost - the 36 runs came to about USD 194 in model fees.

A real answer needs repeated runs and more tasks. This is a first look.

## Writing skills that hold up

If you are writing a skill for anything with a lot of steps, these are the things we would carry over:

1. Put the handful of rules that must never break at the top, in plain words, with the reason for each.
2. Let scripts compute anything that matters. Agents are good at doing work and less good at reporting it accurately.
3. Keep what must stay unseen out of reach, and hand it over at the end yourself.
4. Give the agent a place to write down its mistakes, and tell it to read them before planning.
5. Do not throw away the harness just yet. For smaller models, and for first attempts, enforced structure still earns its keep.

None of this would exist without the team which built Agentomics-ML. The state machine in this comparison is their work. You can read about it in the [Bioinformatics paper](https://doi.org/10.1093/bioinformatics/btag250) or try it from [GitHub](https://github.com/BioGeMT/agentomics-ml) with `pip install agentomics`.

As always, stay safe, keep hacking!

{% include figs/interact.html %}
