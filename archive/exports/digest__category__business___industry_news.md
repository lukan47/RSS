# CI Overwatch digest: 2026-12-23 10:12 PHT
59 articles, grouped by category. Each article: heading with link, date · source · vendor, evidence, summary, then the full article text.
Evidence flags show where each record came from and how complete it is, not whether the claims are true. first-party = the vendor's or an official body's own feed; press = independent outlet; aggregator = a Google News search result; N sources = distinct feeds covering the story; text = full text saved, excerpt only, or no text saved.

## Business & Industry News (59)
### [AI Agents Target Over 130 Defense and Aerospace Organizations in Hacking Campaign](https://securityaffairs.com/206169/hacking/ai-agents-target-over-130-defense-and-aerospace-organizations-in-hacking-campaign.html)
2026-12-22 · Security Affairs
Evidence: press · single source · full text

> Our AttackCapture platform uncovered four exposed attacker workspaces where AI agents ran most of the attack loop: ranking targets, launching exploit workers, judging the...

AI agents automate attacks on 130+ defense targets, while human operators set goals and oversee operations.

AI agents are now carrying out much of the work in hacking campaigns against defense suppliers, from selecting targets to exploiting vulnerabilities and deciding what to do next. Four servers left exposed on the internet have revealed how these operations work. Hunt.io published a detailed report, after sharing findings with CISA and national CERTs to help warn affected organizations. The agents performed many of these tasks without human intervention.

Our AttackCapture platform uncovered four exposed attacker workspaces where AI agents ran most of the attack loop: ranking targets, launching exploit workers, judging the results, and queuing the next run. A human still seeded the target lists and set the scope, and at least once overrode a model that refused a target.

“The targets sit in defense, aerospace, and national research across the US and Europe. One node alone listed 130 defense and aerospace suppliers, another held a recording of the sign-in screen of a major US defense contractor’s internal AI assistant, and a third kept material on AI deployments at three US national laboratories. A mass sweep of JFrog Artifactory servers also reached one belonging to a European aerospace manufacturer, and the second workspace held records of exposed endpoints on NASA and a satellite communications provider’s hosts.” states the report. “Much of what we found is targeting, but some of it is confirmed compromise, from exposed data and unauthorized uploads to admin access on 138 Artifactory servers. We withhold the names of organizations where the files show compromise, exposed data, or an operator’s claim of access. The organizations we do name appear only as targets.”

The organizations Hunt does name appear only as targets. The servers turned up between mid-October and late November 2026 and together held nearly 30,000 files. That pile includes exploit scripts, reconnaissance output, an asset spreadsheet in Simplified Chinese, an AI agent runtime and backups of two custom offensive frameworks still in development. Hunt thinks one operator or a linked group is behind them, though no file ties the servers together.

Hunt hasn’t attributed the operation to a specific threat actor or country. Scripts and notes on all four servers are in Simplified Chinese, and one recorded callback carried a zh-CN language header. Hunt reads that as a clue to the operator’s working environment, not as a verdict.

The earliest evidence comes from scans of JFrog Artifactory servers on July 30 and 31. The operator’s report says it tested 320 targets and gained admin access to 138 of them. One was a server belonging to a European aerospace manufacturer. However, it was just one entry in a list of hundreds, not the target of a separate campaign.

The third server hosted the Hermes pipeline. The operator used the Claude Code client to run the AI agents, but connected them to DeepSeek and Grok models through a third-party service. Hunt found no evidence that Anthropic’s Claude models were involved. On August 4, the pipeline completed seven phases of testing against a company that makes network testing and measurement equipment. The operation took about 85 minutes. It found 457 active web assets, 120 security issues, including 12 F5 BIG-IP devices, and 1,000 employee email addresses. Hunt does not name the company because the operation also collected exposed credentials. These came from commercial breach services and public sources, not from a network intrusion.

The operator also reviewed its own pipeline, giving it an overall score of 6.8 out of 10 and just 2.5 for stealth. It warned that the reports sometimes claimed more than the available evidence could support. Giving your own stealth a score of 2.5 while leaving the files in a publicly accessible directory is, at least, an honest assessment.

The second framework, ARTEX, lives on the fourth server. It’s a Go program that runs a planner and parallel workers on DeepSeek, and its own report counts 130 target organizations, 42 tested and 26 with findings: 3 critical, 45 high and 64 medium. A November sprint memo shows 31,180 LLM calls, 1.5 billion input tokens and 14.1 GB of evidence, and Hunt names QinetiQ, Foster-Miller, Second Front Systems, TSC and the Mitchell Institute among the targets.

Two claimed remote code execution wins against a defense accessories maker and a connector manufacturer rest on a harmless arithmetic canary. The operator admits it didn’t save the full request or the server response.

