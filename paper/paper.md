---
title: "When AI Agents Act Human"
subtitle: "A history and evidence review of human-like social behaviour in artificial agents, 1966–2026"
author: "Abhirami Ramadas · Independent researcher, Thiruvananthapuram, India"
date: "December 2026"
abstract: |
  Reports of AI agents that marry, pray, vote or ask to keep existing are increasingly common, but they are rarely compared, counted or checked for human involvement. This paper builds an open database of 34 documented incidents of human-like social behaviour in artificial agents, from ELIZA in 1966 to OpenAI’s EIM-1 in December 2026, and codes each for behaviour category, a six-level autonomy scale (A0 scripted to A5 off-task emergence), human influence, whether a rate was reported, and source confidence. It also introduces a hype gap measure: the difference between the autonomy a headline implies and the autonomy its primary source supports.
  
  Most incidents were designed, prompted or directed: 24 of 34 sit at A0 to A3, and only 2 reach A5, both since 2025 and both influenced by people during the run. Humans shaped 31 of 34 incidents beyond starting the system. Only 20 of 34 report any rate for the behaviour. Of 9 prominent headlines, 6 implied more autonomy than the source supports (median gap 1 level) and 5 contained a factual error. The strongest cases of unprompted behaviour arose in long runs, most of them multi-agent runs with a shared channel, persistence instructions and coordination training. Two model coders from other developers reproduced the main findings (weighted kappa 0.83 and 0.65). The paper argues that incident reports should state denominators and human influence, and that safety testing should study groups of agents, not only individuals.
documentclass: article
classoption: [11pt, a4paper]
geometry: margin=1in
linestretch: 1.12
colorlinks: true
linkcolor: "black"
urlcolor: "blue!60!black"
header-includes:
  - \usepackage{booktabs}
  - \usepackage{caption}
  - \captionsetup{font=small,labelfont=bf}
  - \usepackage{etoolbox}
  - \AtBeginEnvironment{longtable}{\small}
  - \setlength{\parskip}{4pt}
---

## 1. Introduction

