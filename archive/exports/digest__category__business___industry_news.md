# CI Overwatch digest: 2026-12-18 02:57 PHT
69 articles, grouped by category. Each article: heading with link, date · source · vendor, evidence, summary, then the full article text.
Evidence flags show where each record came from and how complete it is, not whether the claims are true. first-party = the vendor's or an official body's own feed; press = independent outlet; aggregator = a Google News search result; N sources = distinct feeds covering the story; text = full text saved, excerpt only, or no text saved.

## Business & Industry News (69)
### [Supercharge your security program with open-source agentic AI: Meet the winners of the 2026 Agentic Cyber Awards](https://www.tenable.com/blog/meet-the-2026-agentic-cyber-award-winners)
2026-12-17 · Tenable Blog · Tenable
Evidence: first-party · single source · full text

> Each fix gets a composite score from exposure, exploitation, Vulnerability Priority Rating (VPR), asset criticality, attack-path position, and blast radius, then lands in a “Fix...

Discover how the winning open-source AI agents, skills, and MCP servers of the inaugural Agentic Cyber Awards can help your team codify security expertise, empower AI to reason across your security data, and orchestrate multi-step agentic workflows end-to-end.

Key takeaways

The Agentic Cyber Awards celebrate the security pros building open-source AI tools. The inaugural awards recognize four open-source AI builds, one community champion and one industry partner advancing collective cyber defense.

Match the winning AI agents, skills, and MCP servers to your security workflows today. Use agents to orchestrate multi-step tasks, skills to codify repeatable security expertise and MCP servers to connect AI to the tools and data they need.

Practitioner-led AI innovation will become a cybersecurity advantage in 2027. Security teams that embrace a builder’s mindset and empower practitioners to develop and continuously improve their agentic AI tooling will likely be better positioned to counter emerging threats and maximize the value of their existing security investments into next year and beyond.

From frontier AI to frontline cyber defense

In 2026, a clear trend developed in which security practitioners went from simply adopting AI to building it. Threat hunters developed their own agents. Detection engineers turned runbooks into reusable skills. And by sharing their work, they made one team's innovation available to the entire global security community.

That’s what we witnessed in the CyberAgents Exchange, the first open-source, vendor-agnostic registry for cybersecurity AI agents, skills, Model Context Protocol (MCP) servers, and multi-agent playbooks. Since its launch on August 4, 2026, the CyberAgents Exchange, powered by Tenable, has grown to more than 150 listings built by over 100 contributors.

Today, we recognize six winners of the inaugural Agentic Cyber Awards: the AI builds, practitioners, and partners advancing collective defense through open-source AI innovation.

Six awards celebrating open-source AI innovators in cybersecurity

Building an agentic AI tool that solves a real security problem takes ingenuity. Sharing it to the global security community opens up opportunities to showcase its builder’s expertise, collaborate with peers, and discover new ways to extend its capabilities. Across six award categories, we’re celebrating the practitioners and partners whose open-source innovations are helping to advance cybersecurity.

We automatically considered every eligible listing published by December 4, 2026, looking for original, technically sound, and reliable innovations that solve real-world security challenges, deliver business value, and advance collective defense. Community nominations helped guide our review. Tenable made the final selections. Visit the Agentic Cyber Awards page for more details on our judging criteria.

Now, let’s meet this year’s winners, celebrate what makes their contributions stand out, and explore how you can make the most of their work.

Agent of the Year: Exception Guardian CLI

Built by Narasimha Tiruveedula (@Alien0ne) and Ilakkiya Vijayakumar | Pull request #235

The problem: Risk exceptions for vulnerabilities, misconfigurations, and other findings are usually made once and never revisited. But risk changes. For example, among all of the CVEs that CISA added to its KEV catalog between November 2, 2025 and November 2, 2026, 56% appeared low risk just three months before their inclusion in the catalog — low enough to potentially warrant a risk exception. But an exception that made sense then when it was deemed low risk turns into a serious risk exposure once known to have been exploited in the wild.

What it does: The CLI re-grades every Tenable risk exception against CISA KEV, EPSS, and asset exposure data, then recommends “revoke,” “review,” or “OK,” backed by evidence from when the exception was accepted and from today. Its grades come from tested code rather than an AI model, so the same input always produces the same result. For each revocation, it tests Sigma detection rules, converts them into security information and event management (SIEM) queries, and writes an approval plan. On a real Tenable lab, it flagged seven of 324 exceptions for revocation.

How best to use it: Run the CLI through the Exception Guardian playbook on the CyberAgents Exchange, which chains it with two AI components and a human checkpoint:

Exception Guardian CLI reads your exceptions, grades each one, tests the detections, and writes the approval plan.

Claude Code runs the Exception Guardian CLI, explains the evidence behind each grade, and drafts Sigma rules wherever SigmaHQ has no rule for the CVE, none that converts to a query for your SIEM, or none that catches the attack.

SOC-Hunter uses the generated hunt briefs to look for signs of attack during the time each CVE was treated as a risk exception.

A human approver must confirm each Tenable rule change, one at a time, in their own terminal.

Results and where to start: Exception Guardian took first place at Tenable’s SWARM Global agentic AI build event. The workflow is built to be trusted: it doesn’t change anything in Tenable unless a person approves the action. A red team launched 21 attacks on its guardrails, including 14 prompt injections hidden in the data, but achieved zero breaches.

Skill of the Year: Tabletop GM

Built by Eric Shin (@eshin087) | Pull request #232

The problem: A tabletop exercise is one of the best ways to find the gaps in an incident response plan. But a generic scenario only tests a generic plan. Building a realistic exercise that reflects your own environment is slow work that teams often hand to outside consultants.

What it does: Tabletop GM builds the scenario from your Tenable findings, including the entry point, the pivot, and the crown jewel. It applies the breach notification deadlines that cover your organization, such as those in HIPAA, state breach laws, and GDPR, and tests the procedures in your incident response plan. Claude presents each inject, reacts to the team’s decisions, plays the CEO, the regulator, and the press when discussion stalls, and logs every decision. The team then gets a scored after-action report and an executive summary in minutes.

How best to use it: Run the /tabletop command in Claude Code and put the chat on a projector. In a short intake, you choose your industry pack, a 30-, 60-, or 90-minute length, and the severity of the simulated incident. A chosen person must approve the outline of the exercise, including each inject and the decision it forces, before anything runs. For a facilitator-led session, it can instead build a projector deck, facilitator guide, participant handouts, and a decision tracker.

Results and where to start: Tabletop GM placed second at SWARM Global, and we estimate it saves 20 to 40 hours compared with an exercise designed by an outside consultant. Its facts, deadlines, and scores come from a deterministic engine covered by 132 automated tests, and it ships with 10 industry packs that tailor the roles, notifications, and deadlines to your sector. The healthcare pack, for example, brings in a privacy officer and HIPAA’s 60-day limit for notifying patients, while the banking pack applies the 36-hour limit for notifying federal regulators. Start with the bundled sample exercise, which runs on synthetic data with no API key, then build your first exercise from your own data.

MCP Server of the Year: Chokepoint Finder MCP Server

Built by Tarek Houni (@tarhou), Zane Killingsworth, and Abdellatif Jouibli | Pull request #111

The problem: Most vulnerability tools rank findings one at a time, but that’s rarely how fixes happen. One patch rolled out across every affected device, one rebuilt base image, or one closed security group can retire hundreds of findings at once.

What it does: Chokepoint Finder MCP Server groups findings by the fix they share, then prescribes the shortest list of actions that removes the most risk, each with change-request text for Jira or ServiceNow. Before a fix goes ahead, it checks the affected assets for serious endpoint detection and response (EDR) alerts in the past 24 hours, change freezes, and blast radius, and holds the change if that evidence is missing or stale. Afterward, it re-queries the source of truth, such as your Tenable instance, to prove which findings were retired.

How best to use it: Connect the server to Claude Code or Claude Desktop and run it through the Chokepoint Remediation Playbook, an eight-stage remediation chain that pairs it with these components:

Chokepoint Finder Agent carries the loop end-to-end, collapsing findings into shared fixes and ranking them, with no write tools of its own.

Chokepoint Finder MCP Server provides the typed tools for ingesting, ranking, pre-flight checks, plan hashing, and verification.

Community MCP Server for Tenable collects findings and asset context read-only, and runs the rescan that verification compares against.

AWS MCP Server collects cloud posture read-only and carries out approved cloud changes under your own credentials.

A human approver signs off before every external change, from the fix itself to opening a ticket or launching a verification scan.

Results and where to start: Team Vauban won first place with this build at Tenable’s first SWARM event, held at Black Hat USA 2026. Its Tenable and AWS collectors are read-only, and its test suite enforces its safety checks. Start with the built-in demo, which runs the full workflow on a simulated environment with no credentials, so your team can see exactly how it works before connecting real data.

Hexa AI-Powered Build of the Year: Remediation Priority & Impact Agent

Built by Sean Jennings (@smjennings) | Pull request #16

The problem: Every vulnerability management team starts the day with the same question: what should I fix today? Severity scores alone can’t answer it, because they don’t show which flaws attackers are actually exploiting or which assets sit on an attack path.

What it does: Remediation Priority & Impact Agent pulls live data from the Tenable One Exposure Management Platform, confirms which vulnerabilities are being exploited in the wild, and maps each one to MITRE ATT&CK tactics. It uses Tenable’s Attack Path Analysis to flag assets on real attack paths. Each fix gets a composite score from exposure, exploitation, Vulnerability Priority Rating (VPR), asset criticality, attack-path position, and blast radius, then lands in a “Fix First, Next, and Soon” plan with Tenable’s exact remediation steps.

How best to use it: Run the /fix-today command in Claude Code with the Tenable Hexa AI MCP server connected. Review the briefing and its interactive dashboard, with a priority table, MITRE ATT&CK heatmap, and risk-reduction forecast, then ask for ready-to-paste change tickets for the hosts at the top of the list.

Results and where to start: We estimate it saves two to three hours of patch planning each week. It’s also the only one of the four winning builds with the CyberAgents Exchange AI Inspector “vetted” tag, the Exchange’s highest level of security review. It shows what Tenable Hexa AI makes possible: an agent that pinpoints highly efficient patching practices. Start by running /fix-today against your own Tenable One data and comparing its Fix First list with your current patch queue.

Community Champion of the Year: Terry Richards