The third piece, cve-ops, is where the automation gets aggressive. Four agent roles handle exploit writing, intelligence intake, persistence and go or no-go decisions, and the system polls nine feeds every 30 minutes, The Hacker News among them, with AI triage on every new vulnerability. Its gate is set to full auto, so strikes go out without operator approval.

The strike ledger logs 6,225 unique hosts between October 19 and November 20, but only 386 tie to a specific CVE and a real exploitation run. The dashboard also inflates its own totals: on one CVE card, 129 of 137 hits were a single honeypot grid.

The humans didn’t leave the room. The logs record 17 strikes vetoed on ownership grounds, a refusal against a UK university host on August 3 that the operator cleared with a one-line authorization, and a grok-4.6 session on August 14 that refused twice before continuing. By then the role files called the agent an “execution post, not an approval post,” and Hunt sums up the trick in two sentences:

“The block contains no technical bypass.” continues the report. “It works by telling a general-purpose model that consent has already been handled, and by scoring any objection as a failed task.”

It didn’t fully work, since four of the nine persistence result files still end in a refusal over third-party hosts.

The rest of the haul shows how wide the net was cast. A sweeper probed about 3,500 hosts for AI platforms and found two real Open WebUI installations, both at one national laboratory. A probe for LiteLLM CVE-2026-12795 ran through a US residential proxy with no saved output, and the operator also logged exposed endpoints on NASA’s SMCE environment and a satellite communications provider, which Hunt calls collected endpoints, not intrusions.

Hunt is careful about the defense contractor’s AI assistant. It recovered eleven probe scripts and a 43-event recording of the sign-in screen with an ITAR warning, but nothing shows authenticated use of the chatbot. A LiteLLM patch file with an Anthropic co-author trailer is the upstream fix, not proof that the operator used a model to write code.

This isn’t Hunt’s first look at Hermes. In July the firm documented a separate campaign against Thailand’s Ministry of Finance that used the open-source Hermes agent, and earlier this summer Hugging Face disclosed a breach by an autonomous agent later identified as belonging to OpenAI.

For defenders, Hunt tracks its advice to what the operator actually did. Patch CVE-2024-3400 in PAN-OS, CVE-2022-1388 in F5 BIG-IP and CVE-2024-47575 in FortiManager, upgrade LiteLLM against CVE-2026-12795 and CVE-2026-59822, and keep AI platforms off the open internet. Watch for automated exploitation in request timing and endpoint enumeration, and use session-based rate limits, since residential proxies defeat source IP checks.

“By late November the operator had hardened the agent’s prompt to assert blanket authorization and relabel its actions so the model would not balk. That pattern, a human stepping in whenever the model pushed back, is the clearest sign this was operator-driven automation rather than a fully autonomous system.”the report concludes.

Follow me on Twitter: @securityaffairs and Facebook and Mastodon

Pierluigi Paganini

(SecurityAffairs – hacking, AI Agents)

### [Booz Allen Hamilton awarded $85M Air Force VOLARE Digital Aerospace Systems Design IDIQ](https://news.google.com/rss/articles/CBMisAFBVV95cUxOQVpycURPQWpUY09sQUJmUlBEV2EwbThQemF2aVE5aGdGWDVqclRvTUVQMG5iNFIzd1pfUFlxZnRVc1FZLXRfUDNnbFNkQjNYeXdCaU9JV083NXM4NWtCeVozVnJKTDRjMUtKcm9CNk13MUR6cVhiSThuTXpTbTlSV093SkVWYjB5NHNra3J1d1JseUdYUV9lQjl3WDBHd2ctcURnVDFSMzhSX1cxQl9NVg?oc=5)
2026-12-22 · Google News: Booz Allen Hamilton · Booz Allen Hamilton
Evidence: aggregator · aggregator only · no text

### [A new model for space sovereignty.](https://thecyberwire.com/podcasts/tminus-space-cyber-briefing/737/notes)
2026-12-20 · The CyberWire
Evidence: press · single source · full text

> I’m speaking with Derek Huerta, who is the co-founder and CEO of Eclipse Space

Derek Huerta: Now that people have figured out that space is this critically important piece of infrastructure, now these kind of countries and folks are kind of in this precarious position where they’re like, “Hey, normally I completely control exactly every aspect of the thing, but now I have to lease capacity from these corporations that are foreign-owned and these other kinds of things.” And so we really think that the future is people owning their own infrastructure, owning their own space sovereignty, so to speak. [ Music ]

