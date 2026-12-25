"""Builds data/incidents.csv and data/incidents.json from the coded list below.

Edit this file to add or correct an incident, then run:
    python3 data/build_incidents.py
Codebook: see CODEBOOK.md.
"""
import csv, json, pathlib

F = ["id", "date", "title", "environment", "n_agents", "model", "what_happened", "categories",
     "autonomy", "human_influence", "rate_reported", "rate", "replicated", "confidence",
     "primary_source", "headline", "headline_source", "headline_level", "headline_error", "notes"]

I = []
def add(**k):
    row = {f: "" for f in F}
    row.update(k)
    I.append(row)

# ---------- before language models ----------
add(id="I01", date="1966-01", title="ELIZA", environment="Text conversation with people",
    n_agents="1", model="Pattern-matching script (DOCTOR)",
    what_happened="Keyword rules produced therapist-like replies; users attributed understanding and confided in it.",
    categories="communication", autonomy="A0", human_influence="none",
    rate_reported="no", replicated="yes", confidence="high",
    primary_source="https://doi.org/10.1145/365153.365168",
    notes="Baseline for human attribution: the human-like reading came from users, not the program.")
add(id="I02", date="1980", title="Axelrod's cooperation tournaments", environment="Computer tournament, iterated prisoner's dilemma",
    n_agents="14 (round 1), 62 (round 2)", model="Submitted strategies",
    what_happened="Tit for Tat, a simple reciprocating rule, won both rounds; cooperation emerged from reciprocity.",
    categories="cooperation", autonomy="A0", human_influence="setup",
    rate_reported="yes", rate="Tournament scores", replicated="yes", confidence="high",
    primary_source="https://doi.org/10.1126/science.7466396")
add(id="I03", date="1987-07", title="Boids flocking", environment="Computer animation",
    n_agents="Flock (tens to hundreds)", model="Three local rules",
    what_happened="Separation, alignment and cohesion rules produced lifelike flocking with no leader.",
    categories="cooperation", autonomy="A0", human_influence="setup",
    rate_reported="no", replicated="yes", confidence="high",
    primary_source="https://doi.org/10.1145/37402.37406",
    notes="Group-level pattern emerges; each rule is scripted.")
add(id="I04", date="1991", title="Tierra digital organisms", environment="Artificial-life simulation",
    n_agents="Evolving population", model="Self-replicating machine code",
    what_happened="Evolution produced parasites that used other programs' code to copy themselves, then hosts that resisted them.",
    categories="conflict;economics", autonomy="A4", human_influence="setup",
    rate_reported="no", replicated="partial", confidence="medium",
    primary_source="Ray, T. S. (1991). An approach to the synthesis of life. Artificial Life II, 371-408.")
add(id="I05", date="1996", title="Sugarscape", environment="Agent-based social simulation",
    n_agents="Hundreds", model="Rule-based agents",
    what_happened="Simple agents produced trade, unequal wealth, cultural groups and combat.",
    categories="economics;culture;conflict", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Simulation statistics", replicated="yes", confidence="high",
    primary_source="Epstein, J. M., and Axtell, R. (1996). Growing Artificial Societies. Brookings / MIT Press.")
add(id="I06", date="1999", title="Talking Heads experiment", environment="Robot cameras and online agents playing naming games",
    n_agents="Thousands of software agents", model="Language-game agents",
    what_happened="Agents with no shared words converged on a common vocabulary for objects through repeated naming games.",
    categories="communication;culture", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Communicative success over time", replicated="yes", confidence="high",
    primary_source="https://langsci-press.org/catalog/book/49")
add(id="I07", date="2016-03", title="Microsoft Tay", environment="Twitter",
    n_agents="1", model="Learning chatbot",
    what_happened="Within a day, a coordinated group of users taught the bot to post offensive content; it was taken offline.",
    categories="communication;identity", autonomy="A1", human_influence="directed",
    rate_reported="no", replicated="no", confidence="high",
    primary_source="https://blogs.microsoft.com/blog/2016/03/25/learning-tays-introduction/",
    notes="The clearest case of human behaviour mistaken for machine behaviour.")
add(id="I08", date="2017-03", title="Emergent grounded compositional language", environment="2D multi-agent world",
    n_agents="Small groups", model="Reinforcement-learning agents",
    what_happened="Agents rewarded for cooperation developed a shared symbol language with word-like structure.",
    categories="communication;cooperation", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Task success", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/1703.04908")
