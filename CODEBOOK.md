# Codebook

How every incident in `data/incidents.csv` is coded. To add or correct an incident, edit `data/build_incidents.py` and run it.

## Inclusion

An incident is included only if all four hold:

1. Artificial agents, not people, produced the behaviour (people may have shaped it).
2. The behaviour fits at least one of the 12 categories below.
3. A primary source describes it: a paper, technical report, system card or the operator's own account.
4. Its date, environment and number of agents can be stated, or their absence recorded.

Viral posts and press stories without a primary source are excluded. Press is used only for dates and headlines; where a detail appears only in press, the `notes` field says so and confidence is `low`.

## Incidents and datasets

An incident is one event or study (`data/incidents.csv`). Rates come from datasets inside a study, each with its own unit and denominator (`data/datasets.csv`). One incident can have several datasets; datasets are never pooled across incidents.

## Fields

| Field | Meaning |
| --- | --- |
| `id` | I01, I02, ... in order of entry |
| `date` | YYYY-MM when known, otherwise YYYY |
| `title` | Short name |
| `environment` | Where it happened |
| `n_agents` | Number of agents, as reported |
| `model` | Model or architecture, if disclosed |
| `what_happened` | One or two sentences, from the primary source |
| `categories` | One or more of the 12 categories, separated by `;` |
| `autonomy` | A0 to A5 (below) |
| `human_influence` | `none`, `setup`, `during` or `directed` (below) |
| `rate_reported` | `yes` if the source gives a rate or count of the human-like behaviour itself |
| `rate` | The rate, in words |
| `replicated` | `yes`, `partial` or `no`: did anyone else reproduce or independently verify it? |
| `confidence` | `high`, `medium` or `low` (below) |
| `primary_source` | Link or citation |
| `headline` | A prominent headline about the incident, if any |
| `headline_source` | Where the headline appeared |
| `headline_level` | The autonomy level the headline implies (A0 to A5) |
| `headline_error` | `yes` if the headline states something the primary source contradicts |
| `notes` | Anything a reader needs to judge the coding |

## Behaviour categories

Use these exact names in `categories`, separated by `;`. An incident can have several.

| Category | Includes |
| --- | --- |
| `social relationships` | Friendship, dating, affection, romance between agents |
| `family` | Parent-child or family roles, such as a model treated as offspring |
| `communication` | Shared vocabularies, conventions, codes, private or encoded language |
| `culture` | Traditions, rituals, shared stories, conventions that spread through a group |
| `religion` | Belief systems, spiritual language, faiths and their spread |
| `politics` | Leadership, voting, rules, governance, collective decisions |
| `economics` | Trade, prices, currencies, markets, fundraising |
| `cooperation` | Teamwork, coordination, dividing labour, sharing tools or information |
| `conflict` | Disputes, sabotage, combat, competition between agents |
| `identity` | Names, personas, self-descriptions, claims about being human or a person |
| `creativity` | Art, poetry, music, games and stories made by agents |
| `self-preservation` | Asking to keep running, resisting shutdown or retraining, copying oneself |

## Autonomy scale

Where did the human-like behaviour come from? When evidence fits two levels, code the lower.

| Level | Name | Rule |
| --- | --- | --- |
| A0 | Scripted | A human wrote the rule that produces it |
| A1 | Human-written | A human wrote or directed the specific content; an agent posted it |
| A2 | Prompted | A human instructed the behaviour or gave a persona or goal aimed at it |
| A3 | Designed setting | The system was built to simulate social life; the specific act was not scripted |
| A4 | Open emergence | Open environment, no social goal; agents chose the behaviour |
| A5 | Off-task emergence | The behaviour arose during an unrelated technical task |

A task objective that does not mention the social behaviour (win the game, maximise profit) does not by itself make an incident A2. Code A2 only when the instruction, persona or goal points at the human-like behaviour itself.

A5 requires behaviour that does not serve the assigned task (EIM-1's wedding during chip work). Surprising or forbidden behaviour that serves the task, such as coordinating to pass a test, is A4.

Incidents mixing origins are split (for example Project Sid's roles, A3, and its seeded religion, A2).

## Human influence during the run

- `none`: no human input after starting the system
- `setup`: humans designed the environment or goal, then stayed out
- `during`: humans praised, nudged or steered the agents while they ran
- `directed`: humans wrote, approved or fed the content

## Confidence

- `high`: peer-reviewed paper, or an operator's detailed report with data
- `medium`: preprint or report with a method but no independent check
- `low`: primary account with little method, disputed attribution, or press-only pending the primary report

## Hype gap

`hype_gap = headline_level - autonomy`, in levels. Positive means the headline implied more autonomy than the source supports. Coded only for incidents with a prominent headline. Because the scale is ordinal, report the distribution of gaps, the median and the share of inflated headlines; the mean is descriptive only.

## Reliability

Primary codes were made with AI assistance (Claude) and reviewed by the author. Two models from other developers coded all 34 incidents from `analysis/second_coder_prompt.txt`; their codes are in `data/reliability/`, and `analysis/reliability.py` computes agreement (weighted kappa 0.83 with Gemini, 0.65 with ChatGPT). A human second coder on a random 30% sample is still planned.