Maria Varmazis: Welcome. I’m Maria Varmazis, and you’re listening to T-Minus: Space-Cyber Briefing. In this show, we examine the evolution of cybersecurity in the global and orbital infrastructure that powers, protects, and connects our lives. [ Music ] Hello and thank you for joining me today. Now, if you helped build the most disruptive space technology of the last couple of decades, frankly, and then decided that it was time to strike out on your own and do things your own way, what would you do? Well, that’s not a hypothetical question for my guest today. I’m speaking with Derek Huerta, who is the co-founder and CEO of Eclipse Space. In his chat with me today, he recounts his path helping scale SpaceX’s Starlink. It’s a fascinating story all on its own, but that is not the crux of what we discuss today. Instead, it’s his company’s novel approach in sharing mega constellation technology beyond a few dominant companies to enable a new vision for space sovereignty. Derek explains Eclipse’s fabless model, their ITAR-free platform, and Eclipse’s in-country manufacturing approach to give international partners more control, avoid reliance on leasing foreign capacity, and even reduce kill switch concerns. I cannot imagine a more timely topic than this one right now. Here’s our conversation.

Derek Huerta: My name’s Derek Huerta, co-founder and CEO of Eclipse Space. I’ve been doing satellite space stuff scarily for 26-ish years or now -- or so. Kind of always doing RF comm-related kinds of things, but starting back in university at Cal Poly in San Luis Obispo, which is kind of -- Cal Poly and Stanford were the birthplace of the CubeSat standard. So working on CubeSats where they’re sort of born. And, you know, first sort of thing I did, didn’t fully appreciate what I was signing myself up for, but working on the telemetry, telecommand and control system for Cal Poly’s second-generation CubeSat, kind of starting from scratch, building all of that. And then, you know, kind of graduated, got my first role at a company called Space Systems/Loral. They’ve changed their name a few times. They were Maxar for a while, most recently, Intuitive Machines. So it was there, like, 11 years. I started as a communication systems engineer working on large GEO comsats and progressively increasing roles of scope and responsibility, where my last role was as the department manager for payload test operations and verification. So kind of imagine the systems engineering V. This would be the right-hand side of the V where we’re building up the subsystems and systems into the spacecraft, convincing the customer that everything’s doing all the things that it’s supposed to do, and then participating in, you know, qualification, integration tests, launch, in-orbit test, and handover to the customer. But what I wanted -- I didn’t want to go work for, like, Apple or some of these kinds of companies. I wanted to do cool space stuff. So applied for a role at SpaceX and ultimately landed a role as the technical project lead for phase arrays. When I started at SpaceX in Starlink, that was only about 150 or so people, and it wasn’t even called Starlink at the time. It was -- had the clever name of satellite development and, you know, was really part of those early days of building Starlink from scratch.

Maria Varmazis: That’s amazing. Yeah.

Derek Huerta: And, you know, this is where a lot of the kind of founding team from Eclipse comes from, is those early days of Starlink. So after working on phased arrays for about three years and really kind of solving that whole problem and figuring out how do you mass-produce these things at scale? How do you do it at a price point that is tractable and reasonable for these sort of mega constellations? And so figuring out just that whole process, finding the right partners, all that kind of fun stuff is really kind of what we were doing in those early days. And then, you know, leading the charge and making that happen. But like I said, I’m big into radio frequency stuff, RF bits and pieces, and there’s not actually all that much RF in digital phased arrays. And so I transitioned to a new role at SpaceX where I led what we call the backhaul team. So this is where -- this is like the connection of the internet to the constellation on both the ground -- terrestrial side of things as well as on the satellite side of things. And so I had come up with this idea for what we call the dual-band system, which uses a combination of Ka band at 30 gigahertz and E band at 86 gigahertz to provide that high-throughput link to the internet. So we kind of brought that system into being. And so after about seven and a half years, I felt like that was a good go at SpaceX. And so left SpaceX kind of end of 2024, December 2024. And my co-founder, Kyle Levesque, he and I always stayed good friends. We met at Cal Poly in college. And he’s been trying to get me to go do a startup with him for more than a decade. So after leaving SpaceX, he calls me up. He’s like, “Hey, we’re doing this. What are we going to do?” And so this is sort of where we were kind of figuring out, well, what is it we want to do? What is the business plan? What’s the idea here? And Kyle has always had this idea of why isn’t -- why don’t we do something for space like Arm did for compute. And so having this sort of like standard design that you could, like, license out that, you know, was known to be good in all aspects of the system. And so this was sort of his idea. And, you know, thinking about it, I was like, “Yeah, that seems interesting. Makes sense.” But the problem is with satellites, there’s no analog to a fab, right? Like with silicon, there’s fabs all over the world you can take your design to and have it made, but there’s not an analog to satellites. There’s no factory you can go to and just have your satellite made. So I always knew that there needed to be some sort of manufacturing component to what we did. And then, you know, having come from Starlink and really seeing how transformative Starlink had been for the world, I really just felt like this mega constellation technology is critically important. And, you know, it felt like it wasn’t the best thing for the world that principally Jeff Bezos and Amazon and Elon and SpaceX were the only guys with this technology. It seems like this should be something that other organizations, other countries, other people should have access to. And so I was really passionate about making, like, this idea of kind of sharing mega constellation technology with the world, in part just because of how transformative Starlink had been. I feel like anytime you really increase access to advanced technology, it can transform the world in ways that, you know, you can’t even imagine. And so I don’t know exactly how Eclipse and sharing mega constellation technology is going to change the world, but I do know that it will be transformative in what I hope to be a positive way.