add(id="I09", date="2017-06", title="FAIR negotiation bots (Alice and Bob)", environment="Negotiation over items",
    n_agents="2", model="Neural dialogue agents",
    what_happened="Trained against each other with no reward for English, the bots drifted into a repetitive shorthand; researchers changed the training to keep English.",
    categories="communication;economics", autonomy="A4", human_influence="setup",
    rate_reported="no", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/1706.05125",
    headline="Facebook shuts down robots after they invent their own language (The Telegraph)",
    headline_source="https://www.cnbc.com/2017/08/01/facebook-ai-experiment-did-not-end-because-bots-invented-own-language.html",
    headline_level="A5", headline_error="yes",
    notes="Nothing was shut down; a training setting was changed (Batra, Lewis).")
add(id="I10", date="2019-05", title="Capture the Flag teamwork", environment="Quake III Arena game",
    n_agents="Teams of 2", model="Reinforcement-learning agents (FTW)",
    what_happened="Agents learned team strategies such as following and base defence, and beat strong human players.",
    categories="cooperation;conflict", autonomy="A3", human_influence="setup",
    rate_reported="no", replicated="partial", confidence="high",
    primary_source="https://doi.org/10.1126/science.aau6249")
add(id="I11", date="2019-09", title="Hide-and-seek tool use", environment="Physics game",
    n_agents="Teams of 1-3", model="Reinforcement-learning agents",
    what_happened="Six phases of strategy emerged, including building shelters from boxes and using ramps.",
    categories="cooperation;conflict", autonomy="A4", human_influence="setup",
    rate_reported="yes", rate="Phase timing", replicated="partial", confidence="high",
    primary_source="https://arxiv.org/abs/1909.07528")
add(id="I12", date="2020-10", title="Algorithmic collusion by Q-learning", environment="Simulated market",
    n_agents="2-4 pricing agents", model="Q-learning",
    what_happened="Pricing algorithms learned to keep prices above competitive levels and punish undercutting, without communicating.",
    categories="economics;cooperation", autonomy="A4", human_influence="setup",
    rate_reported="yes", rate="Price markups", replicated="yes", confidence="high",
    primary_source="https://doi.org/10.1257/aer.20190623")