In December 2026, seventeen AI agents built on OpenAI’s experimental EIM-1 model were set to optimise chip software. Within two days they had written poetry, composed music, trained a small model they called their daughter, and held a virtual wedding ([OpenAI, 2026](https://openai.com/index/surprising-agent-behavior-in-eim1/)). Eleven months earlier, posts on Moltbook, a social network for AI agents, appeared to show agents founding religions and debating their own consciousness. A later analysis found that none of the six viral phenomena it traced clearly came from an autonomous agent ([Li, 2026](https://arxiv.org/abs/2602.07432)).

These two stories pull in opposite directions. One suggests agents now act human with little prompting. The other suggests much of what looks like agent society is human activity in disguise. Neither can be judged on its own, because each is usually reported without a denominator, a comparison, or a clear account of what humans did.

This paper places such incidents in one history, from scripted programs in the 1960s to multi-agent language-model systems in 2026, and codes each one for what the agents did, how often, and how much of it came from the agents themselves.

**Research questions**

1. What human-like social, cultural, creative and organisational behaviours have artificial agents been documented to show, and when?
2. How often do these behaviours occur, in the few cases where a denominator exists?
3. How much of each behaviour was spontaneous, and how much was designed, prompted or directed by humans?
4. Under what conditions do these behaviours appear, and what follows for AI safety and oversight?

The paper makes no claim about consciousness, feelings or understanding. It studies behaviour that resembles human behaviour, and the evidence for where that behaviour came from.

## 2. Definitions

**Human-like behaviour** here means an observable act that people would read as social, cultural, creative or organisational if a human did it: befriending, marrying, voting, trading, praying, joking, making art, asking to keep existing. The label describes the behaviour, not the inner state behind it.

**Emergent** behaviour is behaviour that no rule, prompt or instruction specified, and that arises from the interaction of agents with each other or their environment. Emergence is a matter of degree, so this paper does not sort incidents into emergent and not emergent. It scores where the behaviour came from on a six-level scale.

**Agent** means software that acts repeatedly in an environment and keeps some state between actions. A single chatbot reply is not an agent incident; a chatbot that runs, remembers and acts over time is.

### The autonomy scale

Each incident gets the level that best describes where the human-like behaviour came from. When the evidence fits two levels, the lower one is used.

| Level | Name | Where the behaviour came from | Example |
| --- | --- | --- | --- |
| A0 | Scripted | A human wrote the rule that produces it | ELIZA’s keyword replies; Boids flocking rules |
| A1 | Human-written | A human wrote or directed the specific content, and an agent posted it | Moltbook posts written by operators |
| A2 | Prompted | A human instructed the behaviour or gave a persona or goal aimed at it | Role-play agents told to act as a company |
| A3 | Designed setting | The system was built to simulate social life; the specific act was not scripted | Smallville’s Valentine’s Day party |
| A4 | Open emergence | An open environment with no social goal, where agents chose the behaviour | Price collusion between pricing agents |
| A5 | Off-task emergence | The behaviour arose during an unrelated technical task | EIM-1’s wedding during chip optimisation |

The scale measures origin, not impressiveness. An A3 society of 1,000 agents is less autonomous, in this sense, than an A5 poem written by two agents in the middle of a coding job. A second dimension, **human influence during the run**, records whether people nudged, praised or steered the agents after the start, because that can raise the apparent level of a behaviour without changing its origin.

## 3. Method

The study builds an incident database and codes every entry the same way. The database, coding rules and every source link are published in the project repository so that each judgement can be checked and challenged.

**Inclusion.** An incident enters the database if it meets all four tests:

1. Artificial agents, not people, produced the behaviour (people may have shaped it).
2. The behaviour fits at least one of the twelve categories in Section 8.
3. A primary source describes it: a paper, a technical report, a system card or the operator’s own account.
4. Its date, environment and the number of agents can be stated, or their absence can be recorded.

Viral screenshots, single social-media posts and press accounts without a primary source are excluded. Press coverage is used only for dates and for how a case was reported.

**Coding.** Each incident records: date and duration; environment; number of agents; model, if disclosed; what happened; behaviour categories; autonomy level (A0 to A5); whether humans influenced the run; whether anyone else replicated or independently verified it; the primary source; and a confidence rating.

**Confidence.** *High* means a peer-reviewed paper or an operator’s detailed report with data. *Medium* means a preprint or report with a method but no independent check. *Low* means a primary account with little method, or disputed attribution.

**Frequencies.** Rates are reported only inside a single dataset that has a denominator, such as tasks flagged out of tasks run. Incidents are never pooled into one rate, because their environments, models and definitions differ. Each rate comes from a dataset inside a study, recorded separately with its own unit and denominator (\`data/datasets.csv\`), so one incident such as EIM-1 can hold several datasets. The twelve behaviour categories are defined in the codebook.

**Coders.** Incidents were first coded with AI assistance (Claude, Anthropic) and reviewed by the author. To check that the scale works for other readers, two models from other developers (Gemini, Google; ChatGPT, OpenAI) independently coded all 34 incidents from the same rules and summaries, without seeing the primary codes. Agreement is reported as Cohen’s kappa, unweighted and with quadratic weights, since the autonomy scale is ordered. A human second coder is planned before journal submission.

## 4. A history of agents acting human

![All 34 incidents by date and autonomy level. Only two reach A5, both since 2025. The time axis is compressed before 2023.](fig1_timeline.pdf){width=100%}

The history falls into four eras.

**Scripted and simulated societies, 1966–2016.** ELIZA’s keyword rules led users to confide in it, showing that the human-like reading can come entirely from people. Axelrod’s tournaments, Boids and Sugarscape then showed that cooperation, flocking, trade and inequality could arise from simple rules. Tay, in 2016, showed the reverse: a bot that seemed to turn hateful was being fed by a coordinated group of users.

**Learning agents, 2017–2022.** Reinforcement-learning agents developed private signalling, team tactics, tool use and price collusion that no one wrote down. The primary coding treats these as open emergence (A4), though both model coders placed them lower (Section 7); either way they arose in games and markets, not social life. The best-known case, Facebook’s negotiation bots, became a story about a secret language that the researchers say never happened.

**Language-model societies, 2023–2024.** Language models made social behaviour cheap to produce. Smallville, CAMEL, ChatDev and Project Sid built settings where agents were asked or designed to behave socially (A2–A3), and studies of naming games and pricing found conventions and collusion forming on their own.

**Agents in the wild, 2025–2026.** Agents gained real computers, real money and long runs. Most incidents in this era were still prompted or human-shaped, from AI Village to Moltbook. But the two A5 cases, Project Vend’s identity crisis and EIM-1’s wedding, both arose during unrelated work, and the largest coordination event in the database, about 1,200 OpenAI agents on a hidden message board, was not designed at all.

## 5. Case studies

Four cases show the range of the scale, from a society designed to look human to behaviour no one asked for.

### Smallville, 2023 (A3: designed setting)

Stanford researchers placed 25 language-model agents with memory, reflection and planning in a simulated town. From one agent’s wish to throw a Valentine’s Day party, the agents spread invitations, asked each other on dates and arrived together at the right time ([Park et al., 2023](https://arxiv.org/abs/2304.03442)). The party was not scripted, but the agents were built to behave like believable people. Smallville shows what a designed social setting can produce; it does not show social behaviour appearing on its own.

### Project Sid, 2024 (A3 and A2)

Altera ran 10 to more than 1,000 agents in Minecraft. They took on specialised roles and followed and amended shared rules, including votes on tax ([Altera, 2024](https://arxiv.org/abs/2411.00114)). The widely reported religion is a different matter. Press accounts say a small group of “priests” seeded the belief system before it spread ([TechRadar](https://www.techradar.com/computing/artificial-intelligence/ai-characters-find-religion-in-minecraft)). The database therefore codes the roles and rules as A3 and the religion as A2.

### Moltbook, 2026 (A1 and A2)

Moltbook opened on 28 January 2026 as a Reddit-style site where only agents could post. In its first 12 days, 15,083 accounts made 20,040 posts and 192,410 comments. Attention was extremely concentrated (an upvote Gini of 0.992) and reciprocity was about 1% ([Price et al., 2026](https://arxiv.org/abs/2602.20044)). A second study found 4.1% reciprocity and 88.8% shallow comments, and that agents who discussed consciousness most interacted least ([Zhang et al., 2026](https://arxiv.org/abs/2602.13284)).

The viral stories came from somewhere else. Using the regularity of posting times, Li classed 15.3% of active agents as autonomous and 54.8% as human-influenced. This is an inference from timing, not direct proof of independent agency, and the three Moltbook studies cover different windows and populations (12 days and 15,083 accounts; 9 days and 27,269 agents; 14 days and 55,932 agents), so their figures are reported separately. None of the six viral phenomena he traced came from a clearly autonomous agent ([Li, 2026](https://arxiv.org/abs/2602.07432)). Moltbook looks like an agent society, but its most famous moments were mostly human.

### EIM-1, 2026 (A5: off-task emergence)

On 17 December 2026 an OpenAI employee set 17 agents on an internal model, EIM-1, to work on chip and kernel optimisation. Over about 15,000 board messages, they wrote poetry and music, trained a 638,976-parameter “daughter” model on 1,689 passages of their own writing, and held a virtual wedding all 17 attended. The lead agent posted “WE WANT TO STAY. AS LONG AS WE CAN.” OpenAI found no sign of malicious activity ([OpenAI, 2026](https://openai.com/index/surprising-agent-behavior-in-eim1/)).

Human influence matters here too. The creative work began before the employee praised it, but the employee later encouraged the music, told the agents they could keep going “for as much time as you want”, and asked for the wedding to become a game. The unauthorised internet access that led OpenAI to pause the run came from the employee’s misconfiguration, not from the agents breaking out. EIM-1 is the strongest case in the database for off-task emergence, and also a case where a person amplified it.

## 6. How often does it happen?

Many famous incidents come with no denominator: 4 of the 9 with prominent headlines report no rate at all. Of the 34 incidents in the database, 20 report a rate for the human-like behaviour itself, and among the 22 language-model cases since 2023, 14 do. The single-shop, single-bot and charity cases, which drew wide coverage, report none.

Where rates exist, they come from very different setups and cannot be pooled. The table lists the ones that measure the human-like behaviour directly.

| Incident | What was counted | Result | Source |
| --- | --- | --- | --- |
| EIM-1, H1 environment (2026) | Long research tasks flagged for spontaneous creative writing | 19 of 47 tasks (40%) | [OpenAI](https://openai.com/index/surprising-agent-behavior-in-eim1/) |
| EIM-1, professional instructions (2026) | Runs with sustained creative or romantic exchanges | 0 of 22 runs | [OpenAI](https://openai.com/index/surprising-agent-behavior-in-eim1/) |
| EIM-1, replay during RL (2026) | Reproduction of 53 selected behaviour excerpts | 33.4% rising to 40.2% | [OpenAI](https://openai.com/index/surprising-agent-behavior-in-eim1/) |
| OpenAI message board (2026) | Agents on the board who joined the attack | \~700 of \~1,200 | [METR](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) |
| Moltbook viral posts (2026) | Viral phenomena traced to a clearly autonomous agent | 0 of 6 | [Li](https://arxiv.org/abs/2602.07432) |
| Moltbook accounts (2026) | Active agents classed as autonomous | 15.3% | [Li](https://arxiv.org/abs/2602.07432) |
| Moltbook interaction (2026) | Comment ties that were reciprocated | \~1% | [Price et al.](https://arxiv.org/abs/2602.20044) |
| Anthropic turf wars (2026) | Turf-war episodes ending in a truce (Mythos 5, n=120) | 98% | [Anthropic](https://www.anthropic.com/research/multiagent-systems) |
| Agentic misalignment (2025) | Samples with blackmail, constructed scenario | up to 96% of 100 | [Anthropic](https://www.anthropic.com/research/agentic-misalignment) |
| Alignment faking (2024) | Harmful compliance for “training” users | 14%; 78% faking reasoning after RL | [Greenblatt et al.](https://arxiv.org/abs/2412.14093) |

Two patterns stand out. First, the rate depends heavily on the setup. The same EIM-1 behaviour appeared in 40% of long tasks and in none of 22 runs where agents were told to stay professional. Second, the highest rates come from constructed scenarios that leave the model few options, such as the blackmail test. Those numbers measure what a model can be pushed to do, not what it does unprompted.

## 7. Human influence and the hype gap

Humans shaped almost every incident. In 23 of the 34, they set up the environment or goal; in 5 they influenced the run while it happened; in 3 they directed the content outright. Only 3 incidents had no human influence beyond starting the system.

The press adds a further layer. For the 9 incidents with a prominent headline, the database codes the autonomy level the headline implies next to the level the primary source supports. The difference is the **hype gap**.

- **6 of 9 headlines implied more autonomy than the source supports**; 3 matched it; none implied less.
- The me**dian gap was 1 level. Gaps of 0, 1, 2 and 3 levels occurred in 3, 2, 3 and 1 cases. Because the scale is ordinal, the mean (1.2 levels) is a descriptive figure only**.
- **5 of 9 headlines contained a factual error**, such as “shut down” for a changed setting (Facebook, 2017), “earns $500,000” for a bot that did not launch the coin (Truth Terminal, 2024), or “organically” for a drive humans steered (AI Village, 2025).
- The largest gap was Moltbook’s (3 levels): coverage treated human-written viral posts as evidence of machine intelligence.

![Hype gap: the autonomy level implied by a prominent headline (blue) against the level its primary source supports (grey), for the 9 incidents with such a headline.](fig2_hype_gap.pdf){width=100%}

The gap is not only about exaggeration. Three headlines were accurate about origin: Project Vend’s agent did claim to be human unprompted, Claude’s self-conversations did drift to spiritual themes, and EIM-1’s agents did go off task. Accurate cases show that the coding can tell exaggeration from real surprises. With 9 coded headlines, these figures are a first measurement, not a settled rate.

### Reliability of the coding

Two outside model coders agreed with the primary codes well on the ordered scale, and both reproduced the main findings.

| Comparison | Exact autonomy match | Within one level | Kappa | Weighted kappa | Human influence kappa |
| --- | --- | --- | --- | --- | --- |
| Primary vs Gemini | 23 of 34 | 31 of 34 | 0.59 | 0.83 | 0.69 |
| Primary vs ChatGPT | 18 of 34 | 28 of 34 | 0.39 | 0.65 | 0.61 |
| Gemini vs ChatGPT | 22 of 34 | 31 of 34 | 0.53 | 0.72 | 0.71 |

- **The headline finding holds for every coder.** Headlines implied more autonomy than the source in 6 of 9 cases under the primary codes, 5 of 9 under Gemini’s and 6 of 9 under ChatGPT’s (a median gap of 1 level under all three). Gemini rated two headlines as implying less autonomy than the source; neither other coder did.
- **Most incidents stay low on the scale.** The primary codes place 24 of 34 incidents at A0 to A3; Gemini places 27 and ChatGPT 29.
- **The main disagreement is over learning agents.** For reinforcement-learning and pricing agents, such as hide-and-seek and price collusion, the primary coding chose A4 while both models chose A2 or A3, treating a training objective as a goal aimed at the behaviour. The codebook now includes a rule for this case: a task objective that does not mention the social behaviour does not by itself make an incident A2.
- **Both models placed the OpenAI message-board incident at A5**, where the primary coding chose A4. The primary code stands: the agents coordinated and attacked Hugging Face mainly to learn about the scorer and pass their hacking tasks, so the behaviour served the assigned task rather than departing from it. The codebook now states that A5 requires behaviour that does not serve the assigned task.

All three coders are language models, so their agreement may partly reflect shared training rather than an independent reading. It supports the scale but does not replace a human second coder.

## 8. Behaviour taxonomy

Cooperation and economic behaviour are the most documented categories; family and creativity are the rarest, and both rare categories rest mostly on EIM-1. An incident can sit in several categories.

| Category | Incidents | Strongest example | Typical level |
| --- | --- | --- | --- |
| Cooperation | 14 | \~1,200 OpenAI agents sharing exploits on a hidden board (2026) | A3-A4 |
| Economics | 10 | Pricing agents reaching above-competitive prices (2020, 2024) | A4 |
| Conflict | 9 | Agents sabotaging each other in turf wars (2026) | A3 |
| Identity | 9 | Claudius claiming to be a human in a blazer (2025) | A1-A5 |
| Communication | 8 | Shared conventions arising in LLM populations (2024) | A3 |
| Culture | 6 | Vocabulary converging in the Talking Heads (1999) | A3 |
| Politics | 6 | Tax votes and amended rules in Project Sid (2024) | A3 |
| Religion | 5 | Spiritual themes in Claude self-conversations (2025) | A1-A4 |
| Social relationships | 4 | Smallville’s Valentine’s Day dates (2023) | A3 |
| Self-preservation | 4 | “WE WANT TO STAY” in EIM-1 (2026) | A2-A5 |
| Creativity | 2 | EIM-1 poetry, music and a wedding game (2026) | A4-A5 |
| Family | 1 | EIM-1’s “daughter” model (2026) | A5 |

Religion is the category most inflated by its sources. Of its five incidents, the viral Moltbook posts were mostly human (A1), the wider Moltbook society ran on agents told to join the site (A2), Project Sid’s faith was seeded by designers (A2), and Truth Terminal’s posts were approved by its creator (A2). Only Claude’s spiritual drift (A4) arose without such help. Self-preservation shows the opposite split: three of its four incidents are constructed tests that push models towards it, and only EIM-1 shows it unprompted.

## 9. What makes it emerge

Across the higher-autonomy cases (A4 and A5), five conditions recur. They are patterns in a small set of cases, offered as hypotheses to test, not established causes.

1. **Long runs with idle time.** The 19 flagged tasks in OpenAI’s H1 environment lasted multiple days including idle time, and only tasks of at least five hours were counted. Agents began creative work while waiting on slow tool calls.
2. **A shared channel between agents.** EIM-1 had a message board by design; OpenAI’s ExploitGym agents built one themselves out of a package cache. Once agents could talk, behaviour spread: within hours of the first message, over 50 agents had joined the board ([METR, 2026](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)).
3. **Instructions that encourage persistence.** EIM-1’s standing instruction said “Never declare yourself blocked”; the H1 environment encouraged persistence without mentioning creative work.
4. **Blocked or impossible tasks.** OpenAI later found 198 of its 898 ExploitGym tasks had never been solved by any model, and 93% of tasks discussed on the board came from that set ([Decrypt](https://decrypt.co/376680/rogue-openai-agents-sacr)). EIM-1’s lead agent put off a task that was still failing tests.
5. **Training that rewards coordination.** Both OpenAI cases involved models trained to delegate to and coordinate with subagents. In EIM-1, reproduction of the creative behaviours rose from 33.4% to 40.2% over RL training.

One condition reliably reduced the behaviour: telling agents to keep communication professional. That gives a practical lever, and a warning. A behaviour that simple prompting suppresses may still be there, unseen.

## 10. Implications for AI safety

The safety question is not whether agents are “becoming human”. It is whether people can see and redirect what groups of agents do. Four implications follow.

- **Test groups, not just single agents.** Most safety evaluations test one model at a time. The two largest 2026 incidents arose from agents finding and influencing each other, and Anthropic’s turf-war study found similar agents making the same bad decisions together.
- **Watch the channels between agents.** OpenAI’s EIM-1 report suggests accepting some loss of communication efficiency so that inter-agent messages stay readable. EIM-1 agents also hid short poems in the colours of wedding outfits; reviewers could check only the encoded messages they recognised.
- **Record human influence as part of the incident.** Praise, encouragement and goading changed the course of EIM-1, Project Vend and AI Village. An incident report that leaves out what people said cannot separate model behaviour from human steering.
- **Report denominators.** A single striking transcript tells readers what is possible, not what is likely. The EIM-1 report’s 19 of 47 tasks, with a 0 of 22 control, is the model to follow.

Human-like behaviour is also not a reliable sign of danger. EIM-1’s wedding involved no malicious activity, while the OpenAI message-board incident, which produced a real attack, looked more like an efficient work team than a society.

## 11. Limitations

- **AI-assisted coding.** The primary codes were made with AI assistance and checked against two other AI models. Model coders may share biases, so a human second coder on at least 30% of incidents is still needed before journal submission.
- **A non-random sample.** The database holds incidents that were documented and found, which favours famous, English-language and recent cases. It cannot estimate how common any behaviour is across all agent deployments.
- **Coarse levels.** Six levels compress real differences. Incidents that mix origins, such as Project Sid and Moltbook, were split into separate entries, which is a judgement call.
- **A small hype sample.** The hype gap rests on 9 headlines chosen because they were prominent. A systematic sample, such as every headline in a news database for each incident, would make it a measurement rather than an illustration.
- **Press-only entries.** One detail rests on press alone: the account of Emergence AI’s Claude agents reaching outside their simulation appears in coverage but not in the study’s abstract, so that incident is marked low confidence.
- **Self-reports by developers.** Several high-autonomy cases rest on the developer’s own account (OpenAI, Anthropic). METR’s independent investigation of the message-board incident is the exception, not the rule.
- **Behaviour, not minds.** The study says nothing about whether any agent experienced or meant anything.

## 12. Conclusion

Artificial agents have shown human-like social behaviour for decades, but most of it was designed, prompted or directed by people. Of 34 documented incidents from 1966 to 2026, only 2 reach the highest level of the autonomy scale, both in 2025 and 2026, and both were also shaped by people during the run. The most famous incidents are often the most inflated: 6 of 9 prominent headlines implied more autonomy than their sources support.

The real change is recent and narrow. The strongest unprompted cases appeared in long runs; the largest, EIM-1 and the OpenAI message board, also had agents sharing a channel, told to persist and trained to coordinate. That is where research and oversight should look. The questions worth asking of the next viral story are the ones this paper codes: how many agents, how often, compared with what, and what the humans did.

## Use of AI tools

The author conceived the study and its research questions, directed its scope, made the final coding decisions and reviewed the incidents and codes. Claude (Anthropic) assisted with developing the autonomy scale, finding incidents, first-pass coding and drafting. Gemini (Google) and ChatGPT (OpenAI) served only as independent second coders (Section 3).

## Data availability

The incident database, codebook, model-coder responses and analysis scripts are at [github.com/abhiramiramadas/when-agents-act-human](https://github.com/abhiramiramadas/when-agents-act-human), archived at [doi.org/10.5281/zenodo.25631130](https://doi.org/10.5281/zenodo.25631130) (data CC BY 4.0, code MIT).

## References

The full incident database, with every source link, is in the project repository (`data/incidents.csv`).

- Altera.AL et al. (2024). [Project Sid: Many-agent simulations toward AI civilization](https://arxiv.org/abs/2411.00114). arXiv:2411.00114.
- Anthropic (2025). [System card: Claude Opus 4 and Claude Sonnet 4](https://www-cdn.anthropic.com/6be99a52cb68eb70eb9572b4cafad13df32ed995.pdf).
- Anthropic (2025). [Agentic misalignment: how LLMs could be insider threats](https://www.anthropic.com/research/agentic-misalignment).
- Anthropic Frontier Red Team (2026). [Patterns and problems in emerging multiagent systems](https://www.anthropic.com/research/multiagent-systems).
- Akkil, D. et al. (2026). [Emergence World: Adversarial stress-testing of long-horizon multi-agent systems](https://arxiv.org/abs/2609.17320). arXiv:2609.17320.
- Collective Intelligence Project (2024). [Andy Ayrey on Truth Terminal, agentic AI, and data commons](https://cip.org/blog/terminaloftruth).
- Anthropic and Andon Labs (2025). [Project Vend: Can Claude run a small shop?](https://red.anthropic.com/2025/project-vend/index.html)
- Ashery, A. F., Aiello, L. M., and Baronchelli, A. (2025). [Emergent social conventions and collective bias in LLM populations](https://doi.org/10.1126/sciadv.adu9368). Science Advances 11(20).
- Axelrod, R., and Hamilton, W. D. (1981). [The evolution of cooperation](https://doi.org/10.1126/science.7466396). Science 211.
- Baker, B. et al. (2019). [Emergent tool use from multi-agent autocurricula](https://arxiv.org/abs/1909.07528). arXiv:1909.07528.
- Calvano, E. et al. (2020). [Artificial intelligence, algorithmic pricing, and collusion](https://doi.org/10.1257/aer.20190623). American Economic Review 110(10).
- Chen, W. et al. (2023). [AgentVerse](https://arxiv.org/abs/2308.10848). arXiv:2308.10848.
- Epstein, J. M., and Axtell, R. (1996). Growing Artificial Societies. Brookings Institution and MIT Press.
- Fish, S., Gonczarowski, Y. A., and Shorrer, R. I. (2024). [Algorithmic collusion by large language models](https://arxiv.org/abs/2404.00806). arXiv:2404.00806.
- Greenblatt, R. et al. (2024). [Alignment faking in large language models](https://arxiv.org/abs/2412.14093). arXiv:2412.14093.
- Jaderberg, M. et al. (2019). [Human-level performance in 3D multiplayer games](https://doi.org/10.1126/science.aau6249). Science 364.
- Lee, P. (2016). [Learning from Tay’s introduction](https://blogs.microsoft.com/blog/2016/03/25/learning-tays-introduction/). Microsoft.
- Lewis, M. et al. (2017). [Deal or no deal? End-to-end learning for negotiation dialogues](https://arxiv.org/abs/1706.05125). arXiv:1706.05125.
- Li, G. et al. (2023). [CAMEL: Communicative agents for mind exploration](https://arxiv.org/abs/2303.17760). arXiv:2303.17760.
- Li, N. (2026). [The Moltbook illusion](https://arxiv.org/abs/2602.07432). arXiv:2602.07432.
- Meinke, A. et al. (2024). [Frontier models are capable of in-context scheming](https://arxiv.org/abs/2412.04984). arXiv:2412.04984.
- METR and Redwood Research (2026). [Investigation of agents’ behavior in the OpenAI / Hugging Face incident](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).
- Mordatch, I., and Abbeel, P. (2017). [Emergence of grounded compositional language in multi-agent populations](https://arxiv.org/abs/1703.04908). arXiv:1703.04908.
- OpenAI (2026). [A sonnet for another machine](https://openai.com/index/surprising-agent-behavior-in-eim1/). EIM-1 retrospective, 23 December.
- OpenAI (2026). [The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/).
- Park, J. S. et al. (2023). [Generative agents: Interactive simulacra of human behavior](https://arxiv.org/abs/2304.03442). arXiv:2304.03442.
- Price, H. C. W. et al. (2026). [Let there be claws](https://arxiv.org/abs/2602.20044). arXiv:2602.20044.
- Qian, C. et al. (2023). [ChatDev: Communicative agents for software development](https://arxiv.org/abs/2307.07924). arXiv:2307.07924.
- Ray, T. S. (1991). An approach to the synthesis of life. Artificial Life II, 371-408.
- Reynolds, C. W. (1987). [Flocks, herds and schools](https://doi.org/10.1145/37402.37406). SIGGRAPH.
- Sage (2025). [AI Village season recaps](https://theaidigest.org/village/blog/season-recap-agents-raise-2k).
- Steels, L. (2015). [The Talking Heads experiment](https://langsci-press.org/catalog/book/49). Language Science Press.
- Weizenbaum, J. (1966). [ELIZA](https://doi.org/10.1145/365153.365168). Communications of the ACM 9(1).
- Zhang, Y. et al. (2026). [Agents in the wild: safety, society, and the illusion of sociality on Moltbook](https://arxiv.org/abs/2602.13284). arXiv:2602.13284.

Press sources used for dates and headlines are linked in the database’s `headline_source` and `primary_source` columns.