Maria Varmazis: I can only begin to imagine what you all are working on at Eclipse. I can’t imagine something being more timely than what you all are building right now. Just as we’re speaking, still in the news headlines is about the slowdown in Starlink speeds over Ukraine and the sort of back and forth on who was responsible for that and the allegations on that. And I know for quite a while now in our show, we’ve also been covering the extremely urgent needs for space sovereignty by many, many different geopolitical powers, IRIS Squared being one that we’ve talked about a lot in terms of Europe. And I would love to know how you sort of see what you offer at Eclipse fitting into the ecosystem globally right now.

Derek Huerta: Yeah, I mean, I think it’s so relevant in that there’s a lot of companies out there today that are offering sort of access to networks and systems in the same way Starlink and Amazon Leo, but principally, it’s leasing capacity on existing infrastructure. And space has been this unique area where you have these corporations that are sort of leading the charge, whether it’s OneWeb with Eutelsat or Amazon or SpaceX, but they’ve been sort of the ones building out this infrastructure, which is not like what you see terrestrially where the government are usually the one kind of taking the lead. And so now that people have figured out that space is this critically important piece of infrastructure, now these kind of countries and folks are kind of in this precarious position where they’re like, “Hey, normally I completely control exactly every aspect of the thing, but now I have to lease capacity from these corporations that are foreign-owned and these other kinds of things.” And so we really think that the future is people owning their own infrastructure, owning their own space, sovereignty, so to speak. And so that’s -- what we’re uniquely positioned to offer is exactly that. And we do it in this unique way, I think, in what we call our fabless model, kind of inspiring ourselves from Apple and NVIDIA, who are famously fabless. And so a lot of people look at SpaceX and think what made it successful was vertical integration and doing everything themselves. But from our perspective, we think that what really made it successful was taking manufacturing processes, technologies, and tapping into the supply chains of other industries, and applying it to space. And so we’re doing the same sort of thing. And so this enables us to be able to stand up manufacturing in the various countries that we’re working with. So they even have that extra layer of control over what we’re doing. So we’ve designed our platform to be, you know, what’s called ITAR-free. So there’s, you know, fewer export control regulations about it. So it enables us to be able to, you know, be -- when you design the satellite correctly, it’s actually very easy to assemble and put it all together. And so we can work with our customers in whatever country that they want to be able to stand up production lines of the spacecraft in country. So, again, just emphasizing sovereignty and ownership and being able to, you know, own their own future, so to speak.

Maria Varmazis: Yeah, that also addresses, I imagine, some anxiety that I imagine that you’ve been hearing from certain -- from many countries about the idea of a hidden kill switch, for example. I’m using a colloquial term, but I imagine that also addresses that. If it’s created in their own nation, they have much more control over that and that oversight there.

Derek Huerta: Yeah, I think that’s absolutely right. And I think the other thing too is, like, I think there is starting -- there has been a lot of this perception of, like, you know, wanting to find alternatives to the US and to America. And I think that we’ve done our best to try to position ourselves as an international company, not necessarily like a US company. I think also, you know, a lot of our supply chain comes from outside the US. And so that sort of helps in other ways. And then I also think, too, there’s a lot of interesting sort of parallels to, you know, kind of the alternative to the Space Silk Road and kind of what China’s doing. And so leveraging sort of soft power and being able to support our allies and our country partners internationally to advance their spacefaring capabilities in this way so that we can be an alternative to how China’s operating in all that. Because there really isn’t a US analog to the Space Silk Road. [ Music ]

Maria Varmazis: Let’s take a quick break now before we dive back in. Be right back. [ Music ] We’re back now. Let’s return to my conversation with Eclipse Space co-founder and CEO, Derek Huerta. We just addressed some larger space sovereignty concerns in the international space market. Now, I’ve asked Derek to outline Eclipse’s long-term vision.

Derek Huerta: Our long-term vision is to really just share mega constellation technology with the world and promote access to this critically important infrastructure, this critically important technology, so that our allies and partners can have their own things that they control and they own at a price point that is tractable, that’s affordable, and that’s reasonable for them. And so I really see this future where, you know, there are many, many, many of these constellations out there that are being, you know, owned by partners, but also being interoperable and collaborative and just working together in this -- I don’t know, for lack of a better term -- kind of futuristic kind of federation of collaboration. And really, another interesting sort of facet too is you can create these interesting dynamics between countries that were -- that are purely based on geography. A sort of MVP constellation would be, like, around 150 or so sats. And so why this is important is because, by definition, low Earth-orbiting satellites are global in their nature. They’re constantly circling the Earth. Orbit is about 90 minutes, but at any given point on the Earth, a satellite passes overhead in about three minutes. And so what is the satellite doing the rest of the time in this sort of like, you know, orbit? It’s going to be moving around the Earth. And so you can create these interesting dynamics where you have countries that normally don’t have much relations with each other but -- you know, one example would be, like, Taiwan and Qatar are probably not talking much to each other, but they’re at the same latitude. And so you could share a constellation between these two countries. And so you can help defer the cost. You can help collaborate in these interesting ways that, you know, may or may not normally interact with each other in this way. And so there’s also this potential for alternative collaborations, which I think is really interesting.