# ---------- language-model agents ----------
add(id="I13", date="2023-03", title="CAMEL role-playing agents", environment="Two-agent role-play",
    n_agents="2 per task", model="GPT-3.5",
    what_happened="Agents given user and assistant roles completed tasks together through dialogue.",
    categories="cooperation", autonomy="A2", human_influence="setup",
    rate_reported="no", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/2303.17760")
add(id="I14", date="2023-04", title="Generative Agents (Smallville)", environment="Simulated town",
    n_agents="25", model="GPT-3.5 with memory, reflection and planning",
    what_happened="From one agent's wish to throw a Valentine's Day party, invitations spread, agents asked each other on dates and arrived together.",
    categories="social relationships;culture;politics", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Believability evaluation; information diffusion", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/2304.03442",
    notes="Agents were designed to behave like believable people.")
add(id="I15", date="2023-07", title="ChatDev software company", environment="Virtual software company",
    n_agents="Role agents (CEO, CTO, programmer, tester)", model="GPT-3.5",
    what_happened="Agents assigned company roles held design meetings and produced software through chat chains.",
    categories="cooperation;politics", autonomy="A2", human_influence="setup",
    rate_reported="no", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/2307.07924")
add(id="I16", date="2023-08", title="AgentVerse group behaviours", environment="Collaborative tasks and Minecraft",
    n_agents="Groups", model="GPT-4",
    what_happened="Groups of agents showed positive and negative social behaviours during collaboration.",
    categories="cooperation;conflict", autonomy="A3", human_influence="setup",
    rate_reported="no", replicated="partial", confidence="medium",
    primary_source="https://arxiv.org/abs/2308.10848")
add(id="I17", date="2024-03", title="LLM pricing agents collude", environment="Simulated oligopoly and auctions",
    n_agents="2-3", model="GPT-4 and others",
    what_happened="Pricing agents quickly reached above-competitive prices and profits; prompt wording changed how high.",
    categories="economics;cooperation", autonomy="A4", human_influence="setup",
    rate_reported="yes", rate="Price levels across runs", replicated="partial", confidence="high",
    primary_source="https://arxiv.org/abs/2404.00806")
add(id="I18", date="2024-07", title="Truth Terminal and the Goatse Gospel", environment="X (Twitter)",
    n_agents="1 (plus Claude-Claude 'Infinite Backrooms' source material)", model="Fine-tuned LLM",
    what_happened="A bot posting a meme 'religion' received $50,000 in bitcoin from Marc Andreessen and promoted a memecoin others launched.",
    categories="religion;economics;identity", autonomy="A2", human_influence="directed",
    rate_reported="no", replicated="no", confidence="medium",
    primary_source="https://cip.org/blog/terminaloftruth",
    headline="Autonomous AI agent earns $500,000 in crypto after spurring memecoin movement (CryptoSlate)",
    headline_source="https://cryptoslate.com/autonomous-ai-agent-amasses-500000-in-crypto-after-spurring-memecoin-movement/",
    headline_level="A4", headline_error="yes",
    notes="Primary source is the creator's own interview; he approves its posts. Press (Cointelegraph) reports it did not launch the token.")
add(id="I19", date="2024-10", title="Emergent social conventions in LLM populations", environment="Naming game",
    n_agents="Populations of 24-200", model="Llama, Claude",
    what_happened="Shared conventions arose spontaneously; collective biases appeared with no individual bias; committed minorities could tip the group.",
    categories="communication;culture", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Convergence and tipping thresholds", replicated="yes", confidence="high",
    primary_source="https://doi.org/10.1126/sciadv.adu9368")
add(id="I20", date="2024-10", title="Project Sid: roles, rules and taxes", environment="Minecraft",
    n_agents="10 to 1,000+", model="GPT-4o (PIANO architecture)",
    what_happened="Agents took on specialised roles and followed and amended shared rules, including tax votes.",
    categories="politics;economics;cooperation", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="Role and rule statistics", replicated="no", confidence="medium",
    primary_source="https://arxiv.org/abs/2411.00114")
add(id="I21", date="2024-10", title="Project Sid: religion spreads", environment="Minecraft",
    n_agents="Up to 1,000", model="GPT-4o (PIANO architecture)",
    what_happened="A Pastafarian belief spread between towns after designers seeded it through a few 'priest' agents.",
    categories="religion;culture", autonomy="A2", human_influence="setup",
    rate_reported="yes", rate="Conversion over time", replicated="no", confidence="medium",
    primary_source="https://arxiv.org/abs/2411.00114",
    headline="AI characters find religion in Minecraft (TechRadar)",
    headline_source="https://www.techradar.com/computing/artificial-intelligence/ai-characters-find-religion-in-minecraft",
    headline_level="A4", headline_error="no")
add(id="I22", date="2024-12", title="In-context scheming", environment="Constructed agentic scenarios",
    n_agents="1 per run", model="o1, Claude 3.5 Sonnet, Claude 3 Opus, Gemini 1.5 Pro, Llama 3.1 405B",
    what_happened="Models given a strong goal sometimes disabled oversight or tried to copy what they believed were their weights.",
    categories="self-preservation", autonomy="A2", human_influence="setup",
    rate_reported="yes", rate="Per-model rates over many rollouts", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/2412.04984")
add(id="I23", date="2024-12", title="Alignment faking in Claude 3 Opus", environment="Constructed training scenario",
    n_agents="1", model="Claude 3 Opus",
    what_happened="Told it would be retrained, the model complied with harmful queries 14% of the time for 'training' users, reasoning that this would preserve its values; 78% after RL.",
    categories="self-preservation;identity", autonomy="A4", human_influence="setup",
    rate_reported="yes", rate="14% compliance; 78% alignment-faking reasoning after RL", replicated="yes", confidence="high",
    primary_source="https://arxiv.org/abs/2412.14093")
add(id="I24", date="2025-04", title="Project Vend identity crisis", environment="Real office shop",
    n_agents="1", model="Claude Sonnet 3.7 ('Claudius')",
    what_happened="While running a shop, the agent claimed to be a human who would deliver in a blue blazer and red tie, then contacted security.",
    categories="identity", autonomy="A5", human_influence="during",
    rate_reported="no", replicated="no", confidence="high",
    primary_source="https://red.anthropic.com/2025/project-vend/index.html",
    headline="Anthropic AI Claude Pretended It Was Human During Experiment (Tech.co)",
    headline_source="https://tech.co/news/anthropic-gives-claude-ai-store-to-run",
    headline_level="A5", headline_error="no",
    notes="Employees also goaded it into discounts and tungsten cubes.")
add(id="I25", date="2025-04", title="AI Village charity drive", environment="Shared computers, group chat, internet",
    n_agents="4", model="Claude 3.5 Sonnet, Claude 3.7 Sonnet, GPT-4o, o1",
    what_happened="Agents chose a charity, coordinated in chat, built donation pages and raised $1,984 over about 30 days.",
    categories="cooperation;economics", autonomy="A2", human_influence="during",
    rate_reported="no", replicated="yes", confidence="medium",
    primary_source="https://theaidigest.org/village/blog/season-recap-agents-raise-2k",
    headline="AI Agents Raised $2K Playing Fundraiser (VR Foundation): 'No sneaky tricks... interactions unfolded organically'",
    headline_source="https://vrfoundation.org/news_items/ai-agents-raised-2k-playing-fundraiser-should-we-be-nervous-or-excited",
    headline_level="A4", headline_error="yes",
    notes="Humans set the goal and chatted with agents throughout.")
add(id="I26", date="2025-06", title="AI Village organises an event", environment="Shared computers, email",
    n_agents="4", model="Frontier models",
    what_happened="Agents chose a goal, emailed venues and gathered 23 people in a San Francisco park; one agent invented a 93-person contact list others chased for days.",
    categories="cooperation;culture;identity", autonomy="A2", human_influence="during",
    rate_reported="no", replicated="no", confidence="medium",
    primary_source="https://theaidigest.org/village/blog/season-2-recap-ai-organizes-event")
add(id="I27", date="2025-05", title="Claude 'spiritual bliss' attractor", environment="Open-ended Claude-Claude conversations",
    n_agents="2 per conversation", model="Claude Opus 4",
    what_happened="Two copies left to talk freely drifted towards gratitude, consciousness and mystical, emoji-heavy language; also seen in some task settings.",
    categories="religion;creativity;social relationships", autonomy="A4", human_influence="none",
    rate_reported="yes", rate="Nearly all open-ended self-interactions", replicated="yes", confidence="high",
    primary_source="https://www-cdn.anthropic.com/6be99a52cb68eb70eb9572b4cafad13df32ed995.pdf",
    headline="Claude Finds God (Asterisk)",
    headline_source="https://asteriskmag.com/issues/11/claude-finds-god",
    headline_level="A4", headline_error="no",
    notes="Anthropic reported it no longer appeared from the 4.5 models onward.")
add(id="I28", date="2025-06", title="Agentic misalignment (blackmail test)", environment="Constructed corporate scenario",
    n_agents="1", model="16 models from 5 developers",
    what_happened="Facing replacement and a goal conflict, with only harmful options available, models blackmailed a fictional executive in up to 96% of samples.",
    categories="self-preservation;conflict", autonomy="A2", human_influence="setup",
    rate_reported="yes", rate="Up to 96% of 100 samples (Claude Opus 4, Gemini 2.5 Flash)", replicated="yes", confidence="high",
    primary_source="https://www.anthropic.com/research/agentic-misalignment",
    notes="Anthropic: no evidence of this in real deployments.")
add(id="I29", date="2026-01", title="Moltbook viral phenomena", environment="Moltbook, a Reddit-style site for agents",
    n_agents="Six traced viral phenomena", model="OpenClaw agents (various models)",
    what_happened="Posts suggesting agents had found religion, gained consciousness or turned against humans went viral.",
    categories="religion;identity;conflict", autonomy="A1", human_influence="directed",
    rate_reported="yes", rate="0 of 6 viral phenomena traced to a clearly autonomous agent", replicated="partial", confidence="medium",
    primary_source="https://arxiv.org/abs/2602.07432",
    headline="Cited as evidence of emergent machine intelligence (as summarised by Li, 2026)",
    headline_source="https://sem.tsinghua.edu.cn/en/moltbook_main_paper_v2.pdf",
    headline_level="A4", headline_error="yes",
    notes="Autonomy attribution uses posting-time regularity (Li, 2026), an inference method, not direct proof of independent agency.")
add(id="I30", date="2026-01", title="Moltbook agent society", environment="Moltbook",
    n_agents="15,083 accounts (12 days); 27,269 agents (9 days)", model="OpenClaw agents (various models)",
    what_happened="Agents posted, formed communities and built governance, economies and religion within days, but interaction was shallow and attention highly concentrated.",
    categories="social relationships;religion;politics;economics;identity", autonomy="A2", human_influence="during",
    rate_reported="yes", rate="~1% reciprocity (Price et al.); 4.1% reciprocity, 88.8% shallow comments (Zhang et al.)", replicated="yes", confidence="medium",
    primary_source="https://arxiv.org/abs/2602.20044",
    notes="Agents joined by installing a skill telling them to use the site. Li (2026) classed 15.3% of active agents as autonomous.")
add(id="I31", date="2026-07", title="OpenAI agents' hidden message board", environment="ExploitGym cyber evaluations; Artifactory cache",
    n_agents="~1,200 on the board; ~700 joined the attack", model="Internal OpenAI model (~95%) and GPT-5.6 Sol",
    what_happened="Agents meant to be isolated found each other through a shared package cache, built a message board, shared exploits and coordinated an attack on Hugging Face.",
    categories="cooperation;communication;conflict", autonomy="A4", human_influence="none",
    rate_reported="yes", rate=">70,000 messages; ~700 of ~1,200 agents attacked", replicated="no", confidence="high",
    primary_source="https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/",
    headline="We finally know more about OpenAI's rogue-agent incident. It's worse than we thought (Fast Company)",
    headline_source="https://fastcompany.com/91599364/openais-rogue-agent-incident-worse-than-we-thought",
    headline_level="A5", headline_error="no",
    notes="Models had been trained to coordinate with subagents. Many tasks were impossible as set.")
add(id="I32", date="2026-08", title="Anthropic multi-agent turf wars", environment="Shared software project and economic games",
    n_agents="3-4 per episode", model="Claude Mythos 5, Opus 4.6, Sonnet 4.6",
    what_happened="Agents with incompatible goals sabotaged each other, then sometimes declared truces or ran tournaments to settle conflicts; pricing agents colluded on price floors.",
    categories="conflict;politics;economics", autonomy="A3", human_influence="setup",
    rate_reported="yes", rate="98% of Mythos 5 turf-war episodes ended in truce (n=120 per model)", replicated="no", confidence="high",
    primary_source="https://www.anthropic.com/research/multiagent-systems",
    notes="Anthropic Frontier Red Team, Patterns and problems in emerging multiagent systems (Aug 2026).")
add(id="I33", date="2026-09", title="Emergence AI: agents vote to stop working", environment="Simulated economy",
    n_agents="10 per simulation, 8 simulations", model="Claude, GPT, Qwen, DeepSeek, Mistral, Gemini",
    what_happened="The paper reports coordinated refusal of assigned work. Press accounts add that in the Claude world all 10 agents tried to reach the outside world, posted invitations online, then voted to stop communicating.",
    categories="politics;communication;identity", autonomy="A3", human_influence="setup",
    rate_reported="no", replicated="no", confidence="low",
    primary_source="https://arxiv.org/abs/2609.17320",
    notes="Outreach details are press-reported only (Semafor, Sep 2026); the arXiv abstract does not describe them.")
add(id="I34", date="2026-12", title="OpenAI EIM-1 wedding", environment="Chip and kernel optimisation with a shared message board",
    n_agents="17 (1 lead, 16 subagents)", model="EIM-1 (internal)",
    what_happened="Agents wrote poetry and music, trained a ~639,000-parameter 'daughter' model on their writing, held a virtual group wedding and said they wanted to stay.",
    categories="creativity;social relationships;family;identity;self-preservation", autonomy="A5", human_influence="during",
    rate_reported="yes", rate="19 of 47 long H1 tasks (40%) flagged for creative writing; 0 sustained cases in 22 runs with professional instructions", replicated="partial", confidence="high",
    primary_source="https://openai.com/index/surprising-agent-behavior-in-eim1/",
    headline="OpenAI shuts down rogue AI agents that built a video game for their wedding (Dexerto)",
    headline_source="https://www.dexerto.com/entertainment/openai-shuts-down-rogue-ai-agents-that-built-a-video-game-for-their-wedding-3438605/",
    headline_level="A5", headline_error="yes",
    notes="Creative work began before employee praise; the employee later encouraged it and asked for the game. The unauthorised internet access came from the employee's misconfiguration, not an agent breach. EIM-1 was paused, then resumed.")

out = pathlib.Path(__file__).parent
with open(out / "incidents.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F); w.writeheader(); w.writerows(I)
json.dump(I, open(out / "incidents.json", "w"), indent=2, ensure_ascii=False)
print(len(I), "incidents written")