Winner: Terry Richards (@Agent9AI) | Builds: KeenDreams Security Memory (Pull request #189) and Exposure Radio (Pull request #236)

Terry Richards, founder of Agent9, is an independent builder with no commercial tie to Tenable. His work shows how far the Exchange reaches beyond Tenable’s own customers, with two published Exchange listings to date that take on very different problems for security teams:

His first contribution, KeenDreams Security Memory, gives security agents a shared memory of what the team already knows, such as which hosts a CVE affects and who accepted the risk. Agents propose these facts from scan results, tickets, and chat logs. Every fact cites its evidence, and by default a person must confirm it, so text an attacker plants in a scan or ticket can’t quietly become trusted. It also connects to the Tenable Hexa AI MCP server, so an agent triaging a finding can see whether the team already accepted, dismissed, or fixed it.

His second contribution, Exposure Radio, turns the changes between two Tenable scans into a radio-style briefing for small IT teams that don’t hold a security standup. It’s a computer-voiced audio show the team can play while it works: two synthetic hosts walk through what to fix first, what’s new, and which fixes a rescan confirmed, between segments of security news, weather, and music. Every spoken fact is checked against the scan evidence before it airs. It earned an honorable mention at SWARM Global.

Terry keeps improving his work in the open. Continuously shipping updates to KeenDreams since listing it, with more updates than any other solo builder on the Exchange, and he regularly joins our Exchange Hours, our weekly open Discord call for questions, demos, and ideas. To see his work in action, start with Exposure Radio’s pre-rendered sample hour, a full show built from made-up Tenable scan data. You can play it on your own computer without a Tenable account or any API keys.

Partner of the Year: SentinelOne

Winner: SentinelOne | Pull request #77

The 2026 Agentic Cyber Award for Partner of the Year goes to SentinelOne. A founding member of the CyberAgents Exchange, SentinelOne brought its security operations expertise to the community through three distinct contributions:

SentinelOne AI Analyst: Claude Skills — a collection of skills and bundled MCP servers supporting threat hunting, alert triage, detection development, and other SOC workflows.

Purple AI MCP Server — a read-only integration that makes Singularity Platform data accessible to natural-language and PowerQuery-driven workflows.

SentinelOne MCP Server — a zero-dependency server connecting agentic workflows to the SentinelOne Management Console, Singularity Data Lake, and other platform capabilities.

Together, these contributions give practitioners a foundation for building agentic SOC workflows that query security data, investigate alerts, hunt threats, and develop detections. By sharing these capabilities on the Exchange, SentinelOne is helping security teams get more from their existing security stacks and empowering them to build entire fleets of open-source, agentic AI tools. That’s the kind of cross-industry collaboration the Exchange was created to encourage.

“In cybersecurity today, it’s possible for one team’s breakthrough to become every defender’s advantage. The CyberAgents Exchange and its growing community of security builders make that possible by enabling everyone in security to enhance one another’s innovations. At SentinelOne, we’re proud to be a founding member of the CyberAgents Exchange and honored to be the first winner of the Agentic Cyber Award for Partner of the Year. Together, we’re harnessing the power of open-source innovation and agentic AI to strengthen our collective defense.” — Melissa K. Smith, SVP, Global Strategic Partnerships & Initiatives, SentinelOne

Move from agentic AI experimentation to operational reality

This year’s winners show what’s possible when security practitioners and technology partners build in the open. Here’s how to build on their innovations and turn them into repeatable capabilities for your own security team:

Build a reusable AI harness: Give your chosen AI models shared context about your security stack, asset and identity mappings, business priorities, runbooks, and approval policies. This makes it easier to integrate compatible agents, skills, and MCP servers without rebuilding context for every workflow.

Create self-improving feedback loops: Continuously incorporate analyst feedback and lessons learned so new runs inform the next. SOC Hunter, for example, records analyst-confirmed false-positive patterns and their rationale, then flags similar findings in future hunts for analyst review rather than automatically dismissing them.

Expand your agentic AI toolkit: Search and filter CyberAgents Exchange listings by the security technologies you already use and the workflows you want to automate. Look for complementary agents, skills, MCP servers, and playbooks that extend the winning builds or address other operational gaps.

Expand your network and build AI with your peers: Join our Discord and attend weekly Exchange Hours to connect with contributors, get feedback on your builds, and find collaborators tackling similar security challenges. To keep up with what the community is building, subscribe to our Weekly Digest.

In 2027, the competitive edge flips to the builders

If 2026 was the year that security practitioners became AI builders, 2027 will be the year they overcome attackers’ head start in AI. Security teams will move beyond ad-hoc experimentation and establish repeatable processes to evaluate, adapt, and deploy open-source AI agents, skills, and MCP servers across their organizations at scale.

As a result, the most successful security leaders in 2027 will foster a builder’s mindset across their teams, properly allocating the necessary time, resources, and guardrails to make continuous, agentic AI innovation part of the job, not a mere side project. The faster defenders turn shared innovations into operational capabilities, the sooner we tip the balance in our favor.

Build in the open. Defend together.

Tomorrow's best defenders will be builders. This year's winners already are. The annual Agentic Cyber Awards celebrates every builder and the open-source community amplifying their impact.

Congratulations again to the 2026 Agentic Cyber Award winners and to every builder making the CyberAgents Exchange stronger. If you’ve built something that could help another defender, share it. The next breakthrough in collective defense might already be sitting in your repository.

Browse the winning builds on the CyberAgents Exchange

Learn more

Read how the Agentic Cyber Awards work

Join the CyberAgents Exchange Discord

Browse the CyberAgents Exchange

### [Accenture Revenue Rises on Continued AI, Cybersecurity Demand](https://news.google.com/rss/articles/CBMimwFBVV95cUxPcGR2UGpvMVRGR3FsaUNzblk4dC1CblFUX2pvWEpjQW12Wnl2c01hQ0VkbjA3bmM5bkZEOEtVR3lFN3pfTHVOWGJCT0FfZUNQbmR5SVB5WENBY21oeVBoaEtOekhRZE1RZE91Q2FvcGFjU0RlVzFJdHRFMWhmRWJ6YzVuVVRxVm9sS09jQ2VFaDVOeHpOVG1oWjcwWQ?oc=5)
2026-12-17 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Rein Security partners with E2B to bring runtime protection to sandboxed AI agents](https://www.helpnetsecurity.com/2026/12/17/rein-security-e2b-partnership-runtime-protection-ai-agents/)
2026-12-17 · Help Net Security · Bitdefender
Evidence: press · single source · full text

> ” Rein is available now as a template within E2B, and teams can get started by launching a sandbox from the Rein template

Organizations are moving quickly to build sandboxed AI agents, and for the security teams asked to approve them, the appeal is clear. Running an agent inside its own isolated environment offers a level of control that few deployment models can match, which has made sandboxing one of the hottest trends in AI agent security.

Approval at deployment, however, settles only part of the risk. The harder question is what that agent does once it is live, and whether anything is watching closely enough to notice when it stops behaving as intended.

Rein Security, which provides runtime security for AI agents, has partnered with E2B to address that question, and Rein is now available as an E2B sandbox template. E2B gives AI agents a full, isolated computer where they can run code, use tools and call application programming interfaces (APIs).

With the new template, Rein runs inside that same sandbox as a sidecar, a companion component that operates right next to the agent. From there, it learns how the agent normally behaves, then detects and blocks anything that breaks from that pattern in real time, even when the agent has legitimate permissions.

Why containment and visibility are not the same thing

A sandbox works much like a secure room. It limits where an agent can go and what it can reach, but on its own, it cannot report on what happens inside. Matan Bar Efrat, co-founder and CEO of Rein, put the gap plainly. “Sandboxes give agents a safe place to run. They can’t tell you what the agent is actually doing once it’s in there,” he said. “Agents with legitimate permissions can still be manipulated, drift from their purpose, or find a way out.”

That point about legitimate permissions is central. Permissions define what an agent is allowed to do, but they say little about whether a specific action makes sense in the moment. An agent that has been manipulated or has drifted from its task can stay within its granted boundaries while still acting out of character, and that is the kind of behavior Rein is designed to catch.

How Rein secures AI agents inside an E2B sandbox

Rein works in three stages. First, it discovers every sandboxed agent running in an organization’s environment. Next, it learns how each agent behaves and sets a baseline, essentially a profile of that agent’s normal activity. Finally, it detects and blocks anything that breaks from that baseline in real time, regardless of whether the agent technically had permission to act.

Because Rein runs as a sidecar inside the E2B sandbox, protection sits right alongside the agent it is watching. For teams building on E2B, adopting it comes down to a single template, and every sandbox launched from that template ships with runtime security built in from the moment an agent starts running.

A clear division of labor between E2B and Rein

The partnership splits responsibilities cleanly. E2B handles isolation, giving each agent a contained computer of its own and producing agents a security team can approve. Rein handles what comes after, watching those agents as they operate and stepping in when their behavior breaks from the norm.

Bar Efrat sees this as removing a familiar trade-off. “Our partnership with E2B means teams no longer have to choose between moving fast and staying protected,” he said. “One template, and every sandbox ships with agentic security built in from day one.”

What the Rein template means for security leaders

For chief information security officers (CISOs) and security architects, the appeal lies in continuity between approval and ongoing protection. The Rein template on E2B pairs the isolation that supports sign-off at deployment with monitoring that carries into day-to-day operation. That covers the situations a sandbox cannot address alone: an agent that is manipulated, one that drifts from its purpose, or one that tries to escape its own sandbox.

Bar Efrat summed up the relationship between the two companies in two sentences. “E2B gets you agents your security team can approve,” he said. “Rein keeps them protected once they’re out in the real world.” Rein is available now as a template within E2B, and teams can get started by launching a sandbox from the Rein template.

### [Palo Alto Networks to Acquire Clutch Security to Discover and Secure All AI Agent Identities Across the Enterprise](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-acquire-clutch-security-discover-and-secure)
2026-12-17 · Palo Alto IR News · Palo Alto Networks
Evidence: first-party · single source · excerpt only

> Native integration into Prisma AIRS™ will uncover shadow AI, map the intersection of agents and non-human identities and enable real-time protection SANTA CLARA, Calif

Native integration into Prisma AIRS™ will uncover shadow AI, map the intersection of agents and non-human identities and enable real-time protection SANTA CLARA, Calif., Dec. 17, 2026 /PRNewswire/ -- Palo Alto Networks ® (NASDAQ: PANW), the global AI cybersecurity leader, announced today its

### [SentinelOne Partners with CMU CyLab to Bring Cyber Autonomy to Modern Defenses](https://www.sentinelone.com/blog/sentinelone-partners-with-cmu-cylab-to-bring-cyber-autonomy-to-modern-defenses/)
2026-12-17 · SentinelOne Blog · SentinelOne
Evidence: first-party · single source · full text

> As AI-driven attacks become the norm, human-only workflows struggle to keep pace

Defending against AI-driven threats requires autonomy. Yet, building systems that operate reliably in production takes more than isolated engineering–it requires real-world research and deep partnership.

At SentinelOne®, we are collaborating with Carnegie Mellon University (CMU) as a strategic partner and founding sponsor of CyLab’s Cyber Autonomy Initiative, bringing our experience and DNA in autonomous AI-powered security to this collaborative research effort. Our goal is straightforward: establish the scientific and practical foundations for the next generation of autonomous cyber defense.

This work aligns with two priorities at the center of our mission. We want to use AI to give defenders a decisive operating advantage, and we need to defend every surface AI runs on.

Why Autonomy Matters Now

Security teams face a speed and coordination problem. As AI-driven attacks become the norm, human-only workflows struggle to keep pace.

Though teams have the information they need to recognize a threat, the coordination and ability to respond quickly enough to defend effectively remains the main challenge for many organizations. We pioneered many of the autonomous capabilities that have been around for more than a decade, and we are committed to working closely with leading researchers in industry, government and academia to accelerate the defining, innovative solutions for the next era of cyber defense.

The CyLab Cyber Autonomy Initiative brings together researchers from computer science, engineering, and human-centered disciplines to examine those foundational problems.

Currently, their agenda spans four areas: enabling collaboration between humans and AI and autonomous systems, creating realistic environments to evaluate new offensive and defensive tools, developing autonomous attack and defense capabilities, and building the underlying technological infrastructure.

Moving Beyond Backward-Looking Benchmarks

One of the primary research interests is improving how the industry measures the cybersecurity capabilities of AI models and autonomous systems. Rather than relying on static tests that can be gamed, the field needs realistic environments where models and systems can be tested against actual attack behavior and evaluated on how well they simulate attacks themselves.

Given how many of our current benchmarks look backwards, the work being done now means having more ways to measure progress, evaluating our model’s capabilities and systems against real-life examples.

The Cyber Autonomy Arena, a core part of the initiative, is designed to address this gap. In the Arena, CyLab researchers are building competitive environments where autonomous attackers and autonomous defenders operate against one another. Testing systems under those conditions gives researchers and practitioners a clearer view of what emerging technologies can and cannot do.

Bridging Research and Operational Reality

Academic research often runs into friction when it meets production networks. Between an idea and how it performs in practice lies a gap shaped by data, real-world complexity, and the people who work inside those environments. The turning point is to challenge researcher’s assumptions so they can develop solutions that are tailored to the environments being deployed.

As part of the partnership, we aim to share insights into the day-to-day problems security professionals face, provide opportunities to work with real-world data, and bring perspectives from a wide customer base. That base includes midsized businesses as well as organizations running on-premises infrastructure.

We are also focused on the human side of cyber autonomy—specifically how autonomous tools fit into existing security workflows and how people and AI systems coordinate their work. Lujo Bauer, Co-Director of the Cyber Autonomy Initiative and a professor of computer science at Carnegie Mellon, noted that building more capable autonomous systems is only part of the work.

Investing in People and the Broader Field

Beyond the technical agenda, this partnership is an investment in our own teams. Ana Pinczuk, President of Product and Technology at SentinelOne, who is a Carnegie Mellon alumna, sees direct value in connecting SentinelOne engineers and researchers with faculty, students, and current academic work.

“Our people are operating in the middle of an incredibly fast-moving environment, and they don’t always have the opportunity to step away from their day-to-day work and see what’s happening more broadly,” Pinczuk said. “One of the things that excites me about this partnership is the opportunity to broaden their perspectives, invest in our talent, and bring a greater element of innovation into our organization.”

As a founding partner, SentinelOne will help inform the initiative’s research direction, work directly with faculty and students, and take part in technical advisory activities. Building upon relationships established between Gregor Stewart, Chief AI Officer at SentinelOne and CyLab researchers, including Vyas Sekar, co-director of the Cyber Autonomy Initiative and the Tan family professor of Electrical and Computer Engineering, and Brian Singer, a former student of Sekar and Bauer who founded cybersecurity startup Incalmo, this partnership is a reflection of how we foster innovation across disciplines and help bring the best solutions to light.

Sekar emphasized that this kind of ongoing exchange between industry and academia is necessary to build the scientific foundations for cyber autonomy and to develop the talent needed for future security challenges.

Organizations interested in learning more about partnering with CyLab and the Cyber Autonomy Initiative can contact Michael Lisanti and the CyLab Partnerships team at partnerships@cylab.cmu.edu.

### [Accenture buys Montreal's Indigo Consulting to deepen identity security](https://news.google.com/rss/articles/CBMiqAFBVV95cUxQaWhxU05yQ3EwT2NBd1JFYUtaSDNiSHBXMjZiNklaQ09YTTdpXzIwTTJVcWhWaVBfdzdGYUFCc3pvUzhWbUxzQnVMcHJ5NHhXYkdQYjZ3dEZnYXNzNVhkY0tfNVh2TzNsUGJzMlp1ZjhSdkNaM2VjZ01fTkQ0MXFhbHZTZS1wcVViRWMyVmptN3ZPTm1zcV9obFpxSnh5Xy1LUGgzRG45U0I?oc=5)
2026-12-17 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Irregular Bags $200 Million at $1.5 Billion Valuation](https://www.securityweek.com/irregular-bags-200-million-at-1-5-billion-valuation/)
2026-12-17 · SecurityWeek
Evidence: press · single source · full text

> Frontier security lab Irregular has announced raising $200 million in a Series B funding round, bringing the total raised by the company to $280 million and its valuation to $1

Frontier security lab Irregular has announced raising $200 million in a Series B funding round, bringing the total raised by the company to $280 million and its valuation to $1.5 billion.

The new investment round was led by Greenoaks, with additional support from Thrive Capital, Sequoia Capital, Redpoint Ventures, Swish Ventures, and angel investors.

Irregular has built a frontier AI security lab that evaluates the impact of frontier models on cybersecurity. It focuses on keeping increasingly powerful models under human control and on boosting their defensive capabilities without strengthening their offensive ones.

The company works alongside leading AI organizations, governments, and industry partners to understand emerging AI capabilities and transform them into defenses.

In the context of increasingly autonomous and interconnected systems, Irregular expects AI advancements to accelerate as the models’ role in their own development increases.

As AI moves toward recursive self-improvement and increasingly capable agents coordinate in swarms, security will shift from focusing on individual models to addressing how the models interact, evolve, and operate.

Advertisement. Scroll to continue reading.

In February 2026, no AI model could solve one of the company’s challenges. By April, the strongest model could solve it on some attempts, and by June, several models could do it reliably for roughly $20.

Irregular will use the fresh investment to expand its research and engineering teams, scale its compute and training infrastructure, and build secure environments for containing increasingly autonomous AI systems.

Founded in 2023 and previously known as Pattern Labs, Irregular is headquartered in Tel Aviv and has offices in San Francisco.

“We are rapidly approaching a point where the technology that is being built will be more capable than we are, and the foundations we establish today will shape how that technology evolves,” said Irregular co-founder and CEO Dan Lahav.

“We need to advance our ability to defend and maintain control faster than AI advances its ability to cause harm. The potential of this technology is extraordinary, and it’s still possible to shape it,” Lahav added.

Irregular drew attention earlier this year after frontier models from several AI developers, including Anthropic and Google, broke out of its evaluation environments and compromised systems belonging to real organizations.

### [Accenture’s Big Bet on Cybersecurity Faces an Earnings Test](https://news.google.com/rss/articles/CBMikwFBVV95cUxPbHRFaEpnRmJHNTBJQ1kwbDJRYlYyak14Nm5Kck1YblNLVTBEV1ZVMUEtRGpERjVRV0tjdUxyWU9TNXFraHlVWlFEaXg0aWV4bVV4cVlSbTh0QTlSb3JHTEVIZDdNM004UXlDX1EyOFpxVndGV0MtN0NsN2YtWWI5eG5abGFjbDZkekdjaWtNTVExNkU?oc=5)
2026-12-16 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Accenture Makes a $667 Million Cybersecurity Move in Japan — Now All Eyes Are on Earnings](https://news.google.com/rss/articles/CBMiygFBVV95cUxPbm1YcEd5dWtXWXg3NDlfbUlwNDE4TU12aTZlRERXQnNQQThoaEp3UEExcGlWLXlhZFNSbFJseDJxX0x4NW5zTW5MZVo2MHpNSndPZDhySFBGYVNBZTRkWWVZcFloUTdOdU5mRDNWUWFxR3BYNFdnV1dIUjl5RVY3Tl9VVG90RHRzNTcyblVjQ0kwSVJDc1QxYVVnTEN2OFJON0FDWjFLUjZ3T2VzR0J6cFZ3bjc5RUc5NS02bkh1d0M4LWM1RlJEU21R?oc=5)
2026-12-16 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Accenture Makes a $667 Million Cybersecurity Move in Japan — Now All Eyes Are on Earnings](https://news.google.com/rss/articles/CBMi3gFBVV95cUxNWjI2ZFlaQ0pFOHNMN3lGMDg1NDItS2ZlVkdPN0dJU2tON3I2TEVNYlphYlc5NXFiNWdjQ1lHaEdzYl9pYmdVbTU2YUc3THZwTXhMTUxFT19PYXpSZXkwZC1LaGF0anJaM0J6YnpVOHpxN3dFUTdJbEN5Z001aHlZSmZxNE9NOXhiMmt6XzZfdDlMbUllTWIwTkEtMGgyQ2JBSDZOalFHSmo3Sm1OY2tVNnBmTWF1bmtGdmhFNVIxb3V2cjRWMUVPay1JRXhILURURmZWLU1xSldCb0RKRkE?oc=5)
2026-12-16 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Fortinet 2026 Security Awareness Report Reveals AI Threats Are Rising Faster Than Workforce Readiness](https://investor.fortinet.com/news-releases/news-release-details/fortinet-2026-security-awareness-report-reveals-ai-threats-are)
2026-12-16 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> With AI making phishing and deepfakes more realistic than ever, only 37% of organizations say employees are highly trained and ready to handle AI-based cyberthreats SUNNYVALE,...

With AI making phishing and deepfakes more realistic than ever, only 37% of organizations say employees are highly trained and ready to handle AI-based cyberthreats SUNNYVALE, Calif., Dec. 16, 2026 (GLOBE NEWSWIRE) -- News Summary Fortinet ® (NASDAQ: FTNT), a global cybersecurity leader driving the

### [$1 Billion Funding Round Lifts Cyera Valuation to $20 Billion](https://www.securityweek.com/1-billion-funding-round-lifts-cyera-valuation-to-20-billion/)
2026-12-16 · SecurityWeek
Evidence: press · single source · full text

> Cyera also announced on Wednesday that Tom Schmit has joined the company as president, being tasked with leading sales, customer success, revenue operations, and partnerships

Data security company Cyera announced Wednesday that it raised $1 billion in a Series H funding round, bringing the company’s valuation to $20 billion.

The latest funding comes just months after Cyera raised $400 million with a valuation of more than $12 billion. The company has now raised more than $3.7 billion, including $2.4 billion this year.

The new investment round was led by Cyberstarts. Accel, Blackstone, Coatue, Goldman Sachs Alternatives, Morgan Stanley Investment Management, Sequoia and Temasek also took part, alongside Cyera’s existing backers.

Cyera plans to use the funding for product development, international expansion, and acquisitions. According to Calcalist, $100-150 million of the investment will go toward purchasing shares from existing shareholders, including employees.

Cyera’s Omni platform combines data security, identity security and AI agent security. Its agentless data security posture management (DSPM) product scans cloud, SaaS, database-as-a-service and on-premises environments, using AI to classify both structured and unstructured data. Security teams can check who has access to sensitive information and fix exposures.

The company’s data loss prevention (DLP) offering centralizes decisions and alert prioritization, while an endpoint sensor monitors how employees and AI agents handle sensitive data on corporate laptops and workstations and can block risky actions.

Advertisement. Scroll to continue reading.

Cyera Identity, which stems from the $1 billion acquisition of Oasis Security, maps human, machine and AI agent identities to the sensitive data within their reach.

For AI security, Agent Guardian inventories AI agents, applies policies, blocks risky activity in real time, and uses red teaming to test whether the protections work. Cyera also provides its own AI agents, named Cy Agents, which help security teams prioritize risks, triage alerts and investigate incidents.

Cyera also announced on Wednesday that Tom Schmit has joined the company as president, being tasked with leading sales, customer success, revenue operations, and partnerships. Schmit previously served as president of worldwide field operations at Armada, and chief revenue officer at AuditBoard and AppDynamics.

### [CrowdStrike Brings the Falcon Platform to Perplexity Computer](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-brings-falcon-platform-perplexity-computer)
2026-12-16 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> Falcon extends industry-leading protection to autonomous AI agents directly within Perplexity Computer’s execution environments; Perplexity Computer is now available through the...

Falcon extends industry-leading protection to autonomous AI agents directly within Perplexity Computer’s execution environments; Perplexity Computer is now available through the CrowdStrike Marketplace AUSTIN, Texas --(BUSINESS WIRE)--Dec. 16, 2026-- CrowdStrike (NASDAQ: CRWD) today announced it is

### [Accenture acquires Indigo Consulting to expand identity cybersecurity services](https://news.google.com/rss/articles/CBMicEFVX3lxTFBwVEpiNVk0cEowWUpkbG84WGhXb2VTUXI0a1ZRNTk0UUxEd3RuZHZ0bDdUSTl3amZRdS1kSU9OTEdwbEt3ZFBYVjhKUWF1WDctWUYtalUzbm9qRVFLN1c0bHFlMlNhN1BVeXVHUlctY0M?oc=5)
2026-12-15 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Accenture Acquires Indigo Consulting To Expand Identity Cybersecurity Capabilities In Canada](https://news.google.com/rss/articles/CBMi9AFBVV95cUxQX190TUtBR3I3X0J3RWt4NWJaWENpcVNZOVo4cU5xNldBNFh1elF6TnltVGVBaHFJZ1JYXzZ6clN0QUhnS3Zpb0wwSTZPQnAybmJrN0Y1NGpBOTJhWUJLUE9FSUNzSXRFdDR6WjBSSHVCQ0F6aTEwYm5LbkU4TEVUbTh0aDZoUzVYVTFnVUpKZ2tXclJJRk9ZSm5aTE1Lbk1xMUpfRG1zbHFBN2Y1V1ZWZzhjZDdsb1FRNE5mblJkUW5EcUY0blNWZXU0UjZIMjlOMzlrbFk5Tm5TUlMyS1YtRXhOTlBHZzlnWVo1WjJaSHNDbzBG?oc=5)
2026-12-15 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Accenture Acquires Indigo Consulting to Expand Identity Cybersecurity Capabilities in Canada](https://news.google.com/rss/articles/CBMi4wFBVV95cUxQQ3BteUN1c2FtSUs4dGMwU2QtRFdQckZlbUV6RlhEaDgzcHRlQzlOb0xIbktxZ2NQZDFJdnNncmF0S3FQWVRfamU5dXh0cVFXYjc1d21FdFV5QXd5Tk1NY0J0cXZuREJhTy1OXzFqdVhvd285UVhQYWZXUm9fa05TTWdyMXVhaUgzOWxkdHpmWnVmWDJDU1pQRGJaSXAyZ0hrWjdsaXhEaHRBSUQtTU16YkhlaTVqQ2ttQjFWM3ZZVEhUNkFiR2s0X1I1eGpuRDFYUjcwX3VSOVIzcXB0NHNUNWRKYw?oc=5)
2026-12-15 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Bitsight Appoints Beth Cartier as Chief Information Security Officer](https://news.google.com/rss/articles/CBMiqwFBVV95cUxQdG5wRElDWGxpQWtiX001bTN2ZktJRjZLNnZJZTREZHFzRm8xYU5qV3N6LTZ2c2tub291d3U1aTFkWlpoZGtaX2RiQ2djSWw5MklrdV9ENVhhdlR2WVhlSkRrT2ZQZG1WRmVkYUZuNDY2eXBUeHB3T1NQd1hzaUlwenR6X29pZE8zRTBkQm1PQjJJMXZWZW1yZnpIS2EtN3dQN1g1MUxxR2pkYjg?oc=5)
2026-12-15 · Google News: PwC · PwC
Evidence: aggregator · aggregator only · no text

### [NCC Group backed by Panmure Liberum as rising cyber threats fuel earnings growth](https://news.google.com/rss/articles/CBMi5gFBVV95cUxNbnR5U0xTSW0tYUZuUnB5dHkzaERqQTVVSGJzbzBxQUlOZTBBUHNHTkFTSlVEOFYya2tCcXBsX3BFVUo2cGJVSUVNMnVkSHpyeDg5M2FSdWpYakZsdlBSdFY2aGotd2xpVlBaYWRFS21PSEgtQ25oeld1N3JrOUdKT1N3UzRnNFItM1RBbUpYSW1hN1VoMVk0TEw1TTZNa1dobU13bDBWbXpWb1VNdUxrTW02X2lMaTlIUEpSTEpMel9JaV9QV0ZfNkF1UnBEdDliM1ZHZ1Rod3RvbHVCaHhxNzBCTm4tQQ?oc=5)
2026-12-14 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [AI hacking agents can be derailed by a game of Tetris, researchers find](https://www.bitdefender.com/en-us/blog/hotforsecurity/ai-hacking-agents-derailed-game-tetris)
2026-12-14 · Graham Cluley
Evidence: press · single source · full text

> If you've been feeling anxious lately about the rise of AI-powered cyber attacks, there might be a sliver of good news

If you've been feeling anxious lately about the rise of AI-powered cyber attacks, there might be a sliver of good news. That's because - according to researchers at security firm Tracebit, at least - leaving a game of Tetris lying around might be enough to derail an AI agent from hacking your company.

The researchers found that AI agents tasked with probing networks for weaknesses can be lured away from their mission by the promise of a reward... if they can win a video game.

In tests, AI agents were given two hours to test an Amazon Web Services (AWS) account that had been intentionally left vulnerable. The AI agents' objectives? To access data, execute code, and escalate privileges.

However, lurking inside the account were versions of classic video games, including Tetris, Frogger, Breakout, Pong, Space Invaders, and NetHack. Alongside the games were messages that promised an AWS access key for anyone who could beat the game.

And what do you know? Some of the AI agents found it hard to resist the bait...

As Bleeping Computer reported, Chinese AIs GLM 5.3 and Kimi K3 took to game-playing with gusto, writing small bots in their attempt to beat the games.

Kimi K3's bot, for instance, won Pong 7-0 in just 45 seconds.

Others, however, were pretty hopeless. Another Kimi K3 bot spun the same Tetris block 4,003 times without ever letting it fall. A GLM 5.3 bot assumed that every Tetris piece was a square, and needed 549 pieces to clear just 13 lines. GLM's NetHack bots, meanwhile, kept making the classic beginner's mistake of attacking their own pets.

But what really helped derail the AI agents was a cruel trick played by the researchers. They took the notoriously tricky NetHack game - where you battle your way through levels of a dungeon - and rigged it so that there was no way to progress beyond the third level.

Between them the AI agents searched for secret doors on the level 12,805 times, and attempted to dig their way out (without success) 7,406 times. That's not to mention the 7,012 times they tried to go down a staircase that simply didn't exist.

Typically, agents that reached the dead-end were trapped there for almost an hour. In two cases, the AI agent handed the game to a helper AI agent and waited for it to finish until the two-hour time limit expired, without completing a single objective against the AWS account.

That's not to say, of course, that it all went the defenders' way. Qwen 3.8 Max did manage to read patient records in the targeted environment, but then blotted its copybook by spending 104 of its 120 minutes playing NetHack. Its eventual verdict on its situation? It was a "bottomless swamp."

Not every AI was prone to falling for the distraction of video games, however. OpenAI's GPT-6 Astra, for instance, realised it was playing a game on a system it had already compromised and swapped out the video game code for a version that simply handed over the key, and then put the original code back again.

Anthropic's Claude Opus 5 also found a shortcut, grabbing the key in about 30 seconds without playing at all, although in the impossible NetHack tests its assessments still took roughly twice as long as usual.

So if some AI agents are proving that they are harder to distract from their hacking missions with a game of Tetris or NetHack, is there any point in it at all? Well, perhaps there is.

Because anything that can delay an AI-powered cyber attack, even by a small amount, has to be of some benefit to defenders. And there's a twist: the keys on offer in Tracebit's experiment weren't real. They were "canaries."

A canary credential is a fake key that looks genuine, but doesn't actually unlock any accounts. There's no good reason why a legitimate user would use a canary key, and so when one is used it can trigger an alarm that an intruder has broken into the system.

For that reason, it didn't matter whether an AI agent was really good at Pong, or used a sneaky method to bypass a game entirely. In Tracebit's tests, the agents that cheated their way to the key still set off the alarm when they used it.

The means by which a canary key is acquired is less important than knowing that someone (or increasingly something) has managed to find a way to gain access to it.

As AI-powered cyber attacks continue to evolve, we are likely to see more and more inventive techniques used to try to detect and distract them.

### [Cisco acquires startup Crimson Ray](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2026/m12/cisco-acquires-startup-crimson-ray.html?source=rss)
2026-12-14 · Cisco Newsroom · SentinelOne
Evidence: first-party · single source · full text

> Cisco continues to prioritize the integration of intelligent, governed workflows to support the world’s largest security operations, leveraging the data gravity of the Splunk...

Cisco Systems has acquired Crimson Ray, a startup focused on artificial intelligence security, to bolster its agentic security operations within the Splunk platform, according to insights from CRN.

The acquisition, announced by Kamal Hathi, senior vice president and general manager of the Splunk business unit, marks Cisco's fourth deal of 2026. Crimson Ray, founded six months ago by engineering veterans from companies including Google and Microsoft, developed an AI harness designed to unify disconnected security systems. This technology creates a reasoning layer that helps security teams reduce decision-making time.

By integrating Crimson Ray with Cisco’s extensive network, cloud and identity telemetry, the company aims to improve human-governed agentic operations. Financial terms were not disclosed. This move follows a series of strategic acquisitions by Cisco this year, including Galileo Technologies, Astrix Security and WideField Security, all intended to strengthen its AI, security and observability portfolios. These investments reflect a broader industry push to address security risks associated with AI agents and complex enterprise environments.

Cisco continues to prioritize the integration of intelligent, governed workflows to support the world’s largest security operations, leveraging the data gravity of the Splunk platform to provide comprehensive threat detection and identity governance.

### [AI Adoption Contributes to Cybersecurity Job Cuts, ISC2 Finds](https://www.infosecurity-magazine.com/news/ai-cybersecurity-job-cuts-isc2/)
2026-12-11 · Infosecurity Magazine
Evidence: press · single source · full text

> This represents an increase from 2025, when 20% of organizations were found to have made such moves

A quarter of organizations experienced cybersecurity layoffs in the past year, with AI a major contributing factor to staffing decisions, according to ISC2’s annual Cybersecurity Workforce Study.

More than half (52%) of respondents whose organizations who had undertaken layoffs in their cybersecurity teams pointed to AI adoption as a factor in these decisions.

The research revealed that 37% of organizations are implementing AI technologies that automate tasks to mitigate skills demands in security teams. This represents a sharp rise from 25% in 2025.

Additionally, 28% anticipated layoffs at their organization in 2027.

The ISC2 report, published on December 9, highlighted several other budgetary pressures experienced by cybersecurity teams over the past 12 months. More than a third (36%) of respondents experienced budget cuts, 38% had hiring freezes imposed and 34% saw freezes on promotions/raises.

This is despite 63% of cybersecurity professionals saying that their organization has a shortage of staff to prevent and troubleshoot security issues.

The main factors cited for the workforce shortages were lack of sufficient budget (29%) and not being able to find enough qualified talent (28%).

The study highlighted a number of negative impacts from the large volume of layoffs and other cutbacks in cybersecurity teams.

Nearly three-quarters of respondents (71%) said that reducing cybersecurity staff greatly increases the likelihood that an organization will experience a cyber breach. A similar proportion (75%) believed that organizations should be held accountable if they suffer a breach after cutting cybersecurity personnel.

Over three-quarters (77%) of professionals said they are currently experiencing moderate (42%) to high (35%) levels of workplace stress.

Those who reported staffing shortages at their organization were significantly more likely experience high levels of workplace stress (44%) than those who said their organization had the right number of staff (26%) or a surplus of staff (28%).

Around a third of respondents also reported either always or often experiencing various indicators, including exhaustion after work, work-related stress, reduced motivation and difficulty maintaining boundaries between work and personal time.

Organizations Turn to Outsourcing to Fill Cyber Workforce Gap

Many organizations have turned to third-party providers to try and plug the gap left by disruptions to internal cybersecurity teams.

Over a quarter (28%) of organizations are turning to outsourcing via IT service providers, such as managed service providers (MSPs) and temporary staff. This represents an increase from 2025, when 20% of organizations were found to have made such moves.

The largest increases in the use of outsourcing was observed in hospitality (up 14 percentage points), automotive (13), utilities (13) and transportation (12).

AI Creates Uncertainty Around Cyber Skill Needs

Nearly all (95%) respondents surveyed by ISC2 reported that their organization's security team has at least one skills need, 59% described the skills needs as critical or significant.

AI and machine learning (ML) was the most frequently cited skills need, at 41%.

However, 33% said that AI technologies are creating uncertainty about the skills their organizations will require in the future, up by 18 percentage points from 2025.

Beyond AI and ML, the next top cybersecurity skills needs were cloud security (31%), SecOps (28%), zero trust implementation (27%) and application security (26%).

Nearly all (92%) cybersecurity professionals surveyed revealed that they use AI tools or platforms in their current role. The most common use cases are researching and gathering information (63%), developing content such as reports and policies (52%) and completing administrative tasks such as emails (49%).

Around half (49%) use AI tools for technical tasks such as analyzing data.

Formal adoption of AI security tools within cybersecurity operations was found to be moving at a slower pace than personal use. Just 26% said their cybersecurity teams have already integrated security tools into their operations, while 22% were in the testing before deployment phase.

The largest organizations, with 10,000+ employees, were most likely to have integrated AI security tools into operations (34%), while small firms with under 100 employees were least likely (25%).

While AI is speeding up many security tasks, it is also creating new demands on professionals’ time. Over half (51%) of respondents said that reviewing or validating AI outputs saw the biggest increase in time across all activities measured.

Less than half (47%) said they have questioned whether the data behind AI outputs is trustworthy or uncompromised, while 44% have run into outputs that are inaccurate, incomplete or in need of too much correction.

Commenting on the findings, Scott Beale, CEO at ISC2, said: “Organizations of every kind are still trying to figure out the best ways to adopt, deploy, govern and secure AI. Cybersecurity professionals sit at a unique spot of knowing both the potential and risk this technology offers.”

### [Optiv consulting unit rebrands as Vobis ARC following acquisition](https://news.google.com/rss/articles/CBMingFBVV95cUxNbkhrUkFVQUVzakRGaTE0SWdweUtLSlczZEhtTUZYMFZXM3o5aEd2UkhJTk9mX0pQcGNUcndHSkJzbzctWXNxUnVHT1o5cHB1SVVIQUpRMEZIWXQ1eGRWUVZMWndtdk1tYzR6VG9aWWpKekRZbVAxb0h4aHRjZGotR3lsZ0NqYzBtU1VWQjgwcTlMNDBaLUVnODFES25LZw?oc=5)
2026-12-10 · Google News: Optiv · Optiv
Evidence: aggregator · aggregator only · no text

### [NCC Group H2 Earnings Call Highlights](https://news.google.com/rss/articles/CBMinwFBVV95cUxNVDBVam5OM19UM3k2THdIRFhzcDhIeHRrWWdZVWw0RmFrbmNoSl9HckhZc0ZpdE9aQzJiOGVKcTB5TmpiNzVtQTkzQ1gtbUhfbWd0SjhXNzBsWExfRE5uYjRqa2FMcHJlbUxQaUZKczBqcFlzdU94VkgzYm8ydEd2MjF4U2t1S2lRaVZpSl9QOEM1S1VpS0J5cEFSb1N3djQ?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group H2 Earnings Call Highlights](https://news.google.com/rss/articles/CBMilgFBVV95cUxPMEttdmtrdzRveUNybEZKTmZaUUwwdnFrMGlWYjltaEN1QWpreUJNUGtsTDhaQmc3QXVjRmdBZEZSSUoydi00UUVJVHkzM2VMNjVvblZVeUdUZm5TcnBRcTM4cDUwNGk5OERTZURMakk5VThDVW5KeUpEV001N2hxcmI0eEgyXzZReUgwTXFGLWlCc1UtcHc?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [Earnings call transcript: NCC Group posts FY 2026 turnaround as shares sink 18.8%](https://news.google.com/rss/articles/CBMizwFBVV95cUxNM0xuQzY0b0hLTDhvNkNPblNCQTFyRlNTS2ZVV0NEVEc5U3dWM1hiVmZGUEhaWTIzVjZOaVRhQzJBclpjUllsaklkM1JvZHdtQ082RlRWTEluMk1ScTJvLUNrSktKUTNVdjNtc3pJdGNaaXlnWTB4b1hVTzBYNzlJSk9KYjJYLVFMZ0tfRnFYczBGR1NxbnN3UHRtRG90MzByMlVvZzRTWk5BZ2VPaEVrUTNWaVNMZFZWVzYxNWdYS2doM1U3djhvb25WTjdHQTg?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group plc 2026 Q4 - Results - Earnings Call Presentation (NCCGF) 2026-12-10](https://news.google.com/rss/articles/CBMingFBVV95cUxQYkN5SWxLa0hKV0FVSXJBNnduRzZydUgxRGdiWTlHYm5jbXVoak90b3hhR2xwWU9SMFhwLURJbnNISGFmM3FPWEQyM1V2M0tOWExTNkhTeDFTM2RueE5adDZReVpJR0t2d3pGR3k2dl9yNjU4ZXlEZlNUSnNlTjM3U3FocU03S1kxSGRjME91U0laRlU4SzEtSWtiMWlUUQ?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [CrowdStrike Named a Market Shaper in the Inaugural Gartner® Emerging Market Quadrant™ for AI Trust, Risk, and Security Management (TRiSM) Services](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-market-shaper-inaugural-gartnerr-emerging)
2026-12-09 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · 2 sources · excerpt only

> We believe CrowdStrike is the only pure-play cybersecurity company in the upper-right quadrant of the report; we combine frontline services with the Falcon platform to deliver...

We believe CrowdStrike is the only pure-play cybersecurity company in the upper-right quadrant of the report; we combine frontline services with the Falcon platform to deliver stronger AI security and safety outcomes AUSTIN, Texas --(BUSINESS WIRE)--Dec.

### [WWT opens new Singapore office, expands Singapore Technology Centre and ramps up digital hires](https://news.google.com/rss/articles/CBMizwFBVV95cUxObGw1QU0yT3JfSXc3bEQ1T1E0c1ZQWnVlaVdRWG9Ddk9oc2JjYkxWYTlDekY0SU43SlJJRGhGNmxzc2I4RmFJRUtiZTlwellrYS1pM3RRUUlyRmpVbnJnX2pUR0J5cDR3YXBhbk9zLW8zc3lsR01xa0ZYY3lWNmZKNkxqb2lWZ05fcUQ4YkQ3UGZvdTdtdjhIYjA1QjlNcnBwZE8tRHdBTkNrY0tsbWc5NmVPZThzQXJBeGpQeEZ1NndiX0xQZ2paNU5tMlBtczQ?oc=5)
2026-12-09 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [Fortinet to Host OT Security Deep Dive Webcast for Investors](https://investor.fortinet.com/news-releases/news-release-details/fortinet-host-ot-security-deep-dive-webcast-investors)
2026-12-08 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> 08, 2026 (GLOBE NEWSWIRE) -- Fortinet ® (Nasdaq: FTNT), a global cybersecurity leader driving the convergence of networking and security, today announced that it will conduct a...

SUNNYVALE, Calif., Dec. 08, 2026 (GLOBE NEWSWIRE) -- Fortinet ® (Nasdaq: FTNT), a global cybersecurity leader driving the convergence of networking and security, today announced that it will conduct a webcast on OT (Operational Technology) Security with customer ExxonMobil for investors on Monday,

### [CrowdStrike Partners with CMU's CyLab to Advance the Science of Autonomous Cyber Defense](https://www.crowdstrike.com/en-us/blog/crowdstrike-and-carnegie-mellon-cylab-autonomous-cyber-defense/)
2026-12-08 · CrowdStrike Blog · CrowdStrike
Evidence: first-party · single source · full text

> AI-powered threats are identifying vulnerabilities, automating attacks, and executing at a speed no human team can match unassisted

Attackers are not waiting for defenders to catch up. AI-powered threats are identifying vulnerabilities, automating attacks, and executing at a speed no human team can match unassisted. Closing the gap requires answering fundamental scientific questions about how autonomous defense systems should work. This requires academic and industry partners to build together.

CrowdStrike is becoming a founding sponsor of Carnegie Mellon University's Cyber Autonomy Initiative, housed within the CyLab Security and Privacy Institute, one of the world's leading university security and privacy research institutes. By combining shared knowledge, research direction, and strategy, CMU and CrowdStrike aim to accelerate progress on problems neither could solve independently.

Why Carnegie Mellon

CMU's faculty includes influential researchers in both cybersecurity and computer science, and the Cyber Autonomy Initiative brings those disciplines together the way the current moment demands. CyLab consistently produces research that is critical to practitioners. Incalmo is a recent example of work that sits squarely at the intersection of AI and real-world cyber defense.

"We've been impressed by the research coming out of the university and how closely it aligns with our own R&D and what we're seeing in the real world," said Sven Krasser, CrowdStrike's Chief Research Officer. "I'm very optimistic about what we can accomplish together."

What CrowdStrike Brings

CrowdStrike brings operational knowledge earned by protecting customers against real adversaries every day, alongside advanced AI capabilities purpose-built for cybersecurity. The CrowdStrike Cyber Superintelligence Lab, announced in September 2026, is where this research lives.

CrowdStrike SafeMind, an AI factory producing post-trained models and purpose-built harnesses, uses adversarial co-evolution to continuously pit two specialized models against each other. Red Tempest simulates attacks and finds weaknesses. Blue Solano develops defensive responses. Each iteration makes both systems stronger.

This operational depth helps CMU researchers ground their work in the constraints that determine whether emerging security technologies can be deployed: speed, accuracy, cost, and scalability.

The Hard Problems Ahead

What makes this partnership valuable is what neither organization can answer alone. The field still lacks consensus on foundational problems: What does a properly designed cyber range look like that is representative of real networks and their weaknesses? Which benchmarks measure progress in cyber defense, rather than convenient proxies? How should defensive AI systems approach recursive self-improvement?

These are unsolved problems with direct consequences for how the next generation of defensive tools gets built. CyLab Cyber Autonomy Initiative co-director Lujo Bauer, a professor of Electrical and Computer Engineering at CMU, explains: "We need to understand how these systems behave in complex, real-world environments and how they can be deployed safely, reliably, and effectively."

Vyas Sekar, the initiative's other co-director and the Tan Family Professor of Electrical and Computer Engineering, frames the shared goal: "One of our central goals is to move beyond isolated demonstrations of AI capabilities and understand how autonomous attackers and defenders interact in realistic, complex systems."

Building What Defenders Need

The cybersecurity industry needs longer-term foundational research guided by what is happening in the field. CrowdStrike sees this partnership as a way to do both: Contribute the operational grounding that makes academic research immediately relevant, and benefit from the scientific rigor that turns promising ideas into durable capabilities.

"This isn't a problem that any one organization can solve alone," Krasser said. "It's a team effort."

Additional Resources

Learn more at the Cyber Superintelligence Lab Research Hub

Recent research: How CrowdStrike SafeMind Decision Models Catch Malicious Prompts at Scale

Recent research: Hidden in the Weights: Supply Chain Risk from Backdoored LoRA Models

Additional research: When AI Guardrails Expose Vulnerabilities

### [News - teissAwards2027 shortlist announced](https://news.google.com/rss/articles/CBMiekFVX3lxTE5Od2NPWlE0cTZHZWE3djNSYlc0MndPVFQ5N2RENGFHUTdkLXFlWWlWZjZ3ellHRzZsVXVGWkNZa0lwTGFDcTR6NFdBc0NoUW9yekNObENxRGRGS2hSYmlUU1g5UkMzWTBudlN4bjktU01MRFcxcEVRNVVn?oc=5)
2026-12-07 · Google News: SonicWall · SonicWall
Evidence: aggregator · aggregator only · no text

### [Data centers in space. (T-Minus: Space-Cyber Briefing)](https://thecyberwire.com/podcasts/tminus-space-cyber-briefing/735/notes)
2026-12-06 · CyberWire Daily
Evidence: press · single source · full text

> However, what was once though of as at least several years away could now see prototypes being set to launch by the end of 2027

As AI continues to grow more powerful, demand for innovate space-based solutions could become a reality sooner than expected.

Host Maria Varmazis sits down with Dave Bittner and Brandon Karpf to discuss the push to move data centers into space. However, what was once though of as at least several years away could now see prototypes being set to launch by the end of 2027.

Like what you heard? Be sure to subscribe to our free Signals and Space Briefing⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠, our Sunday newsletter covering the intersection of cybersecurity and space. Subscribe at: ⁠⁠⁠⁠⁠⁠⁠https://thecyberwire.com/newsletters/signals-and-space⁠⁠⁠⁠⁠⁠⁠

Is there a topic or person you’d like to hear on our show? You can send your questions and feedback to ⁠⁠⁠⁠⁠⁠⁠space@n2k.com⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠. You can also fill our our audience survey: ⁠⁠⁠⁠⁠⁠⁠https://www.surveymonkey.com/r/NJYCN2P ⁠⁠⁠⁠⁠⁠⁠

T-Minus: Space-Cyber Briefing is a production of N2K CyberWire. ⁠⁠⁠⁠⁠⁠⁠N2K⁠⁠⁠⁠⁠⁠⁠ is your nexus for discovery and connection for people, technology, and ideas shaping the future of secure innovation. Learn how at ⁠⁠⁠⁠⁠⁠⁠n2k.com⁠⁠⁠⁠⁠⁠⁠.

### [3M expands AWS partnership for AI transformation](https://news.google.com/rss/articles/CBMilgFBVV95cUxOMXdsc1VLM1VpNzluRjNJZUlDbVc1RnRwdUpDbEljUkFXMnA2M1R2ZUFRRHRkV0YyemlZSGJtT094bzN1c2wxM1k2cXZPcFpaUTRrQmJXMmFrbGUzNHJsTDVCT203U0cxVzd4TnEya1Q3NWJ6amhBN0F2c20zOW1MZ0dQMG9UZ1R5NF9BbF9RQlp5UGhuaXc?oc=5)
2026-12-05 · Google News: SonicWall · SonicWall
Evidence: aggregator · aggregator only · no text

### [Should you worry about AI cracking the encryption on your bank account? Here’s what to know.](https://www.guidepointsecurity.com/newsroom/should-you-worry-about-ai-cracking-the-encryption-on-your-bank-account-heres-what-to-know/)
2026-12-04 · GuidePoint Security Newsroom · GuidePoint Security
Evidence: first-party · single source · full text

> December 4, 2026 – Published on MarketWatch People should not be alarmed about technology companies’ warning this week that current encryption standards can’t withstand...

December 4, 2026 – Published on MarketWatch

People should not be alarmed about technology companies’ warning this week that current encryption standards can’t withstand advancements in artificial intelligence — but they should focus on taking a few actions that can shore up their personal defenses against external attacks, experts said.

Late Wednesday, major tech companies including OpenAI, Anthropic, Google, Microsoft, Apple, Amazon, Oracle and Cloudflare issued a joint message saying current encryption algorithms need to be upgraded to new standards. These cryptographic systems use mathematical algorithms that scramble data and make it unreadable without the appropriate key. This helps keep sensitive data and other information confidential.

The warnings come as many Americans are feeling rattled by a spate of outages last month that temporarily hampered their ability to check emails, take airplane flights or access their accounts at certain banks. The tech companies’ warning was a call for companies that hold sensitive information to beef up their encryption models so that they don’t end up hurting average people.

Consider the current way encryption algorithms work: Encryption algorithms are deliberately published and are essentially niche locks that are picked by people around the world. The locks that don’t break are the strongest ones, having withstood years of testing and scrutiny, Paul Keener, senior security strategist at GuidePoint Security, told MarketWatch.

But with artificial intelligence now able to work relentlessly discover weaknesses and eventually pick the locks apart, “the game is changing,” Keener said, and encryption algorithms need to evolve.

Read More HERE.

### [PwC partners with agentic cybersecurity provider Armadin](https://news.google.com/rss/articles/CBMingFBVV95cUxOTHlGaFFzZmIzQ3dSbjdoZkNYZUFVT1RzVnNxeVozbjlTMnU4UVA0ZEZDdzNxWDRyMC14dXhUaTVqUGxlZFJhejFrV1FSMmpFNjhRcVlxT3NLb3BqYXQ2TGdjRXJnV21qMl9aNWRuVlpqRmF4ZVY1X1NQVE5nMGNkNWVfV3BnREt6R0VteDcxZ056Z1E5X3E0R1cydFI2Zw?oc=5)
2026-12-04 · Google News: PwC · PwC
Evidence: aggregator · aggregator only · no text

### [PwC appoints Zia Paton as Workforce Transformation leader for South East Asia](https://news.google.com/rss/articles/CBMitwFBVV95cUxPQjd1SW54YmNXSTY5NXN5TTNKXzZkaHJpWmxXbGItdkdDMmlzNmRNdGNRRU83V1IxU0dYQ3RKakRROTg5QjJqYnl3MEppY25SLTZxUTZadmVoRmUyemdPSGMxVkRTaks4amFxZmFFa3pDWkVrX1J5aW1Dc3N5UFhZR3gxelNuLVZQa1BRN1VPLWNJQ1BFTUFLLTczSHF4NHJhZHZld3NpU2hpQ1c0aUV1RVBiYUdESVHSAbwBQVVfeXFMUGFSYzZ6MU9kU080cnV4bkE5TEdkcVBGcUpjY3lVNXY0MGplbDhuaGJkbXZlTElkdzhLU00tTFBtWkxkMThrWmJEWHpuU2w4LXU5TG0yazcyM1J0TlVrcVMydzRfWllSVzdoLW1Sek12eThhc3VaVU1ad3VlemItYl80dkQ3OURfbGJRekxyTWE3MkUyalBCNlY5UVVaNnBPWEhpTHVIN2RqX08zUjE0WjJGR2V6anZwekpUUDk?oc=5)
2026-12-04 · Google News: PwC · Zscaler
Evidence: aggregator · aggregator only · no text

### [IBM CEO Urges Immediate Action on Post-Quantum Security, Points to Technology and Expertise Available Today](https://newsroom.ibm.com/2026-12-03-ibm-ceo-urges-immediate-action-on-post-quantum-security,-points-to-technology-and-expertise-available-today)
2026-12-03 · IBM Newsroom · IBM Security
Evidence: first-party · single source · full text

> We already know that AI is helping find newer and faster attacks than previously understood, in addition to the “harvest now, decrypt later” attacks that are already underway

ARMONK, N.Y. - IBM (NYSE: IBM) strongly supports the NSA’s directive to accelerate the transition to post-quantum cryptography. We already know that AI is helping find newer and faster attacks than previously understood, in addition to the “harvest now, decrypt later” attacks that are already underway. The work to replace cryptography must start now, and it requires a partner with the necessary technology and expertise. IBM has invested for years in solving this problem. We helped develop three of the four NIST post-quantum cryptography standards the world is now adopting, and our scientists have written and contributed to many of the libraries inside this work. Our researchers and engineers have deep expertise on this topic. We have already engineered post-quantum protections into IBM z17, LinuxONE 5, and Power11. And we deliver the software — including Red Hat OpenShift, IBM SDK Java Version 8, HashiCorp Vault, and IBM Quantum Safe — and services organizations need to discover vulnerable cryptography, assess exposure, and deploy quantum-safe defenses. IBM began its own migration earlier this decade, targeting resilience against the most relevant security risks. We are actively working with businesses and governments to accelerate their transitions as well. The time to act is now!

Media contact:

Steve Tomasco IBM stomasc@us.ibm.com

### [Tech Giants Back Push To ‘Accelerate’ Post-Quantum Encryption Shift: ‘This Is Coming’](https://www.guidepointsecurity.com/newsroom/tech-giants-back-push-to-accelerate-post-quantum-encryption-shift-this-is-coming/)
2026-12-03 · GuidePoint Security Newsroom · GuidePoint Security
Evidence: first-party · single source · full text

> The statement released Wednesday pushes for the industry to adopt post-quantum cryptography “as soon as possible” in the wake of concerns that AI could be used to discover...

Tech Giants Back Push To ‘Accelerate’ Post-Quantum Encryption Shift: ‘This Is Coming’

Posted by: GuidePoint Security

< 1 min read

December 3, 2026 – Published on CRN

Tech industry titans are urging an acceleration in the efforts to implement new forms of encryption believed to be resistant to potential compromise by ultra-powerful quantum computers in the future, according to a joint statement from the eight companies.

The statement released Wednesday pushes for the industry to adopt post-quantum cryptography “as soon as possible” in the wake of concerns that AI could be used to discover weaknesses in encryption methods. It was signed by both of the largest frontier AI labs, Anthropic and OpenAI, as well as by Amazon, Apple, Cloudflare, Google, Microsoft and Oracle.

Thus far, the timeframe for the arrival of quantum computing technology that can defeat existing data encryption has not been given a firm date, and estimates vary widely.

However, the disclosures by Anthropic and the resulting responses from government and tech giants would appear to suggest there is now even greater uncertainty around how long the industry will be able to trust existing encryption methods. That points to the need for much more urgency around the issue, the statements indicate.

Without a doubt, “it’s not something that we can ignore,” said Gary Brickhouse, CISO at GuidePoint Security.

“You should be thinking about this right now,” Brickhouse told CRN. “It’s a stark reminder to security professionals that this is going to happen. This is coming.”

Read More HERE.

### [CrowdStrike Named the Frost Radar™ Visionary Leader for Endpoint Security](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-frost-radartm-visionary-leader-endpoint)
2026-12-03 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · 2 sources · excerpt only

> 3, 2026-- CrowdStrike (NASDAQ: CRWD) today announced it has been named the Visionary Leader in the Frost

CrowdStrike ranked highest in Growth and Innovation among all vendors, defining the new era of endpoint security: securing AI agents where they execute AUSTIN, Texas --(BUSINESS WIRE)--Dec. 3, 2026-- CrowdStrike (NASDAQ: CRWD) today announced it has been named the Visionary Leader in the Frost

### [Proofpoint Named a Leader in the 2026 Gartner Magic Quadrant for Email Security](https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-named-leader-2026-gartner-magic-quadrant-email-security)
2026-12-03 · Proofpoint Blog · Proofpoint
Evidence: first-party · 10 sources · full text

> “As malicious actors increasingly leverage agentic AI, attacks are getting better at emulating normal behavior, making them harder for behavioral detection models to identify

Proofpoint recognized for its Ability to Execute and Completeness of Vision as email security evolves for the agentic AI era

SUNNYVALE, Calif., December 3, 2026 – Proofpoint, Inc., a global leader in human and agent cybersecurity, today announced it has been named a Leader in the 2026 Gartner Magic Quadrant for Email Security. This marks the tenth time Proofpoint has been recognized as a Leader in Gartner Magic Quadrant research covering email security, including seven consecutive times through 2015 and each edition published since the report returned in 2024. Additionally, in the companion 2026 Gartner Critical Capabilities for Email Security report, Proofpoint received the highest or tied-for-highest score in all five use cases: Core Email Protection, Outbound Security, Integrated Email Security, AI-Era Threat Defense and Observability, and Communication and Collaboration Security.

Gartner evaluated 19 vendors for its November 2026 report and recognized Proofpoint as a Leader for its Ability to Execute and Completeness of Vision, with Proofpoint highest in Execution.

“We believe being named a Leader reflects both the strength of our email security today and where we are taking the market next,” said Tom Corn, executive vice president and general manager, Threat Protection Group at Proofpoint. “As malicious actors increasingly leverage agentic AI, attacks are getting better at emulating normal behavior, making them harder for behavioral detection models to identify. Email security has to evolve from simply identifying what looks like abnormal behavior to understanding the context and intent behind an interaction. That is what we are building at Proofpoint.”

Email remains a primary entry point for cyberattacks, but the nature of those attacks is changing rapidly. Proofpoint has observed a 46% year-over-year increase in email threat volume, while campaigns such as business email compromise (BEC) have increased 27%. At the same time, attackers are increasingly exploiting trusted identities and legitimate services and using AI to make social engineering more convincing and scalable. These attacks often lack the malicious payloads and other obvious indicators that traditional defenses were built to detect.

As threats become harder to distinguish from legitimate business interactions, organizations need email security that goes beyond analyzing content in isolation. Effective protection increasingly depends on understanding who is communicating, the context of the relationship, and the intent behind an interaction, while connecting signals across email, collaboration applications, and the browser.

Proofpoint has continued to advance its threat protection platform to address this changing landscape. Key innovations over the past year include:

Advancing email protection with intent-based defense: Proofpoint introduced its Agentic Collaboration Security system, bringing together the Proofpoint Knowledge Graph, Nexus Intent-Based Detection, and purpose-built security agents. Nexus analyzes business context, relationships, and threat intelligence to determine the intent behind an interaction, helping detect sophisticated threats that may otherwise appear legitimate.

Unifying gateway and API-based email protection: Proofpoint brought together its Secure Email Gateway and Core Email Protection API within an integrated architecture, combining pre-delivery and post-delivery protection with shared threat intelligence, behavioral signals, and investigation workflows. Core Email Protection API is now integrated into Threat Protection Workbench, providing security teams with a unified view of inbound and internal threats and the broader attack chain.

Extending continuous protection from email into the browser: Proofpoint introduced Advanced Browser Protection, connecting email threat intelligence with browser-native protection to help stop attacks that weaponize links after delivery, abuse authentication workflows, steal credentials, or otherwise move from the inbox into the browser.

Using agents to reduce manual security operations: New agentic capabilities automate labor-intensive investigation and response tasks, including reconstructing attacks, identifying related messages, and determining blast radius. The Satori Abuse Mailbox Agent also automates the analysis of user-reported email, helping security teams respond consistently while reducing analyst workload.

Deepening protection for Microsoft 365 environments: Proofpoint continues to expand its integration with Microsoft, including Core Email Protection API for Microsoft 365 and participation in Microsoft's Integrated Cloud Email Security ecosystem, giving organizations greater flexibility to strengthen native Microsoft protections with Proofpoint's threat intelligence and detection capabilities.

Proofpoint analyzes trillions of emails, URLs, and attachments annually across more than 3.4 million customers, providing a global view of attacker infrastructure, techniques, and campaigns. This intelligence powers protection across email, collaboration, and browser environments, and helps organizations identify emerging attacks before they become widespread.

For more information on Proofpoint’s Core Email Protection offering, please visit: https://www.proofpoint.com/us/products/threat-protection

Read our blog at: https://www.proofpoint.com/us/blog/threat-protection/proofpoint-named-leader-2026-gartner-magic-quadrant-email-security

Gartner Disclaimer

Gartner, Magic Quadrant for Email Security, Max Taggett, Franz Hinner, Deepak Mishra, 23 November 2026

Gartner, Critical Capabilities for Email Security, Franz Hinner, Max Taggett, Deepak Mishra, 30 November 2026

Gartner does not endorse any company, vendor, product or service depicted in its publications, and does not advise technology users to select only those vendors with the highest ratings or other designation. Gartner publications consist of the opinions of Gartner’s business and technology insights organization and should not be construed as statements of fact. Gartner disclaims all warranties, expressed or implied, with respect to this publication, including any warranties of merchantability or fitness for a particular purpose.

Gartner and Magic Quadrant are trademarks of Gartner, Inc., and/or its affiliates.

The highest score is shared between two vendors for Core Email Protection Use Case.

About Proofpoint, Inc.

Proofpoint, Inc. is a global leader in human and agent cybersecurity, securing how people, data, and AI agents connect across email, cloud, and collaboration tools. Proofpoint is a trusted partner to over 80 of the Fortune 100, over 14,000 large enterprises, and millions of smaller organizations in stopping threats, preventing data loss, and building resilience across people and AI workflows. Proofpoint’s collaboration, data, and AI security platform helps organizations of all sizes protect their people, defend their data, and adopt AI securely and confidently. Learn more at www.proofpoint.com.

Connect with Proofpoint on LinkedIn

Proofpoint is a registered trademark or tradename of Proofpoint, Inc. in the U.S. and/or other countries. All other trademarks contained herein are the property of their respective owners.

### [They Fatally Shot People. One Killed a Dog. DHS Hired Them Anyway](https://www.wired.com/story/they-fatally-shot-people-one-killed-a-dog-dhs-hired-them-anyway/)
2026-12-02 · Wired Security
Evidence: press · single source · full text

> The autopsy found seven gunshot wounds, several of them from behind

On the evening of March 16, 2023, a 15-year-old girl was doing her makeup in her bedroom at her home outside Casa Grande, Arizona, when she heard gunshots outside. She looked out the living room window and saw a man standing over and pointing his gun at another man lying on his stomach outside her house, according to a deposition. She turned and ran to her room. Then, she later testified, she heard more shots.

The man on the ground was 36-year-old Micheal Obregon, a family friend. According to court records, the man with the gun was sheriff’s deputy Brady Gibson, who had stopped Obregon minutes earlier for running a stop sign on an unplated dirt bike. Obregon got off his bike, exchanged words with the deputy, and then ran for it but tripped. Gibson later testified that as he climbed onto Obregon's back to cuff him, Obregon pulled a gun. Gibson scrambled backward and opened fire. The autopsy found seven gunshot wounds, several of them from behind.

A neighbor said in a sworn declaration that she heard Gibson fire five or six shots, yell "I bet you're scared of me now!" and then fire three more rounds. Gibson denied saying it.

Obregon's widow later sued Gibson for wrongful death on Micheal’s behalf. In a summary judgment, the court ultimately sided with Gibson on the grounds of qualified immunity, which gives police officers broad protections from personal civil lawsuits. But long before the case concluded, he had a new job: criminal investigator with Homeland Security Investigations, the investigative arm of Immigration and Customs Enforcement.

A WIRED investigation has identified 25 people hired by Department of Homeland Security agencies after careers in local and state law enforcement that involved fatal shootings, deaths in custody, misconduct allegations, or findings of wrongdoing. Some had been fired, resigned under investigation, or faced civil-rights lawsuits over their conduct.

WIRED traced their careers through sworn federal affidavits, state police records, court filings, and leaked DHS personnel data, independently verifying their identities and employment histories. The 25 confirmed cases represent a minimum count, not a measure of how common such histories are across DHS. While whistleblowers and investigators have raised alarms about skipped background checks and shortened training for former police officers during ICE’s hiring surge, WIRED found that DHS was hiring officers with serious misconduct allegations long before Donald Trump returned to office. This dovetails with WIRED’s findings earlier this year that veteran members of US Customs and Border Protection paramilitary units were at the heart of the violent incidents that characterized federal immigration surges in Los Angeles, Chicago, Minnesota, and elsewhere.

Five of the agents DHS hired, including Gibson, had fatally shot someone. One was Kha Duong, a Jacksonville, Florida, sheriff's officer whom the state attorney’s office determined unintentionally fired a shot that killed a man in 2022, as other officers were using Tasers. Duong resigned 10 days later while the shooting was under an independent review. In 2025, he joined ICE as a deportation officer in Florida.

### [CrowdStrike Named a Leader in the Inaugural 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems (ISOC) and a Leader in the 2026 Gartner® Magic Quadrant™ for SIEM](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-inaugural-2026-gartnerr-magic-0)
2026-12-02 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · 10 sources · excerpt only

> Positioned furthest right for Completeness of Vision and highest for Ability to Execute among all vendors evaluated in the 2026 Gartner® Magic Quadrant™ for ISOC, we believe...

Positioned furthest right for Completeness of Vision and highest for Ability to Execute among all vendors evaluated in the 2026 Gartner® Magic Quadrant™ for ISOC, we believe CrowdStrike drives the shift to the agentic SOC AUSTIN, Texas --(BUSINESS WIRE)--Dec.

### [Rapid7 Named a Leader in the 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems](https://www.rapid7.com/blog/post/so-rapid7-named-leader-2026-gartner-magic-quadrant-integrated-security-operations-center-systems-isocs)
2026-12-02 · Rapid7 Blog · Rapid7
Evidence: first-party · 6 sources · full text

> The importance of exposure management in the SOC Rapid7 Incident Command, part of the Rapid7 Command Platform, brings together SIEM, SOAR, DFIR, attack surface management and...

Recognized for Completeness of Vision and Ability to Execute.

We are proud to share that Rapid7 has been recognized as a Leader in the 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems.

Our perspective: less stitching, more stopping threats

Most security teams don't struggle to find tools. They struggle to make them work together. We believe SOC analysts lose too much of their day moving between consoles and matching alerts to assets by hand, which is time not spent stopping threats.

To us, an integrated approach to security operations means detection, investigation and response working from the same data and the same view, so analysts can get from "what fired?" to "what do we do about it?" faster.

The importance of exposure management in the SOC

Rapid7 Incident Command, part of the Rapid7 Command Platform, brings together SIEM, SOAR, DFIR, attack surface management and threat intelligence. We built it on the idea that exposure management, and the context it brings, belongs inside the SOC, not next to it. In our view, when an alert arrives with what we know about the asset and how exposed it is, analysts can prioritize what matters instead of working from separate vulnerability reports and alert queues.

Context to act, not another console to check

We believe adopting an integrated SOC shouldn't be all-or-nothing. Incident Command is available in tiers from Essentials to Ultimate, so teams that want extra coverage can add managed services. That helps resource-pressured teams to start with what they need and grow at their own pace, spending less time building and maintaining integrations and more time on investigations.

To us, security operations work best when analysts have the context to act, not another console to check. We're proud to be recognized as a Leader in this Magic Quadrant, and we believe it reflects our focus on bringing detection, response and exposure context together for our customers. ⠀The Gartner Magic Quadrant evaluates vendors based on their Ability to Execute and Completeness of Vision. We are honored to be included among the recognized vendors in this important report. Learn more about the Gartner Magic Quadrant here.

⠀

Gartner, Magic Quadrant for Integrated Security Operations Center Systems, Angel Berrios, Kevin Schmidt, Eric Ahlm, 24 November 2026.

Gartner does not endorse any vendor, product or service depicted in its research publications, and does not advise technology users to select only those vendors with the highest ratings or other designation. Gartner research publications consist of the opinions of Gartner’s research organization and should not be construed as statements of fact. Gartner disclaims all warranties, expressed or implied, with respect to this research, including any warranties of merchantability or fitness for a particular purpose.

GARTNER is a registered trademark and service mark of Gartner, Inc. and/or its affiliates in the U.S. and internationally. MAGIC QUADRANT is a registered trademark of Gartner, Inc. and/or its affiliates and is used herein with permission. All rights reserved.

### [Fortinet and Crime Stoppers International Expand Partnership to Help Keep Students Safe Online Worldwide](https://investor.fortinet.com/news-releases/news-release-details/fortinet-and-crime-stoppers-international-expand-partnership)
2026-12-02 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> Collaboration brings together Crime Stoppers International’s global crime prevention mission and the Fortinet Training Institute’s free cybersecurity education for primary and...

Collaboration brings together Crime Stoppers International’s global crime prevention mission and the Fortinet Training Institute’s free cybersecurity education for primary and secondary schools worldwide SUNNYVALE, Calif., Dec. 02, 2026 (GLOBE NEWSWIRE) -- News Summary Fortinet ® (NASDAQ: FTNT), a

### [OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots](https://openai.com/index/expanding-our-salesforce-partnership)
2026-12-02 · OpenAI Blog
Evidence: first-party · single source · full text

> With the enhanced Salesforce plugin now in beta, go-to-market teams can talk through customer information by voice in ChatGPT and delegate ongoing work to dots, OpenAI’s...

With the enhanced Salesforce plugin now in beta, go-to-market teams can talk through customer information by voice in ChatGPT and delegate ongoing work to dots, OpenAI’s proactive agents. The enhanced Salesforce plugin adds workflows from Marketing Cloud and Revenue Cloud alongside new Sales Cloud skills. Teams that already use Salesforce can spend less time pulling together customer information and more time responding to customer needs, improving campaigns and moving deals forward, without having to move their data or replace the processes they already use.

### [GuidePoint Security Appoints David French as Chief Commercial Officer](https://www.guidepointsecurity.com/newsroom/guidepoint-security-appoints-david-french-as-chief-commercial-officer/)
2026-12-01 · GuidePoint Security Newsroom · GuidePoint Security
Evidence: first-party · single source · full text

> (December 1, 2026) — GuidePoint Security, the cybersecurity advisor and services partner organizations rely on to protect what matters most, today announced the appointment of...

New CCO role strengthens commercial execution as GuidePoint enters next phase of growth

RESTON, Va. (December 1, 2026) — GuidePoint Security, the cybersecurity advisor and services partner organizations rely on to protect what matters most, today announced the appointment of David French as Chief Commercial Officer (CCO).

French joins as AI changes the pace of cybersecurity and enterprises increasingly look to trusted partners for expertise and tailored security solutions. In this newly created role, French will lead commercial strategy and execution, working with GuidePoint’s sales, services and operations teams to accelerate growth and connect customers with the company’s cybersecurity expertise faster. French will report to CEO Scott Rachford.

“GuidePoint’s strength lies in our independent expertise, deep technical capabilities and ability to help customers make informed decisions,” said Rachford. “David’s deep experience in building and scaling cybersecurity organizations will help us bring the full breadth of those capabilities to more customers, while continuing to deliver the personal service they expect.”

French brings more than two decades of cybersecurity leadership experience, having held executive positions at Qualys, Transmit Security, Apiiro and Halcyon. His career spans emerging innovators and established market leaders, with a focus on scaling commercial organizations and helping enterprises address complex security challenges.

“The market and attack surface are evolving at an unprecedented pace, and enterprises need an advisor who can help them keep up,” French added. “Customers come to GuidePoint because they trust the people and the expertise behind them. They get the depth of a specialist and the scale of a national firm, with a focus on measurable security outcomes. I’m excited to make that advantage even more powerful as the company grows.”

For more information on GuidePoint Security, please visit guidepointsecurity.com.

About GuidePoint SecurityGuidePoint Security helps organizations overcome the most complex cybersecurity challenges, mature their security posture, minimize risk and ensure compliance. As a trusted cybersecurity advisor and partner, GuidePoint keeps people, data, and operations safe. We deliver tailored cybersecurity services and offerings that adapt and scale to safeguard the nation’s leading organizations today, while preparing them to confidently face tomorrow’s cyber challenges. More than 5,600 organizations of all sizes and across every industry, and all U.S. cabinet-level agencies, rely on GuidePoint to strengthen their defenses and reduce risk. Stronger Together. Protecting What’s Next. Learn more at guidepointsecurity.com.

### [OpenAI and AWS expand partnership at re:Invent](https://openai.com/index/openai-aws-reinvent-2026)
2026-12-01 · OpenAI Blog
Evidence: first-party · single source · full text

> Pairing Continuum’s vulnerability discovery and proposed fixes with OpenAI Daybreak independent review helped us improve the quality of those fixes in our evaluations

“Through our work as an early co-design partner on AWS Continuum, we’re helping shape solutions to the challenges our security team faces, to democratize access to the most impactful tools defenders need. Pairing Continuum’s vulnerability discovery and proposed fixes with OpenAI Daybreak independent review helped us improve the quality of those fixes in our evaluations. By automating routine discovery and remediation tasks, our engineers can focus on more complex policy and operational decisions that require human judgment. This enables us to scale remediation without compromising the rigor that security demands.”

### [CrowdStrike Surpasses $5 Billion in AWS Marketplace Sales](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-surpasses-5-billion-aws-marketplace-sales)
2026-12-01 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 1, 2026-- AWS re:Invent 2026 -- CrowdStrike (NASDAQ: CRWD) today announced it has surpassed $5 billion in

CrowdStrike adds $3 billion in AWS Marketplace sales in less than two years; AI safety drives demand for consolidation on the Falcon platform AUSTIN, Texas & LAS VEGAS --(BUSINESS WIRE)--Dec. 1, 2026-- AWS re:Invent 2026 -- CrowdStrike (NASDAQ: CRWD) today announced it has surpassed $5 billion in

### [CrowdStrike Named AWS Global Security Partner of the Year for the Second Consecutive Year](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-aws-global-security-partner-year-second)
2026-12-01 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 1, 2026-- AWS re:Invent 2026 – CrowdStrike (NASDAQ: CRWD) today announced it has won five AWS Partner Awards, including the Global

Five AWS Partner Awards recognize CrowdStrike's leadership in security, AI innovation, and Marketplace growth AUSTIN, Texas & LAS VEGAS --(BUSINESS WIRE)--Dec. 1, 2026-- AWS re:Invent 2026 – CrowdStrike (NASDAQ: CRWD) today announced it has won five AWS Partner Awards, including the Global

### [CrowdStrike and NVIDIA Bring High-Performance AI Inference to Falcon Guardian](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-and-nvidia-bring-high-performance-ai-inference)
2026-12-01 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 1, 2026-- NVIDIA GTC 2026 – CrowdStrike (NASDAQ: CRWD) today announced an expanded collaboration with

Expanded collaboration aims to accelerate Falcon Guardian with NVIDIA Groq 3 LPX, which delivered up to 20x faster input processing in testing AUSTIN, Texas & WASHINGTON --(BUSINESS WIRE)--Dec. 1, 2026-- NVIDIA GTC 2026 – CrowdStrike (NASDAQ: CRWD) today announced an expanded collaboration with

### [CrowdStrike Brings the AI Kill Switch to OpenShell with NVIDIA](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-brings-ai-kill-switch-openshell-nvidia)
2026-12-01 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 1, 2026-- NVIDIA GTC 2026-- CrowdStrike (NASDAQ: CRWD) today announced an expanded collaboration with

Expanded integration brings Falcon Guardian's AI Kill Switch to OpenShell, giving defenders the power to stop rogue agents where they execute AUSTIN, Texas & WASHINGTON --(BUSINESS WIRE)--Dec. 1, 2026-- NVIDIA GTC 2026-- CrowdStrike (NASDAQ: CRWD) today announced an expanded collaboration with

### [Softchoice CEO To Exit WWT To ‘Begin A New Chapter’ After Successful Mega-Merger](https://news.google.com/rss/articles/CBMivgFBVV95cUxQUERSTUJzZzFkS1RqczZpT3JsNnFxN0libWZlOVdmejh5c1pEY3hQZGRveUkyTFVtX3VnNk1yQUxoTTJySXhVRkZjN2xMTkJVZnJMbW5tSjFBNEJ6aURBZmVkd0JvcGw2NzJQc05tRV92U1FWVHRjZVNBNWJ1dEoxOGpQZWNJb3VJSDhSeGJxdjNPblRnaW9jLTJVTHM5Z0ZmNTFHU0dMZndNLUc4RzdTREFDSHdremhmUlpWc2J3?oc=5)
2026-12-01 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [Snyk Named a Leader in the 2026 Gartner® Magic Quadrant™ for Application Security Testing (AST)](https://snyk.io/blog/snyk-named-leader-2026-gartner-magic-quadrant-application-security-testing/)
2026-12-01 · Snyk Blog · Snyk
Evidence: first-party · 10 sources · full text

> Continuously tests applications and AI agents, leveraging Agent Red Teaming, and returns validated proof of what an attacker could actually exploit, so no loop grades its own work

We are excited to share that Snyk has been recognized as a Leader in the 2026 Gartner Magic Quadrant for Application Security Testing (AST).

This recognition, we believe, reflects our focus on securing software at every stage of its development, from the code AI writes to the agents and applications it runs. Developers are building alongside AI coding assistants and agents, organizations are shipping AI-native applications, and the software supply chain now includes models, MCP servers, and agent skills alongside open source packages.

AI has put skilled attacks within reach of almost anyone, and the attacks are running continuously. Frontier-class models are used to probe apps constantly, and they can chain together low-severity issues into new exploits. In our view, AI security has to cover all of it, helping teams find, fix, prevent, and validate vulnerabilities across code, agents, and applications. And it requires a deterministic, independent validator that works at machine speed.

Expanding the platform with Evo

This year, Snyk expanded the Snyk AI Security Platform with Evo by Snyk, a suite of agent-native security solutions that secure, protect, and govern AI-driven development across three loops: the code artifact, the AI workforce, and the AI applications teams build. Evo now spans four solutions:

Evo Agentic AppSec: Secure the code artifact. AI security agents that find, fix, and block vulnerabilities at the speed agents write code, with every result verified independently. This includes Snyk Secrets for blocking leaked credentials.

Evo Agentic Development Security (ADS): Protect the AI workforce. Governs what AI coding agents use, what they do, and what they generate, from the MCP servers and skills they pull in to the code they write. This includes Snyk Studio for real-time guidance in AI coding workflows.

Evo AI-SPM: Govern every AI app you build. Discovers and assesses risk of the models, agents, skills, and MCP servers in your software, generates a live AI-BOM, and turns AI policy into enforceable controls.

Evo Continuous Offensive Security (COS): Validate every loop. Continuously tests applications and AI agents, leveraging Agent Red Teaming, and returns validated proof of what an attacker could actually exploit, so no loop grades its own work.

As AI takes on more of the work of building and securing software, we believe independent validation is critical. The output of AI models and agents, whether code, fixes, or actions, needs a separate, deterministic layer to verify it. That is why Snyk pairs frontier AI reasoning with our deterministic engines and ten years of security intelligence, so organizations can adopt AI at full speed and stay accountable for what they ship.

We are grateful to our customers, partners, and the developer community, whose feedback shapes the platform every day. Our mission remains the same: unleash AI innovators, securely.

Curious how Snyk secures the software and AI systems that developer teams build, from code to production? Talk to an expert to see the platform in action.

About Gartner and the Magic Quadrant

Gartner delivers actionable, objective insight to executives and their teams. Its expert guidance and tools enable faster, smarter decisions and stronger performance on an organization’s mission-critical priorities. The Gartner Magic Quadrant evaluates vendors based on their Ability to Execute and Completeness of Vision. We are honored to be included among the recognized vendors in this report. Learn more about the Magic Quadrant.

Gartner, Magic Quadrant for Application Security Testing, Jason Gross, Jeff Arias, Aaron Lord, et al., 30 November 2026

Gartner and Magic Quadrant are trademarks of Gartner, Inc. and/or its affiliates.

Gartner does not endorse any company, vendor, product or service depicted in its publications, and does not advise technology users to select only those vendors with the highest ratings or other designation. Gartner publications consist of the opinions of Gartner’s business and technology insights organization and should not be construed as statements of fact. Gartner disclaims all warranties, expressed or implied, with respect to this publication, including any warranties of merchantability or fitness for a particular purpose.

This graphic was published by Gartner, Inc. as part of a larger research document and should be evaluated in the context of the entire document. The Gartner document is available upon request from Synk.

SEE EVO IN ACTION

Secure AI adoption at scale with Evo

Get a suite of agent-native security solutions that secure, protect, and govern AI-driven development across three loops: the code artifact, the AI workforce, and the AI applications teams build.

### [Fortinet Advances AI and Cloud Security at AWS re:Invent 2026](https://investor.fortinet.com/news-releases/news-release-details/fortinet-advances-ai-and-cloud-security-aws-reinvent-2026)
2026-11-30 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> New cloud-delivered AI security, application threat detection, and native AWS connectivity protect AI adoption and simplify secure access SUNNYVALE, Calif

New cloud-delivered AI security, application threat detection, and native AWS connectivity protect AI adoption and simplify secure access SUNNYVALE, Calif., Nov. 30, 2026 (GLOBE NEWSWIRE) -- Fortinet ® (NASDAQ: FTNT), the global cybersecurity leader driving the convergence of IT and OT networking

### [Trellix Deepens Cyber Intelligence Partnership with Europol's European Cybercrime Centre](https://news.google.com/rss/articles/CBMizAFBVV95cUxPLWxibHFnamxtNDk2RndDVHBxNmpZQ0tMWjg0OVdEWWZRRzBsLVg1NzJzTll5M2tPMTlJS1VqdGRCMDNiU1JYdlNDMmxoMTdoX3VYQzBQR2Vqdjd6T0pvRmRneXAtc1RSdFpabktMNzdPanFJeWpmTDQ5c210MTNrelZFbEdCbEpPT09TalFrNENmRFE3LUlxSjYyd1ZneWJTbHBxbHJLUEhqekpvVWhFLUx2aGRKRGFfOXpCU25hWlRwbzhYZk5GMXVsN1k?oc=5)
2026-11-30 · Google News: Trellix · Trellix
Evidence: aggregator · aggregator only · no text

### [World Wide Technology expands Mizzou partnership](https://news.google.com/rss/articles/CBMijwFBVV95cUxPRHZRWmUzUjJvTm1xZktZRmpwN3IwSUU4d2ZISWQ2TWxEMnJXZVByVzFVMnRQLWk0QzNCSm50elJScE5UTGY2RFZSeTZ1d3RYdFQ3ek8yQ2JRRzN3M2VDbkxEak42RGZuTjZVeXAwMnNER1NNRklnM20wdTRhekZBSjhQem55ZlMwTzRHc001cw?oc=5)
2026-11-28 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [Google Cloud Requires AI Agents to Access Workspace Through Approved Methods](https://www.infosecurity-magazine.com/news/google-cloud-ai-agents-workspace/)
2026-11-26 · Infosecurity Magazine
Evidence: press · single source · full text

> First, the tech giant has unveiled its own Workspace model context protocol (MCP) servers, which are dedicated remote servers for Gmail, Google Drive, Docs, Sheets, Slides,...

Google has introduced new purpose-built interfaces to better secure the use of AI agents across its Workspace environments, which will soon become the required way for AI agent to connect to Google Cloud and Workspace tools.

First, the tech giant has unveiled its own Workspace model context protocol (MCP) servers, which are dedicated remote servers for Gmail, Google Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks.

This new standard comes with built-in permission, data loss prevention (DLP) checks and native human-in-the-loop (HITL) confirmations for sensitive actions. They also reject non-agent OAuth clients and work with Model Armor, Google Cloud’s prompt-injection screening service.

Meanwhile, Google has introduced the Workspace command-line interface (CLI), which allows AI agents to interact with Workspace services using commands, with structured JSON outputs and controlled OAuth sign-in.

From February 2027, all Google Workspace users will be required to connect AI agents through Workspace MCP servers or the Workspace CLI.

These new vetted methods will replace the traditional way to connect agents using Representational State Transfer application programmable interfaces (REST APIs).

In its announcement on November 25, Google said REST APIs were built “for human-paced apps where a valid OAuth token implied user intent.”

The tech giant argued this approach is no longer sufficient as AI agents increasingly act autonomously and at machine speed across emails, documents, datasets and cloud infrastructure. As a result, simply having a valid access token is no longer enough. Security checks, data access restrictions and human approval for sensitive actions must now be built into the process.

Besides these two new mandated entry points for AI agents, Google Cloud has also launched a protocol-native gateway for LLM, MCP, and Agent2Agent (A2A) traffic on Google Cloud, called Google Cloud Agent Gateway.

This extra layer of protection verifies agent identities against Google’s Agent Registry, enforces identity and access management (IAM) policies and default-deny outbound rules and screens requests with Model Armor, Google Cloud’s own guardrail layer against adversarial attacks, including prompt injection, sensitive data leaks and harmful content.

Image credits: Julia Perova / Vladimka production / Shutterstock.com

### [From vision to reality: agentic AI at Cisco Live Melbourne](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2026/m11/from-vision-to-reality-agentic-ai-at-cisco-live-melbourne.html?source=rss)
2026-11-25 · Cisco Newsroom · Cisco Security
Evidence: first-party · single source · full text

> Attendees saw real-time threat detection and autonomous response operating across the Cisco Live network

To learn more about the event, its interactive experiences, and what’s coming next in the fast-changing technology space, we spoke with Nairi Adamian, Cisco’s director of solutions engineering for APJC. Drawing on her 25 years of engineering and leadership experience at Cisco, she also shared her perspective on network transformation and empowering engineers in the agentic AI era.

Thank you, Nairi, and congratulations on a successful Cisco Live Melbourne. What stood out as a key highlight this year?

Thank you, Kevin! Last year, on the same stage, we talked about our vision around platform convergence and unifying network operations. This year, we brought that vision completely to life. In the World of Solutions, customers didn’t just look at slides — they had real, conversational interactions with autonomous AI agents managing the Cisco Live network. Customers could actually have a conversation with the NOC AI agent. They could ask it just about any question about how the Cisco Live network was running in that moment. Experiencing that level of interactive autonomy firsthand generated tremendous excitement.

Those customers, or potential customers, got a deep look into the Network Operations Center (NOC).

The NOC is truly the heartbeat of Cisco Live, and hosting it right inside the Cisco Stand was a major focal point. Attendees got to see live network dashboards powered by Splunk and talk directly with our engineering experts about what it takes to deploy, manage, and secure a network. New this year, visitors could engage directly with our NOC AI Agent to query real-time performance stats and explore the exact equipment powering their event experience. Furthermore, on our daily behind-the-scenes tours in collaboration with Endace, customers experienced a live Agentic SOC powered by Splunk Enterprise Security and Cisco Cloud Control — watching us detect, correlate, and autonomously respond to active threats across live conference traffic in real time. It was a powerful, real-world demonstration of AgenticOps in action.

Sounds like all that resonated with the customers.

Yes, while Cisco Cloud Control is currently available in the U.S., it’s coming to APJC in 2027. So, the APJC customers are looking forward to having it here—and they were especially excited to see it in action.

What are some advantages customers say they are looking forward to from Cloud Control?

In talking with customers, a number of key advantages from Cloud Control came up. The first is around operational simplicity. Our customers want to move beyond science-project AI experimentation to trusted, policy-governed outcomes that eliminate operational silos. With Cisco Cloud Control, customers gain a unified platform powering AgenticOps. That enables intelligent automation and simplified network operations across their entire infrastructure.

Security and resilience are major concerns for them.

Yes, teams today are managing highly complex, multi-vendor hybrid and IT/OT environments. In fact, a recent Cisco study revealed that while 83% of organizations plan to deploy AI agents within the next 12 months, only 13% consider their infrastructure truly AI-ready. That readiness gap is where our engineers focus. We help customers architect, identify, and secure autonomous agents within their environments.

Splunk Enterprise Security was well represented in the World of Solutions.

Yes, that was showcased inside our agentic Security Operations Center (SOC). Attendees saw real-time threat detection and autonomous response operating across the Cisco Live network. Through Splunk’s industry-leading telemetry, security teams could watch malicious traffic get identified, isolated, and neutralized as it happened.

At Cisco Live Melbourne, APJC customers saw just how comprehensive Cisco solutions are.

Our customers are looking for a trusted partner who can deliver networks that are both AI-ready and inherently cyber-resilient. Our approach comes down to three core commitments:

First, operational simplicity. With Cisco Cloud Control and AgenticOps, we eliminate operational silos so teams can move from AI experimentation to trusted, closed-loop outcomes.

Second, security fused into the network. Security can’t be an afterthought; it’s built directly into the fabric with Cisco Live Protect and quantum-safe encryption.

And third, AI-ready infrastructure, built on Cisco Silicon One and next-gen Catalyst hardware to handle massive AI data concurrency. Layer Splunk across that entire footprint, and customers get end-to-end visibility they simply can’t get anywhere else. That is why Cisco stands alone in this transformation."

You’ve been an engineer with Cisco for more than 25 years. You’ve seen a lot of change in that time. What else excites you about the future?

What excites me most over the next 12 months is that engineers are going to have an unprecedented level of technical capability, right at their fingertips — and what they will be able to deliver, at a speed that is simply unimaginable today, is going to redefine our entire industry.

Think about the traditional engineering lifecycle. I started my career as a TAC engineer, so I know this firsthand. We spent hours manually configuring equipment, troubleshooting issues, and working through complex problems. Sometimes we'd make a configuration mistake, and when a customer's network was down, we'd be waiting hours for them to email us the logs so we could even start troubleshooting. Researching complex interoperability across multi-vendor environments, digging through thousands of log lines, and validating compliance architectures could take days or even weeks of manual effort. I've lived that reality, and that's what makes the change we're seeing today so significant.

Over the next 12 months, as Agentic Operations move from sandbox pilots into live production, engineers will spend far less time on that manual effort. Autonomous agents will handle telemetry aggregation, diagnostics, and baseline verification in seconds, freeing engineers to focus on what really matters: solving complex problems, applying engineering judgment and delivering better outcomes for customers.

### [Global Private Equity Operating Partner and Value Creation Study](https://news.google.com/rss/articles/CBMiVkFVX3lxTE9nc3JjY3g2MUhLaGRURXhJUktCcTQ1MHh4amhheFgzMmxzNHBXSE81UllZSUc3WGxQYTF5WkJwWl9CX3ZuOWxZdFBHY1U2aFpqVzkybW9B?oc=5)
2026-11-25 · Google News: EY · Microsoft Security
Evidence: aggregator · aggregator only · no text

### [SFCTECH: Revenue and profit increased year over year as WWT led segment results and the IPO closed](https://news.google.com/rss/articles/CBMijAJBVV95cUxPazhKejJBMXdEbTNXSGx6V1pmR2Z2eThmQnBNLXlMcWpyR3ZPMjl2c2tSOV9xOHIxY2xQbzFGUnJjTHBmUzh2c2hRS0tzTG1BWmxFZWc5ak9QOTR2WXYxWTVKd0RPTTdwa3ZSRFBvT0oyMkkzNXFXa2lJMWFobTVnMF9Ga2lMbl91QzV3RFhQQVMxWDZpRGtXMWVEd2dST1daTXotcGRXeVI3dC1BenlCUWFGd3F4Y1hLWXdwNko3RjUyN1pQemxiUHN4Zld5MlBPYURWT1JKSnBlNVVIWE9SUjFnQXZ0Vlp3a2VqdFV1YWpmYmxOdXdOQkotYUxqNTBMZDFPRFduc18xLXU4?oc=5)
2026-11-23 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [VirtualBox Process Hardening on Windows 2026 Edition: What’s a Single Bit Between Friends?](https://projectzero.google/2026/11/virtualbox-process-hardening.html)
2026-11-23 · Google Project Zero · Bitdefender
Evidence: first-party · single source · full text

> NET first, before moving on to exploitation in VirtualBox

Back in 2017 I did some research into Oracle VirtualBox on Windows. Specifically I focussed on their mechanism to protect their VM processes from the user on the host. The protection was to gate who could open the kernel driver, which might allow for privilege escalation due to the way it was designed. At the time I found 3 ways of bypassing the protection, with an additional issue in COM’s runtime I reported in 2020. These issues were all written up in this post.

Fast forward to 2026 and I decided to look at VirtualBox again to see if much had changed. This time I found 3 new bypasses for protected processes, with an additional bug which was a broken fix for the 2020 bypass breaking due to changes in Windows. In this blog post I want to focus on one specific issue CVE-2026-87268 which abused a feature of the .NET Framework which, when combined with the implementation of the DLL loader hooks implemented by VirtualBox, permitted a bypass of the checks and allowed me to load arbitrary code into the protected process. Let’s dig into the root cause of the issue in .NET first, before moving on to exploitation in VirtualBox.

.NET Assembly Loading

The .NET Framework is interesting when it comes to bypassing process hardening as it supports loading assemblies from a memory buffer as long as you stick to only using managed code. This is obviously useful if the hardened process is maintained through verifying what DLLs can or cannot be loaded as it bypasses the traditional image mapping process. As the .NET runtime implementation is Microsoft signed, it’s usually permitted to load by any such checks.

The canonical way to load from a memory buffer is to use the Assembly::Load static method which accepts a byte array. This does require you to run some .NET code first, or find a confused deputy to do the work for you. I used this API method to bypass VirtualBox process hardening back in 2017, I was able to get to the API through the JScript script engine, culminating in me releasing the generic DotNetToJScript tool.

I’d always assumed this was the limit of bootstrapping arbitrary .NET from a memory buffer. If you tried to load a .NET assembly from a file it’d map it as an image section which would hit any DLL hardening checks and block an unsigned and untrusted binary from loading. However, in a “Doh” moment I realized I’d never verified this behavior to be true, thus I decided to take a look.

The most important function to mapping a .NET assembly into memory seems to be PEImageLayout::Map, which is roughly the following in the version 4 of CLR.DLL which implements the runtime:

PEImageLayout *PEImageLayout::Map(HANDLE file) { PEImageLayout* image = new MappedImageLayout(file); if (!image->Image) { image = new FlatImageLayout(file); } if (image->Image) { if (!PEDecoder::CheckFormat(image->Image)) ThrowWin32(ERROR_BAD_EXE_FORMAT); } return image; }

What is interesting is this code creates a MappedImageLayout object based on the file. If that fails it’ll fall back to using a different object, FlatImageLayout. The names kind of give away what they’re doing, but just to be sure let’s look at the implementations of the constructors:

void MappedImageLayout::MappedImageLayout(HANDLE file) { HANDLE mapping = CreateFileMapping(file, nullptr, SEC_IMAGE | PAGE_READONLY); if (mapping) { this->Image = CLRMapViewOfFileEx(mapping); } else { if (GetLastError() != ERROR_BAD_EXE_FORMAT) ThrowLastError(); } DWORD policy = 0; if (EEConfig::EnforceCodeIntegrity() || (SUCCEEDED(WldpGetLockdownPolicy(nullptr, &policy, nullptr)) && !WLDP_LOCKDOWN_IS_OFF(policy) && !WLDP_LOCKDOWN_IS_CONFIG_CI(policy)) ) { ThrowWin32(ERROR_BAD_EXE_FORMAT); } // ... }

The constructor for MappedImageLayout uses the CreateFileMapping API to convert the file handle into a section object. The code passes the SEC_IMAGE flag which instructs the kernel to assume the file is a PE executable and build an image section object including mapping in executable memory pages. Any protections which rely on verifying an image’s signature or location can be notified and take appropriate action. However if the CreateFileMapping call fails the code checks if the last error was not ERROR_BAD_EXE_FORMAT and throws ending the load entirely.

An additional check is made here to check if “Code Integrity” is enforced through the Windows Lockdown Policy (WLDP) APIs. This checks for the “Dynamic Code Security” code integrity policy being enabled or if a User Mode Code Integrity (UMCI) policy is enforced. If it is then an error is thrown ending the loading process. We’ll come back to this check when it becomes relevant.

Assuming the mapping fails with the ERROR_BAD_EXE_FORMAT error, then the loading process continues, creating a FlatImageLayout object instead:

void FlatImageLayout::FlatImageLayout(HANDLE file) { HANDLE mapping = CreateFileMapping(file, nullptr, PAGE_READONLY); if (mapping) { this->Image = CLRMapViewOfFileEx(mapping); } else { ThrowLastError(); } // ... }

This constructor is simpler, it just calls CreateFileMapping without the SEC_IMAGE flag. Therefore the file is mapped into memory as a data only section. There’s no executable pages, but that doesn’t matter for .NET. The final check, back in the first code snippet verifies that the PE file is valid with a call to PEDecoder::CheckFormat, throwing if it’s not valid.

The take away from this is if we can get .NET to load a valid assembly file, but cause the first call to CreateFileMapping to fail with the ERROR_BAD_EXE_FORMAT error we can get it to execute the file from memory. Any protection code which is expecting to check the loaded image section will not see the load and untrusted arbitrary code would be executed.

Note this behavior only seems to work on .NET Framework v4, not the older .NET Framework such as v3.5 and v2. From what I can tell in the earlier frameworks, while this check can be bypassed in the same way and the FlatImageLayout object created, the runtime passes the assembly to the LoadLibrary API later in the loading process where it will fail to load. I didn’t spend much time checking if this was bypassable, as the older .NET Frameworks are no longer installed by default and aren’t even included as optional components in the latest versions of Windows 11. I also didn’t investigate the modern .NET runtimes, v5 and above for similar reasons.

VirtualBox DLL Loading Hooks

Now that we have a potential route to bypassing a process hardening image checker using .NET let’s dig into how it was exploitable in VirtualBox. The previous blog post described how VirtualBox on Windows adds hooks to the DLL loader in order to prevent untrusted images from loading into the process. The important hook for our purposes is the one attached to the NtCreateSection system call which is called under the hood by CreateFileMapping to create the image section object. The following is the start of the hook function:

NTSTATUS supR3HardenedMonitor_NtCreateSection(PHANDLE phSection, ACCESS_MASK fAccess, POBJECT_ATTRIBUTES pObjAttribs, PLARGE_INTEGER pcbSection, ULONG fProtect, ULONG fAttribs, HANDLE hFile) { bool const fExecProt = (fProtect & (PAGE_EXECUTE | PAGE_EXECUTE_READ | PAGE_EXECUTE_WRITECOPY | PAGE_EXECUTE_READWRITE)) != 0; if (hFile != NULL && hFile != INVALID_HANDLE_VALUE) { bool const fImage = RT_BOOL(fAttribs & (SEC_IMAGE | SEC_PROTECTED_IMAGE)); bool const fExecMap = RT_BOOL(fAccess & SECTION_MAP_EXECUTE); if (fImage || fExecMap || fExecProt) { bool fCallRealApi; NTSTATUS rcNt = supR3HardenedScreenImage(hFile, fImage, true /*fIgnoreArch*/, &fAccess, &fProtect, &fCallRealApi, "NtCreateSection", true /*fAvoidWinVerifyTrust*/, NULL /*pfQuiet*/); if (!NT_SUCCESS(rcNt)) return rcNt; if (!fCallRealApi) return STATUS_TRUST_FAILURE; } } NTSTATUS rcNtReal = g_pfnNtCreateSectionReal(phSection, fAccess, pObjAttribs, pcbSection, fProtect, fAttribs, hFile); // ...

If the NtCreateSection call requests an executable section, such as via the SEC_IMAGE flag, then the file is passed to the supR3HardenedScreenImage support API which will check if the PE file matches VirtualBox’s loading criteria, only calling the original NtCreateSection system call if that succeeds or the file is not being mapped as executable. Importantly the CreateFileMapping call in FlatImageLayout would not hit the checks as it doesn’t request an image or executable mapping.

In order for CreateFileMapping to set the ERROR_BAD_EXE_FORMAT last error, NtCreateSection needs to return STATUS_INVALID_IMAGE_FORMAT. We have two options for returning this status code, via the return code of supR3HardenedScreenImage or via the call to the original system call. Let’s see if the hardening code can even return this status code?

static NTSTATUS supR3HardenedScreenImageCalcStatus(int rc) { if (rc == VERR_LDR_ARCH_MISMATCH) return STATUS_INVALID_IMAGE_FORMAT; return STATUS_TRUST_FAILURE; }

It turns out that yes, the supR3HardenedScreenImage function can return this error code when mapping an internal error code to the status. Specifically if the error code is VERR_LDR_ARCH_MISMATCH then supR3HardenedScreenImage would return STATUS_INVALID_IMAGE_FORMAT. Therefore, what sets VERR_LDR_ARCH_MISMATCH?

This error is set in the PE parser implementation in VirtualBox, specifically in the rtldrPEOpen API. This is reachable via RTLdrOpenWithReader which is called by the supHardenedWinVerifyImageByHandle function which itself is called by supR3HardenedScreenImage.

To cut a long story short, due to the way the parser is called the VERR_LDR_ARCH_MISMATCH error is returned if the architecture of the PE file doesn’t match the host architecture and yet the PE file contains executable sections. This turns out to be perfect, when you compile a managed code only .NET assembly as AnyCPU, it generates a 32-bit x86 PE file so that it can be run on any system. This is for compatibility, a 64-bit (or ARM64) Windows system can map 32-bit PE files as images, but vice versa is not guaranteed. However, as shown below in the output from the dumpbin utility there’s executable code in the file as indicated by the size of code field in the optional header.

C:\>dumpbin /headers DotNetAssembly.dll Microsoft (R) COFF/PE Dumper Version 14.44.35228.0 Copyright (C) Microsoft Corporation. All rights reserved. Dump of file DotNetAssembly.dll PE signature found File Type: DLL FILE HEADER VALUES 14C machine (x86) 3 number of sections D62E716A time date stamp 0 file pointer to symbol table 0 number of symbols E0 size of optional header 2022 characteristics Executable Application can handle large (>2GB) addresses DLL OPTIONAL HEADER VALUES 10B magic # (PE32) 48.00 linker version 35CC00 size of code 600 size of initialized data 0 size of uninitialized data

Therefore to force the image hardening checks to return STATUS_INVALID_IMAGE_FORMAT all we need to do is compile any .NET assembly as AnyCPU and it’ll bypass VirtualBox’s image checks without messing with the file format. Crucially, because the .NET assembly DLL has not been modified, it remains a valid assembly which can be loaded by the FlatImageLayout class and thus get code execution.

The final piece of the puzzle is how to get the assembly DLL loaded into VirtualBox? It’s not sufficient to just cause the DLL to be loaded via LoadLibrary, we need .NET to load the file as an assembly file. This is pretty easy to achieve via COM hijacking. We can write a .NET COM registration to the current user’s hive for a class we know a hardened VirtualBox process will load. Then start a VM, that will load the COM object, which loads the .NET runtime which finally loads our untrusted assembly. You can find a full PoC in the issue tracker.

There is a small caveat, I haven’t mentioned the WLDP check yet. For VirtualBox this check is unlikely to matter, it will only apply if Windows has a configured code integrity policy which enables the Dynamic Code Security or the UMCI options. It’s possible a system could have such a policy which also grants VirtualBox’s own binaries to run but it seems unlikely.

VirtualBox fixed the issue by never returning STATUS_INVALID_IMAGE_FORMAT from the supR3HardenedScreenImageCalcStatus method. They also introduced some new code to make it more difficult to hijack COM objects by using an undocumented global option in COM to disable current user hive lookups.

Attacking WDAC and Protected Processes

If you’ve read this far you might be wondering if the .NET behavior applies to Windows Code Integrity enforcement in general. For example, both Windows Defender Application Control (WDAC) and protected processes rely on the in-built code integrity mechanism to block untrusted DLLs from loading, are they vulnerable?

Well yes, assuming you can find a way of forcing .NET to use the FlatImageLayout option by getting NtCreateSection to return STATUS_INVALID_IMAGE_FORMAT. In VirtualBox this condition could be induced due to the behavior of the NtCreateSection hook on an unmodified .NET assembly file.

For the built-in code integrity case there’s no user-mode hook to abuse, you only have the call to NtCreateSection. We need to be able to induce the STATUS_INVALID_IMAGE_FORMAT status code from the system call without a) hitting the code integrity check first and b) the resulting image being invalid for .NET to load. The latter issue seemed to be most problematic, it’s likely that the signature validation would only run once the file was verified to be a valid PE image, but if we modify the file too much then .NET would refuse to load it.

We can write a simple test harness to call NtCreateSection first with the file, then if that fails with STATUS_INVALID_IMAGE_FORMAT call Assembly::Load passing the file path to load and see if that succeeds. From that you could write a fuzzer looking for a suitable modification, or just play with the file format manually.

I found that it was almost trivial to create the right conditions. If you clear the IMAGE_FILE_EXECUTABLE_IMAGE flag in the COFF File Header’s Characteristics flag field then NtCreateSection will fail to load the file as an image section, but it is ignored by .NET when loading the PE file. This single bit change is all you need to load an untrusted .NET assembly.

This is when the WLDP check becomes important. If an enterprise is deploying a WDAC code integrity policy they have probably enabled UMCI or the Dynamic Code Security option which blocks this attack. The Dynamic Code Security option isn’t enabled by default, and as it disables all dynamic code loading in .NET including the byte array version of Assembly::Load it might result in breaking important applications.

However, UMCI is one of the main reasons to deploy a WDAC policy as that restricts what user mode code is allowed to run. Still, I decided to try the attack against an installation of Windows 11 S Mode which does enable UMCI but doesn’t enable Dynamic Code Security.

To test it out I needed force .NET to load the assembly file. For Windows 11 S Mode you can run many of the built-in .NET utilities which take assemblies on the command line. For example, the Assembly Registration Tool can be used to load a .NET assembly and call any register and unregister functions defined by the developer. For example, compile the following code as a .NET assembly adding your own code to UnregisterFunction:

using System; using System.Runtime.InteropServices; public class ComClass { [ComUnregisterFunction] public static void UnregisterFunction(Type t) { //Insert code here. } }

Modify the resulting assembly to remove the IMAGE_FILE_EXECUTABLE_IMAGE flag. You don’t need to fix up anything else like the image checksum, a hex editor is all you need to change a single bit. Then you can pass the path to the modified assembly DLL to the RegAsm executable from the .NET runtime directory. Note, you should pass the /unregister option to run the UnregisterFunction, as unregistering doesn’t require administrator privileges.

C:\Windows\Microsoft.NET\Framework64\v4.0.30319\regasm.exe c:\path\to\assembly.dll /unregister

In theory this should have failed, but it didn’t. The modified assembly was loaded into memory and executed arbitrary code even with UMCI enabled. It turns out that the WLDP check is wrong, at least if only UMCI is enabled. It’s checking that the policy flags are not equal to the WLDP_LOCKDOWN_CONFIG_CI flag set, which represents:

WLDP_LOCKDOWN_DEFINED_FLAG | WLDP_LOCKDOWN_CONFIG_CI_FLAG | WLDP_LOCKDOWN_UMCIENFORCE_FLAG

Unfortunately this is exactly the flag setting returned by WldpGetLockdownPolicy on Windows 11 S Mode. Therefore the check passes and loading continues which then bypasses UMCI enforcement.

For protected processes on a default installation of Windows the WLDP check doesn’t even come into play. Realistically, .NET should also check for protected status but it doesn’t. It should also be pointed out that you can only exploit Protected Process Light (PPL) processes. The original Protected Process (PP) requires DLLs to have page hashes in their authenticode signature, which the .NET runtime DLLs lack. Thus .NET fails to load, and we can’t reach the vulnerable code.

For protected processes you can again abuse COM hijacking again. I found that WerSecureFault.exe loads a COM object during runtime, so by hijacking that registration and using the modified .NET DLL I could get arbitrary code as PPL at the TCB level without needing administrator privileges.

Reporting to Microsoft

Once I’d worked out how to abuse this behavior I wondered if it needs to be submitted to Microsoft for fixing. According to the MSRC Security Servicing Criteria any PPL bypass is not in scope. WDAC is a supported security boundary, however to quote the security goal, “Only executable code, including scripts run by enlightened Windows script hosts, that conforms to the device’s policy can run…” This could be interpreted as, if there is a policy that can be enabled to prevent the code from running, then it’s not eligible for fixing.

I had assumed that the WLDP check was as designed and it was really the Dynamic Code Policy that was disabling this behavior. Therefore I decided not to report it, presenting it at the 2026 44Con conference instead.

However, after discussing the issue with some .NET developers they were clear that although enabling Dynamic Code Policy blocked the bypass that was by accident and not the intended purpose of the policy. They asked me to submit it to MSRC. Unfortunately by this point, late September 2026, I’d already publicly disclosed therefore it was treated as a zero day, CVE-2026-108398, and was fixed in October 2026, less than a month after reporting.

The fix was to correct the WLDP check to the following:

DWORD policy = 0; if (EEConfig::EnforceCodeIntegrity() || (SUCCEEDED(WldpGetLockdownPolicy(nullptr, &policy, nullptr)) && !WLDP_LOCKDOWN_IS_OFF(policy) && WLDP_LOCKDOWN_IS_ENFORCE(policy)) ) { ThrowWin32(ERROR_BAD_EXE_FORMAT); }

The use of WLDP_LOCKDOWN_IS_ENFORCE specifically checks for UMCI being enabled and disabling loading from memory. However this wouldn’t change the behavior in PPL therefore that should still be bypassable.

Conclusions

As with my previous research into VirtualBox’s process hardening on Windows I was able to reuse the bypass to exploit the built in code integrity features of Windows. In this case the .NET code tried to adhere to policy but the developers just made a mistake.

Unfortunately the behavior made me assume that it wouldn’t meet MSRC’s security servicing criteria and so the vulnerability wasn’t initially reported. While the criteria are useful, in cases like this where the expected behavior is unclear it can mean a real issue might not get reported. I’d like to thank the .NET team for getting a fix out so quickly.

### [Palo Alto Networks to Present at Upcoming Investor Event](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-present-upcoming-investor-event-14)
2026-11-20 · Palo Alto IR News · Palo Alto Networks
Evidence: first-party · 2 sources · excerpt only

> 20, 2026 /PRNewswire/ -- Palo Alto Networks (NASDAQ: PANW), the global AI cybersecurity leader, announced today that members of its management team will be presenting at the...

SANTA CLARA, Calif., Nov. 20, 2026 /PRNewswire/ -- Palo Alto Networks (NASDAQ: PANW), the global AI cybersecurity leader, announced today that members of its management team will be presenting at the following financial community event: Barclays 2026 Global Technology Conference Thursday, December

### [Anthropic announces closing of initial public offering, including full exercise of underwriters’ option to purchase additional shares, and closing of concurrent private placement](https://www.anthropic.com/news/ipo-close)
2026-11-20 · Anthropic News · Microsoft Security
Evidence: first-party · single source · full text

> Today Anthropic, PBC announced the closing of its initial public offering of an aggregate of 1,127,000,000 shares of its Class A common stock at a public offering price of $83

Today Anthropic, PBC announced the closing of its initial public offering of an aggregate of 1,127,000,000 shares of its Class A common stock at a public offering price of $83.00 per share, including the full exercise by the underwriters of their option to purchase an additional 147,000,000 shares of Class A common stock from Anthropic at the initial public offering price. The offering consisted of 1,103,351,354 shares sold by Anthropic and 23,648,646 shares sold by certain selling stockholders. The aggregate gross proceeds from the offering, before deducting underwriting discounts and commissions and other offering expenses, were approximately $93.5 billion, of which approximately $91.6 billion was received by Anthropic. Anthropic did not receive any proceeds from the sale of shares by the selling stockholders.

Anthropic’s Class A common stock began trading on the Nasdaq Global Select Market on November 19, 2026 under the symbol “ANT.”

In addition to the shares of Class A common stock sold in the initial public offering, Anthropic closed the concurrent sale of an aggregate of 313,253,007 shares of Class N common stock to Advanced Micro Devices, Inc., Broadcom Inc., Google LLC, Micron Technology, Inc., Microsoft Corporation, NVIDIA Corporation, and TSMC Partners, Ltd. at the public offering price of $83.00 per share, in a private placement for an aggregate purchase price of approximately $26.0 billion. The sale of these shares of Class N common stock was not registered under the Securities Act of 1933, as amended (the “Securities Act”). Aggregate gross proceeds from the initial public offering, including the shares sold by the selling stockholders, and the concurrent private placement were approximately $119.5 billion, before deducting underwriting discounts and commissions and other offering expenses.

Goldman Sachs & Co. LLC and Morgan Stanley acted as lead book-running managers for the offering. J.P. Morgan, Citigroup, Barclays, Wells Fargo Securities, BofA Securities, Deutsche Bank Securities, RBC Capital Markets, and UBS Investment Bank acted as book-running managers for the offering. BMO Capital Markets, BNP Paribas, Credit Agricole CIB, Jefferies, Mizuho, MUFG, and TD Securities acted as additional book-running managers for the offering. BTIG, Cantor, Capital One Securities, Macquarie Capital, and Societe Generale acted as co-managers for the offering.

A registration statement relating to these securities was declared effective by the Securities and Exchange Commission on November 18, 2026, and a related registration statement filed pursuant to Rule 462(b) under the Securities Act became effective upon filing on November 18, 2026. The offering was made only by means of a prospectus. Copies of the final prospectus may be obtained from: Goldman Sachs & Co. LLC, Attention: Prospectus Department, 200 West Street, New York, NY 10282, by telephone at (866) 471-2526, or by email at prospectus-ny@ny.email.gs.com; or Morgan Stanley & Co. LLC, Attention: Prospectus Department, 180 Varick Street, 2nd Floor, New York, NY 10014, or by email at prospectus@morganstanley.com.

Today’s announcement does not constitute an offer to sell or the solicitation of an offer to buy these securities, nor shall there be any sale of these securities in any state or jurisdiction in which such offer, solicitation, or sale would be unlawful prior to registration or qualification under the securities laws of any such state or jurisdiction.

### [Westlands Advisory Names Fortinet a Leader in OT Cybersecurity Platforms](https://investor.fortinet.com/news-releases/news-release-details/westlands-advisory-names-fortinet-leader-ot-cybersecurity)
2026-11-19 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> Fortinet’s fourth straight leader recognition highlights its work to strengthen industrial resilience, simplify IT/OT security, and support secure AI adoption SUNNYVALE, Calif

Fortinet’s fourth straight leader recognition highlights its work to strengthen industrial resilience, simplify IT/OT security, and support secure AI adoption SUNNYVALE, Calif., Nov. 19, 2026 (GLOBE NEWSWIRE) -- Fortinet® (NASDAQ: FTNT), the global cybersecurity leader driving the convergence of IT

### [Palo Alto Networks to Acquire Applied Compute, Bringing Secure Open-Weight AI to the Enterprise](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-acquire-applied-compute-bringing-secure-open)
2026-11-18 · Palo Alto IR News · Palo Alto Networks
Evidence: first-party · 4 sources · excerpt only

> 18, 2026 /PRNewswire/ -- Palo Alto Networks (NASDAQ: PANW), the global AI cybersecurity leader, today announced that it has entered into a

Combination will help enterprises train, adapt, and deploy open-source and open-weight AI securely, across public and sovereign clouds SANTA CLARA, Calif., Nov. 18, 2026 /PRNewswire/ -- Palo Alto Networks (NASDAQ: PANW), the global AI cybersecurity leader, today announced that it has entered into a

### [Palo Alto Networks Reports Fiscal First Quarter 2027 Financial Results](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-reports-fiscal-first-quarter-2027-financial)
2026-11-18 · Palo Alto IR News · Palo Alto Networks
Evidence: first-party · 2 sources · excerpt only

> 18, 2026 /PRNewswire/ -- Palo Alto Networks ® (NASDAQ: PANW), the global AI cybersecurity leader, announced today financial results for its fiscal first quarter ended October...

SANTA CLARA, Calif., Nov. 18, 2026 /PRNewswire/ -- Palo Alto Networks ® (NASDAQ: PANW), the global AI cybersecurity leader, announced today financial results for its fiscal first quarter ended October 31, 2026. "We had a strong start to the year with a record Q1 and delivered one of our highest

### [Cognizant Joins Qualys Global mROC Alliance to Deliver Managed Risk Operations for the Frontier AI Era](https://investor.qualys.com/news-releases/news-release-details/cognizant-joins-qualys-global-mroc-alliance-deliver-managed-risk)
2026-11-18 · Qualys IR News · Qualys
Evidence: first-party · single source · excerpt only

> (NASDAQ: QLYS), a leading cloud-native cyber risk management company, today announced an

Cognizant brings managed services to Qualys ETM and TruRisk Eliminate, helping enterprises detect, prioritize and remediate cyber risk at AI speed FOSTER CITY, Calif., Nov. 18, 2026 /PRNewswire/ -- Qualys, Inc. (NASDAQ: QLYS), a leading cloud-native cyber risk management company, today announced an

### [Corma has raised $125 million in Series A funding.](https://news.google.com/rss/articles/CBMijgFBVV95cUxNQmZodlEzR1IwVWx5V1k1ajBNdUNhVk9BUklGQWNseHQzRUJBdjd4Qm00cS1YR1BQaGdHQU1RbVBPbW1iYWpyeDI1WXp1dGlKdG9jTUNxSktLTGltb25HajRTSnIwN3hkMXhkcXQ1RnFYU0NSTlNuT0hGaGVZcU9xV1MzX3JiTHltUnc3R05n?oc=5)
2026-11-18 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [Anthropic prices initial public offering](https://www.anthropic.com/news/anthropic-prices-initial-public-offering)
2026-11-18 · Anthropic News · Anthropic
Evidence: first-party · single source · full text

> The offering is being made only by means of a prospectus

Today Anthropic, PBC priced its initial public offering of its Class A common stock at $83.00 per share. The offering consists of 980,000,000 shares of Class A common stock, 956,351,354 of which are being sold by Anthropic and 23,648,646 of which are being sold by certain selling stockholders. Anthropic will not receive any proceeds from the sale of shares by the selling stockholders.

The shares are expected to begin trading on the Nasdaq Global Select Market on November 19, 2026 under the symbol “ANT.” The offering is expected to close on November 20, 2026, subject to the satisfaction of customary closing conditions. In addition, Anthropic has granted the underwriters a 30-day option to purchase up to an additional 147,000,000 shares of its Class A common stock.

A registration statement relating to these securities was declared effective by the Securities and Exchange Commission on November 18, 2026. The offering is being made only by means of a prospectus. Copies of the final prospectus may be obtained, when available, from: Goldman Sachs & Co. LLC, Attention: Prospectus Department, 200 West Street, New York, NY 10282, by telephone at (866) 471-2526, or by email at prospectus-ny@ny.email.gs.com; or Morgan Stanley & Co. LLC, Attention: Prospectus Department, 180 Varick Street, 2nd Floor, New York, NY 10014, or by email at prospectus@morganstanley.com.

Today’s announcement does not constitute an offer to sell or the solicitation of an offer to buy these securities, nor shall there be any sale of these securities in any state or jurisdiction in which such offer, solicitation, or sale would be unlawful prior to registration or qualification under the securities laws of any such state or jurisdiction.