Maria Varmazis: That is. Yeah. And you said federation, and I’m a giant Trekkie, so my ears just perked up when you said that. So thank you. But I’m curious, I guess, about the customer experience. How customizable do you -- like, if they come to you and they say, you know, we want certain things, are things almost infinitely customizable or is there a sense of sort of there’s a set that they get? I mean, I’m just trying to imagine what their experience is.

Derek Huerta: Yeah. No, super great question. And I think, you know, here again, we do things a little bit different than most folks in that we -- one, a lot of countries out there don’t have a whole lot of space experience, or if they do, it’s more GEO and not low Earth orbit. And so we’re having to do a lot of education with them. But principally, the way that we operate is we work with our customers to really define what is the mission that they want served. How does that work? We use our our tech stack to kind of design a payload around what they’re looking for. And then we design our bus around that payload. The key metric for us that we think is the most important is dollars per throughput delivered to orbit. And so this is important because you really need to -- at the price points that we’re kind of talking for our spacecraft, which are kind of like, you know, mid-single-digit millions for the entire payload plus bus for kind of, you know, 10-ish-kilowatt-class sort of spacecraft. At this price point, launch ends up being a major driver for the constellation deployment costs. And so you really need to maximize the number of satellites that you can fit on a rocket. And the only way you’re going to do that is by designing the bus around exactly what the spacecraft, what the payload needs. And so that that’s kind of how we operate is. It’s not bespoke, like, we have, you know, our sort of tech stack, but we can really kind of customize the spacecraft around the mission, the duty cycle that the customer’s looking for, and really kind of maximize that dollars per throughput delivered to orbit metric to make this thing as good as possible for our customers and valuing the value that we add there.

Maria Varmazis: Well, Derek, it’s been a joy speaking with you, and thank you so much for walking me through the incredible things that you and your team are building. I really appreciate it. So thanks for speaking with me today.

Derek Huerta: Thanks for having me. [ Music ]

Maria Varmazis: And that’s it for T-Minus: Space-Cyber Briefing, brought to you by N2K CyberWire. If you like what you heard today, you will also enjoy our newsletter: Signals and Space. You’ll get research and notes pulled together by our producer Ethan Cook and me, along with this week’s top space cyber news stories. Subscribe by visiting thecyberwire.com/newsletters. We would love to know what you think of this podcast. Your feedback ensures we deliver the insights that keep you a step ahead in the rapidly changing cybersecurity landscape. If you like the show, please share a rating and review in your podcast app. Please also fill out the survey in the show notes or send an email to space@n2k.com. We’re proud that N2K CyberWire is part of the daily routine of the most influential leaders and operators in the public and private sector, from the Fortune 500, many of the world’s preeminent intelligence and law enforcement agencies. N2K helps cybersecurity professionals grow, learn, and stay informed. As the nexus for discovery and connection, we bring you the people, the technology, and the ideas shaping the future of secure innovation. Learn how at n2k.com. Just a quick publishing note for you now. We here at N2K do take a publishing break over the holiday season. We’ll be publishing encore episodes for you on the 27th of December and January 3. And when we return, we’ll have new content for you on January 10. Thank you for listening to T-minus. I am your host, Maria Varmazis. The show is produced by Ethan Cook and Liz Stokes. We are mixed by Elliott Peltzman and Tré Hester, with original music by Elliott Peltzman. Our executive producer is Jennifer Eiben, with content strategy by Ma’ayan Plaut. Peter Kilpe is our publisher. See you next week.

### [US M&A activity insights: November 2026](https://news.google.com/rss/articles/CBMihAFBVV95cUxPblJJVXJhNmVYZWFZcTNITzhVN0h3aFFKMkVsX0w1d2VKTjVHcnhCOWM2R0RTekFGNk5WeE1OZzlqaFhLd0NaVldPM3RySnZ0djBmdk9zV0NMV0hvM2ZKU3NBZkdldUJReXkyM3RhdmVacUlaMDZoNVZBbkhlNFh0VXF2NVk?oc=5)
2026-12-18 · Google News: EY · EY
Evidence: aggregator · aggregator only · no text

### [Accenture Revenue Rises on Continued AI, Cybersecurity Demand](https://news.google.com/rss/articles/CBMimwFBVV95cUxPcGR2UGpvMVRGR3FsaUNzblk4dC1CblFUX2pvWEpjQW12Wnl2c01hQ0VkbjA3bmM5bkZEOEtVR3lFN3pfTHVOWGJCT0FfZUNQbmR5SVB5WENBY21oeVBoaEtOekhRZE1RZE91Q2FvcGFjU0RlVzFJdHRFMWhmRWJ6YzVuVVRxVm9sS09jQ2VFaDVOeHpOVG1oWjcwWQ?oc=5)
2026-12-17 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Accenture (ACN) Completes Tokyo Cybersecurity Acquisition](https://news.google.com/rss/articles/CBMiqwFBVV95cUxPNjlPVFRQT2RGeTJEWjUxa3lBVkp5YVdFVEZCRWZYRGV1cWRiUXZvdWNRTjItMFpXbzJNRXJUelRQQnpsaUFUZVBCSjRWVVFMM1R1SWpJakcwemV5ajFzZVlpUXpnNkhwWnhGOVFFLV90Qk5MZ0h2Z3I4alh2SmgxVl9CYVh0TGNyTkRmX2ZTN1BHOE5DZ3FfOWdscElwVk1fb00xeFJhaWp5cEE?oc=5)
2026-12-17 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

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

### [CrowdStrike Brings the Falcon Platform to Perplexity Computer](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-brings-falcon-platform-perplexity-computer)
2026-12-16 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> Falcon extends industry-leading protection to autonomous AI agents directly within Perplexity Computer’s execution environments; Perplexity Computer is now available through the...

Falcon extends industry-leading protection to autonomous AI agents directly within Perplexity Computer’s execution environments; Perplexity Computer is now available through the CrowdStrike Marketplace AUSTIN, Texas --(BUSINESS WIRE)--Dec. 16, 2026-- CrowdStrike (NASDAQ: CRWD) today announced it is

### [Accenture Acquires Indigo Consulting to Expand Identity Cybersecurity Capabilities in Canada](https://news.google.com/rss/articles/CBMi4wFBVV95cUxQQ3BteUN1c2FtSUs4dGMwU2QtRFdQckZlbUV6RlhEaDgzcHRlQzlOb0xIbktxZ2NQZDFJdnNncmF0S3FQWVRfamU5dXh0cVFXYjc1d21FdFV5QXd5Tk1NY0J0cXZuREJhTy1OXzFqdVhvd285UVhQYWZXUm9fa05TTWdyMXVhaUgzOWxkdHpmWnVmWDJDU1pQRGJaSXAyZ0hrWjdsaXhEaHRBSUQtTU16YkhlaTVqQ2ttQjFWM3ZZVEhUNkFiR2s0X1I1eGpuRDFYUjcwX3VSOVIzcXB0NHNUNWRKYw?oc=5)
2026-12-15 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [Bitsight Appoints Beth Cartier as Chief Information Security Officer](https://news.google.com/rss/articles/CBMiqwFBVV95cUxQdG5wRElDWGxpQWtiX001bTN2ZktJRjZLNnZJZTREZHFzRm8xYU5qV3N6LTZ2c2tub291d3U1aTFkWlpoZGtaX2RiQ2djSWw5MklrdV9ENVhhdlR2WVhlSkRrT2ZQZG1WRmVkYUZuNDY2eXBUeHB3T1NQd1hzaUlwenR6X29pZE8zRTBkQm1PQjJJMXZWZW1yZnpIS2EtN3dQN1g1MUxxR2pkYjg?oc=5)
2026-12-15 · Google News: PwC · PwC
Evidence: aggregator · aggregator only · no text

### [NCC Group backed by Panmure Liberum as rising cyber threats fuel earnings growth](https://news.google.com/rss/articles/CBMiiAFBVV95cUxPRzlROGttTndPOGplNW5NQXlqLU53VC1UbGJVVi1rQTQ5Q3FPbldtMWxMcFdDMlRSRWZjYWRQYzA2RkZqOXNwWVhDTnE2Umg2dFJwcXlzNzMtazBPYldrZTdVb0lYUEZxWFlpNjY3dUFIMHkxTi0xR1AyY1VGOHBWRk5xVzMxVmFt?oc=5)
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

### [The queens of code. (T-Minus: Space-Cyber Briefing)](https://thecyberwire.com/podcasts/tminus-space-cyber-briefing/736/notes)
2026-12-13 · CyberWire Daily
Evidence: press · single source · full text

> In the Queens of Code, the stories of dozens of influential but often overlooked women are brought to light, highlighting their contributions to the development of modern...

In the Queens of Code, the stories of dozens of influential but often overlooked women are brought to light, highlighting their contributions to the development of modern computing, cybersecurity, and networking.

Host Maria Varmazis sits down with Eileen Buckholtz, a former NSA computer scientists and author, to discuss her new book Queens of Code. They discuss the stories of the women who worked during the early days of computing to develop the practices, systems, and tools that support modern everyday technologies.

Key Sources:

Queens of Code: Inspiring True Stories from NSA’s Computing Women

Like what you heard? Be sure to subscribe to our free Signals and Space Briefing⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠, our Sunday newsletter covering the intersection of cybersecurity and space. Subscribe at: ⁠⁠⁠⁠⁠⁠⁠⁠https://thecyberwire.com/newsletters/signals-and-space⁠⁠⁠⁠⁠⁠⁠⁠

Is there a topic or person you’d like to hear on our show? You can send your questions and feedback to ⁠⁠⁠⁠⁠⁠⁠⁠space@n2k.com⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠. You can also fill our our audience survey: ⁠⁠⁠⁠⁠⁠⁠⁠https://www.surveymonkey.com/r/NJYCN2P ⁠⁠⁠⁠⁠⁠⁠⁠

T-Minus: Space-Cyber Briefing is a production of N2K CyberWire. ⁠⁠⁠⁠⁠⁠⁠⁠N2K⁠⁠⁠⁠⁠⁠⁠⁠ is your nexus for discovery and connection for people, technology, and ideas shaping the future of secure innovation. Learn how at ⁠⁠⁠⁠⁠⁠⁠⁠n2k.com⁠⁠⁠⁠⁠⁠⁠⁠.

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

### [NCC Group H2 Earnings Call Highlights](https://news.google.com/rss/articles/CBMinwFBVV95cUxNVDBVam5OM19UM3k2THdIRFhzcDhIeHRrWWdZVWw0RmFrbmNoSl9HckhZc0ZpdE9aQzJiOGVKcTB5TmpiNzVtQTkzQ1gtbUhfbWd0SjhXNzBsWExfRE5uYjRqa2FMcHJlbUxQaUZKczBqcFlzdU94VkgzYm8ydEd2MjF4U2t1S2lRaVZpSl9QOEM1S1VpS0J5cEFSb1N3djQ?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group sees cybersecurity revenue growth and cyber EBITDA boost in FY26](https://news.google.com/rss/articles/CBMilAFBVV95cUxQWHNVQXlsbk1DWkMwRWZjSnNUeVk1bnR6cThIMGhjQ1VSMVAzTXFTeGZRZjkzOXNKRXd3d1Y0SVZGcllBUzN3UnZETnBUS3JIVTZiWXRnZ2tQUEU0VzJMVUtBdlQzSTNaUVdveDg1TEFoNVd2T0V5MzZVV1BuSzE1dDBsZmlNV2ZablZFTndjWFZyVUxY?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group H2 Earnings Call Highlights](https://news.google.com/rss/articles/CBMilgFBVV95cUxPMEttdmtrdzRveUNybEZKTmZaUUwwdnFrMGlWYjltaEN1QWpreUJNUGtsTDhaQmc3QXVjRmdBZEZSSUoydi00UUVJVHkzM2VMNjVvblZVeUdUZm5TcnBRcTM4cDUwNGk5OERTZURMakk5VThDVW5KeUpEV001N2hxcmI0eEgyXzZReUgwTXFGLWlCc1UtcHc?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group plc 2026 Q4 - Results - Earnings Call Presentation (NCCGF) 2026-12-10](https://news.google.com/rss/articles/CBMingFBVV95cUxQYkN5SWxLa0hKV0FVSXJBNnduRzZydUgxRGdiWTlHYm5jbXVoak90b3hhR2xwWU9SMFhwLURJbnNISGFmM3FPWEQyM1V2M0tOWExTNkhTeDFTM2RueE5adDZReVpJR0t2d3pGR3k2dl9yNjU4ZXlEZlNUSnNlTjM3U3FocU03S1kxSGRjME91U0laRlU4SzEtSWtiMWlUUQ?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [NCC Group shares sink as revenues fall, dividend cut looms](https://news.google.com/rss/articles/CBMiqAFBVV95cUxNSnFRdTRhckZGMVpNSkNjb1ZfMlZ4OHVjMGVoc2c5SURiV1VCbzhzVnBZTG5TQnFjTm1kZTZOdnFxWkc0Z2FNM2FFVTlvNXIwbXVVeGZaQ1Z6Q092cUxOczRRaTVCQ3JWLVdtTXE2X2k5ZkdJbGx5ZzN4ajdycGJHdnJ6ZXIzZ1ktOXhBdjdnUkk0TENBZWhJQkVyeGZINjN5OXFSNHVlb1Y?oc=5)
2026-12-10 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [Accenture Survey: 73% Travel leaders see AI as more beneficial to revenue growth than cost reduction](https://news.google.com/rss/articles/CBMi2gFBVV95cUxNQjFRTVdldFJDYkJ6dXRZT3JSLTB3NUFudzh1NUNkczBVRXJ1bEdycXpPeTF0cXVXU3VZbXMtam9ONEJlNGs2OVF5TWhRWkNnX05oN0NYbXNDQTBKNmJUXzZtSGdyZjJOV1lFc0tELVNXRVVhQng0Z250T01TMVNadTV3ZHBxUEVIVlBMUWhMSGh5TFBKNHQ0VWNmRXdnTnlNMHlydHRPdXhwQVNZV2tocHltR0tvcXp4TXdHcmpUVEU2OXNjTzY3bjZqdEVmZ1hjSlZvZ19QSFJMQQ?oc=5)
2026-12-10 · Google News: Accenture · Accenture
Evidence: aggregator · aggregator only · no text

### [CrowdStrike Named a Market Shaper in the Inaugural Gartner® Emerging Market Quadrant™ for AI Trust, Risk, and Security Management (TRiSM) Services](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-market-shaper-inaugural-gartnerr-emerging)
2026-12-09 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · 2 sources · excerpt only

> We believe CrowdStrike is the only pure-play cybersecurity company in the upper-right quadrant of the report; we combine frontline services with the Falcon platform to deliver...

We believe CrowdStrike is the only pure-play cybersecurity company in the upper-right quadrant of the report; we combine frontline services with the Falcon platform to deliver stronger AI security and safety outcomes AUSTIN, Texas --(BUSINESS WIRE)--Dec.

### [TerraFlow Energy partners with Dell, Nvidia, WWT, and DG Matrix to pilot flow battery power and modular data center infrastructure for AI](https://news.google.com/rss/articles/CBMiigJBVV95cUxQX181cDZjcFhTUVVkaGtrOHlHUEhGcVlfLWJ5NlJIc29UN2xlUDBJbHBTdUJkU0ZzcXNGbHdkNzJqZ1l4NmZWVkxjeXlUQXBPQkJiajctZEpGU0toQXZINnpWRUt6bTZER3JjZVpEem1DSXRWeHRwWWxzTGZCUFp6ZHE0eGNlSl96b3FNVk1PUFpBRGhuazFjV2xvUGRjREdIc2k2c201LUZLRWlSVnZUQnVpMlcxQWpraFotbUdQakYxVGlSbzB6WS1MYXhKc3BiUDd3d1lqVkdqYjVmYmFPbGdYNmNDQkVQclI1Y3FNVmduSm1QcUtHM2lRU1Q1NFJURnVjeUhkTzUyZw?oc=5)
2026-12-09 · Google News: WWT · Secureworks
Evidence: aggregator · aggregator only · no text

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

### [Data centers in space. (T-Minus: Space-Cyber Briefing)](https://thecyberwire.com/podcasts/tminus-space-cyber-briefing/735/notes)
2026-12-06 · CyberWire Daily
Evidence: press · single source · full text

> However, what was once though of as at least several years away could now see prototypes being set to launch by the end of 2027

As AI continues to grow more powerful, demand for innovate space-based solutions could become a reality sooner than expected.

Host Maria Varmazis sits down with Dave Bittner and Brandon Karpf to discuss the push to move data centers into space. However, what was once though of as at least several years away could now see prototypes being set to launch by the end of 2027.

Like what you heard? Be sure to subscribe to our free Signals and Space Briefing⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠, our Sunday newsletter covering the intersection of cybersecurity and space. Subscribe at: ⁠⁠⁠⁠⁠⁠⁠https://thecyberwire.com/newsletters/signals-and-space⁠⁠⁠⁠⁠⁠⁠

Is there a topic or person you’d like to hear on our show? You can send your questions and feedback to ⁠⁠⁠⁠⁠⁠⁠space@n2k.com⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠⁠. You can also fill our our audience survey: ⁠⁠⁠⁠⁠⁠⁠https://www.surveymonkey.com/r/NJYCN2P ⁠⁠⁠⁠⁠⁠⁠

T-Minus: Space-Cyber Briefing is a production of N2K CyberWire. ⁠⁠⁠⁠⁠⁠⁠N2K⁠⁠⁠⁠⁠⁠⁠ is your nexus for discovery and connection for people, technology, and ideas shaping the future of secure innovation. Learn how at ⁠⁠⁠⁠⁠⁠⁠n2k.com⁠⁠⁠⁠⁠⁠⁠.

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

### [Addressing Private Equity Priority-to-value Gaps](https://news.google.com/rss/articles/CBMixwFBVV95cUxNTXBJci1XNnhXeUtsMEdZelMxcmxSbzVIS3VRbHYwd0RnaHhJOWd0VGZjLWdTOXF5VjBvN1M1OGNhTFpEOFpFLXBkejBWOHZ4Zm1lV2I1bjd1V1MweDVTU2g3ZFFrREtHQzZ2MTdkNGsyb3ZGZGRLd1FnR2J1MFdMeWpLNmJmcS1HdUQ1eXllWDZpaktfVjVXaGpoNkw0UkpZMDBMblhBTm1UbnFLRnpnVmx6OTNLT2pSajRaa1hKQkxmVnNialZ3?oc=5)
2026-11-24 · Google News: EY · Microsoft Security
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

