# CI Overwatch digest: 2026-12-18 02:57 PHT
78 articles, grouped by category. Each article: heading with link, date · source · vendor, evidence, summary, then the full article text.
Evidence flags show where each record came from and how complete it is, not whether the claims are true. first-party = the vendor's or an official body's own feed; press = independent outlet; aggregator = a Google News search result; N sources = distinct feeds covering the story; text = full text saved, excerpt only, or no text saved.

## Policy, Legal & Compliance (78)
### [US Justice Department caught up in AI-powered NemesIIS hacking spree](https://www.theregister.com/security/2026/12/17/us-justice-department-caught-up-in-ai-powered-nemesiis-hacking-spree/5317290)
2026-12-17 · The Register Security
Evidence: press · 35 sources · full text

> The intrusion is the latest in a string of attacks targeting US government agencies via NemesIIS (CVE-2026-142748), the the critical vulnerability affecting classic ASP

The US Department of Justice is investigating a cyberattack on an emergency notification system after researchers reported that hackers using AI tools had breached it. The intrusion is the latest in a string of attacks targeting US government agencies via NemesIIS (CVE-2026-142748), the the critical vulnerability affecting classic ASP.NET applications running on Microsoft's Internet Information Services (IIS) web server that has been giving sysadmins headaches since its disclosure last week. Researchers at Israeli cybersecurity outfit Gambit Security, whose findings Forbes first reported, discovered the intrusion after the hackers inadvertently left their own attack logs exposed online. The logs were found on a server running Artex, an offensive security framework that harnesses multiple AI models. According to Gambit, the attackers used AI to analyze weaknesses in the DOJ's systems and scout for other potential targets. According to the researchers, the attackers' logs showed files being copied from the emergency communications system on December 10, including from databases believed to contain government employees' phone numbers and text communications. A source familiar with the incident told Forbes there was evidence that data belonging to federal law enforcement personnel had been stolen. The DOJ subsequently confirmed the incident in a statement to Politico on Wednesday. "The incident that occurred impacted a legacy system that was being decommissioned. It has been taken offline. The matter is under investigation, and there are no significant service disruptions to report at this time," the department said. The DOJ has yet to confirm what, if any, data was stolen or whether it has found evidence that the attackers used AI, but a department spokesperson told The Register: "The incident that occurred impacted a legacy system that was being decommissioned. It has been taken offline. The matter is under investigation, and there are no significant service disruptions to report at this time." Microsoft told Forbes it had seen attackers using publicly available agentic AI tools such as Artex to hunt for unpatched systems en masse. "The techniques are not new, but agentic offensive tools accelerate discovery, exploitation and post-compromise activity," a Microsoft spokesperson said. NemesIIS has made for a particularly miserable December for Uncle Sam. British cyber intelligence firm Infrawatch said last week that Chinese-speaking hackers had exploited the bug to compromise websites belonging to at least seven federal agencies, while dozens of state and municipal government organizations and several federal courts were also targeted. Whether the crooks behind the DoJ intrusion are actually the same bunch remains unclear. Microsoft issued a fix for NemesIIS last week, but attackers were already exploiting the flaw on a large scale within hours of its public disclosure. Ransomware operators have also joined in. Researchers at Palo Alto Networks' Unit 42 observed attackers exploiting the vulnerability to deploy Sorry ransomware, with file encryption beginning within seconds. The US Cybersecurity and Infrastructure Security Agency (CISA) gave federal civilian executive branch agencies until last Saturday to patch the bug. As the DOJ incident illustrates, however, getting the patch installed is only part of the cleanup for organizations that have already been compromised. ®

### [FTC seeks $1 billion Google settlement over children’s Gemini privacy](https://www.bleepingcomputer.com/news/security/ftc-seeks-1-billion-google-settlement-over-childrens-gemini-privacy/)
2026-12-17 · Bleeping Computer · Microsoft Security
Evidence: press · 2 sources · full text

> The FTC alleges that, in May 2025, Google made the teen version of Gemini available to children under 13 without implementing specific safeguards or informing parents that the...

The Federal Trade Commission (FTC) is seeking a $1 billion settlement with Google over charges that it violated the Children’s Online Privacy Protection Rule (COPPA) and the FTC Act.

According to the U.S. government agency, Google enabled Gemini-powered services by default for users under the age of 13, without notifying their parents or obtaining their consent.

The FTC alleges that, in May 2025, Google made the teen version of Gemini available to children under 13 without implementing specific safeguards or informing parents that the AI tool would be enabled by default on their children's Google accounts.

This includes the Gemini chatbot and the Gemini-powered Google Search AI Mode, which provides search services with result summaries and conversational functionality.

Allegedly, Google ignored internal employee warnings and abandoned plans to develop an age-appropriate version of Gemini before releasing it, exposing children to harms and risks.

“The company’s own internal testing showed that the version of Gemini it was rolling out to children under 13 would allow them to seek and get information on such topics as vaping and sexual encounters,” FTC says.

“The complaint alleged that Google made a conscious decision to cut parents out of the decision-making by turning Gemini on by default.”

The FTC also underlined that Google did not offer any options to turn off the Gemini-powered search functionality, leaving children exposed both at home and at school.

Settlement requirements and Google response

The FTC has proposed a settlement that would require Google to pay a $1 billion penalty, provide a version of Gemini designed for children under 13, and allow parents to enable or disable the AI tool on their children's accounts.

The agency also wants Google to provide a non-AI version of Google Search and delete all personal information collected from children through Gemini, unless it has obtained consent to retain it.

In response to the FTC settlement, Google announced that it will introduce additional controls for schools and parents over the coming months.

K-12 school administrators worldwide will be able to select a new version of Google Search that excludes AI Overviews, AI Mode, and Google Lens, and parents will be able to configure the same for their children's accounts through Family Link.

Gemini will now be disabled by default for schools, and for accounts that have it activated, Google will notify parents and schools about students’ use of the AI technology.

BleepingComputer has contacted Google to ask whether it will accept the proposed settlement terms or dispute the FTC’s allegations, but we have not received a response as of publication.

3,000 AI builds later, ask us anything

On December 15th, join Eoin Hinchy, our co-founder and CEO; Martin Moroney, our Head of AI Transformation; and Christina Troy, our Sr. Manager, IT for an open conversation about what worked, what didn't, and what we learned along the way.

Bring your questions and get candid insights!

Register and ask your question

Related Articles:

Signal to block Siri, Gemini AI from capturing chats on iOS, Android

Google lets users opt out of AI training on Search activity without disabling Search history

Google Chrome adds Gemini-powered scam detection, warns users of ClickFix attacks

DHS bans DeepSeek products across US federal civilian agencies

TikTok fined $2 bilion in Europe over addictive design

### [TikTok fined $2 bilion in Europe over addictive design](https://www.bleepingcomputer.com/news/security/eu-fines-tiktok-record-2-billion-over-addictive-design/)
2026-12-17 · Bleeping Computer
Evidence: press · single source · full text

> This follows a warning issued in February 2026, when the Commission said the app's addictive features fuel users' urge to keep scrolling, shifting their brains into an...

The European Commission has fined TikTok a record €1.91 billion (approximately $2 billion) for breaching the EU's Digital Services Act (DSA) by failing to address how its addictive design affects users' well-being.

This follows a warning issued in February 2026, when the Commission said the app's addictive features fuel users' urge to keep scrolling, shifting their brains into an "autopilot mode" by rewarding them with a stream of new content.

It also said that if those findings were confirmed, TikTok could face a fine of up to 6% of its global annual turnover and added that the company needs to change its core service design by implementing screen time breaks, adapting its recommendation system, and disabling key addictive features to avoid being fined.

However, as the Commission explained on Thursday, TikTok has failed to assess and mitigate these "serious risks" and said that TikTok's autoplay, infinite scroll, short videos, and personalized feeds still make it extremely difficult for users to disengage by reinforcing excessive, compulsive use of the service.

"Publicly available data suggests that users can easily watch more than 500 videos per day, while 15% of minors spend more than four hours a day on the platform," the Commission said.

"Research has linked such excessive, compulsive, or addiction-like use to serious negative consequences on the mental and physical well-being of users. Such consequences can include a loss of self-control, poorer attention spans and sleep deprivation. Addiction-like use has also been associated with loneliness, lower self-esteem and symptoms of anxiety and depression."

Today's fine is part of formal proceedings opened on 19 February 2024, which have also led to preliminary findings concerning TikTok's failure to ensure safe accounts for minors and to grant researchers adequate access to public data, as well as the 'rabbit hole effect' of its recommender system.

TikTok now has until the end of May 2027 to submit an action plan with measures to remedy the Digital Services Act infringements. Failure to comply with the Commission's non-compliance decision issued today may lead to further periodic penalty payments.

"We cannot accept that social media platforms put profits over well-being, and today's decision proves it. TikTok's addictive design poses serious well-being risks to all users," added Henna Virkkunen, Executive Vice-President for Tech Sovereignty, Security and Democracy.

"The app functions like a slot machine, that even minors can access 24/7. To protect EU users' well-being, TikTok must now adapt its design and set effective usage boundaries and safeguards."

In August, the US Department of Justice also announced a $400 million settlement with TikTok, parent company ByteDance, and other affiliated companies over allegations that they had violated the Children’s Online Privacy Protection Act (COPPA) since 2019.

3,000 AI builds later, ask us anything

On December 15th, join Eoin Hinchy, our co-founder and CEO; Martin Moroney, our Head of AI Transformation; and Christina Troy, our Sr. Manager, IT for an open conversation about what worked, what didn't, and what we learned along the way.

Bring your questions and get candid insights!

Register and ask your question

Related Articles:

Meta faces massive EU fine over Facebook, Instagram scam ads

European Commission confirms data theft in EU Academy breach

Member of The Com sent to prison for blackmail, sextortion

Police seizes over 100 servers in investment scam crackdown

Hackers disrupt refrigeration systems at European supermarkets

### [Google Agrees to Record $1 Billion FTC Settlement Over Gemini's Child Privacy Violations](https://thehackernews.com/2026/12/google-agrees-to-record-1-billion-ftc.html)
2026-12-17 · The Hacker News · Microsoft Security
Evidence: press · 2 sources · full text

> " Last month, Google announced that it would shut off access to Google Search in schools that turn off AI features for K-12 student accounts, sparking immediate backlash

Google has agreed to pay $1 billion to settle with the U.S. Federal Trade Commission (FTC) and allow parents and schools to use its online search engine without artificial intelligence (AI) mode.

The FTC said the settlement is the largest amount ever obtained for a violation of the Children's Online Privacy Protection Rule. The agency said Google violated privacy laws for children by enabling its AI (aka super intelligence or SI)-powered Gemini chatbot and search services by default without any clear notification or parental consent.

"Google pushed its new and highly sensitive SI-powered chatbot onto children without obtaining their parents' consent and then embedded an SI-feature into Google search without giving parents the option to use search free from SI," said Christopher Mufarrige, director of the FTC's Bureau of Consumer Protection. "Parents, not technology companies, get to decide when and how their children interact with powerful new technologies."

The FTC alleged that Google "deceptively and unfairly integrated" Gemini-powered chatbot features into Google Search for children under the age of 13 without giving parents the ability to turn them off.

It also accused the tech giant of pushing the same version of its Gemini chatbot it deployed to teens without including any additional safeguards, adding that it ignored warnings from employees and went back on its own plan to offer Gemini to young users only after developing a version that was trained to provide responses suitable for those users and after obtaining consent from parents.

The company failed to clearly communicate to parents that its Gemini chatbot would be enabled by default for users under the age of 13 during the Google account signup process.

"Instead, Google included a few oblique references to Gemini and 'generative AI' among the list of services children would have access to, which were buried behind 'show more' buttons that users had to click on to see," the FTC said. "The only notice Google provided to parents who had already created accounts for their children was an email that never explicitly indicated the service would be turned on by default."

The complaint also pointed out that the company's internal testing of the version of Gemini it was offering to children under 13 would allow them to look up and get information about topics like vaping and sexual encounters.

Furthermore, it said Google made a deliberate decision to remove parents from the decision-making process by turning Gemini on by default and offered no way for parents or schools to disable AI mode integration in search results.

"These practices not only violated the COPPA Rule but also the FTC Act by deceiving parents that they could control their children's use of Gemini," the FTC said. "Google violated the FTC Act by failing to disclose that Gemini had not been tailored for children and their developmental needs and by requiring children using Google Search to interact with a Gemini-powered chatbot that parents and schools cannot disable."

Besides the $1 billion penalty for violating the COPPA rule, Google has been ordered to provide a version of its search service that does not include the AI mode to users under the age of 13 and requires it to delete any personal information that was collected from those users through Gemini unless it has obtained parental permissions to retain that information or the deletion of such information is managed by schools.

It also requires Google to make available a control for parents and schools that provides a "Google Search Web mode" without any Gemini-powered chat services.

In response to the settlement, Google said it "heard clearly from educators, parents, and policymakers that schools and families want more control over AI products for students" and is planning to roll out a setting that allows K-12 school administrators across the world to choose a version of Search that does not have AI Overviews, AI Mode, or Lens.

Parents also have access to the setting for their kids' accounts through Family Link. It confirmed Gemini will be off by default for schools.

"We continue to believe that responsibly designed, student-appropriate AI features in Search can have a positive impact on students' learning," Chris Phillips, vice president and manager for Education, said. "But the choice to enable these features will belong to schools, with controls to choose the right Search experience for student groups they’ve defined, such as grade level."

Last month, Google announced that it would shut off access to Google Search in schools that turn off AI features for K-12 student accounts, sparking immediate backlash.

Senator Bernie Sanders called the move "extortion" and New York City Mayor Zohran Mamdani said "no corporation should have the power to dictate how we teach our children." Rohit Chopra, California Secretary of Business and Consumer Services, said that "Big Tech giants shouldn't be able to strong-arm schools, and they shouldn't use kids as subjects in their experiments."

Parul Koul, a software engineer at Google and president of the Alphabet Workers Union, called the settlement a "step in the right direction," stating Google's "recklessness has caused needless reputational and business harm."

Google's management "consistently insulted the technical expertise of its own workers by dismissing their concerns with the claim that 'search and AI are deeply integrated,' implying that an AI-free search option was impossible," Koul was quoted as saying to the Associated Press. "This was known by workers to be a baseless claim, and it is disappointing to have seen management suggest otherwise to both workers and the public."

### [ICO Fines NHS Dumfries & Galloway After 4.7TB Data Theft](https://www.infosecurity-magazine.com/news/ico-fines-nhs-dumfries-galloway/)
2026-12-17 · Infosecurity Magazine
Evidence: press · single source · full text

> The first occurred on February 19 that year, when NHSDG was told by the National Crime Agency (NCA) that its network was under attack

The UK’s data protection regulator has fined a Scottish NHS Trust £102,900 after serious security failings led to the theft of data on nearly half a million patients and staff.

The Information Commission’s Office (ICO) said in a December 16 statement that NHS Dumfries & Galloway (NHSDG) infringed Article 5(1)(f) and Article 32(1)(b) of the UK GDPR, leading to two serious security incidents in 2024.

The first occurred on February 19 that year, when NHSDG was told by the National Crime Agency (NCA) that its network was under attack.

“The investigation confirmed that NHSDG had been subject to a cyber-attack, with the threat actor(s) having established a malicious VPN session from an external IP address, using valid credentials for an account which should not have been able to access the network,” the ICO’s penalty notice revealed.

The threat actor moved through the network, compromising multiple accounts with domain admin privileges and deploying remote access tool AnyDesk to browse local and remote drives. The targeted data was compressed, staged and exfiltrated to a MEGASync account, the ICO said.

Read more on the NHS Dumfries & Galloway incident: NHS Trust Confirms Clinical Data Leaked by “Recognized Ransomware Group”

A second incident was detected on March 14, with threat actors found trying to access or copy the trust’s Active Directory domain database to steal credential and other information (aka “NTDS dumping”).

The ICO considered it highly likely the second threat actor had obtained privileged access to the network from credentials stolen in the first incident, and had exfiltrated the database to crack passwords offline.

A Huge Data Haul

The attack was subsequently linked to the INC Ransom group. In total, the hackers stole 4.7TB of data, amounting to information on at least 474,741 people, although NHSDG was unable to establish the actual figure.

A “large proportion” of this ended up on the dark web, according to the ICO. It included names, addresses, dates of birth, contact details, National Insurance information and copies of identification documents.

The haul also contained a large quantity of sensitive medical information, including mental health records, sexual health information, genetic testing results, clinical letters and details of medical treatment.

Information belonging to the National Records of Scotland was also stolen, including records relating to births, deaths, marriages, civil partnerships, divorces and stillbirths.

A Litany of Failings

The penalty notice listed a range of security failings at the trust, including:

Inadequate password security: A minimum password length of just five characters, no measures to prevent the use of known weak or compromised passwords, no adequate account lockout duration

A lack of multi-factor authentication (MFA): For remote access (eg VPN) or privileged accounts, leaving access reliant on passwords alone

Excessive account privileges: NHSDG did not properly implement the principle of least privilege resulting in excessive access rights and privileges

Insufficient monitoring: NHSDG lacked effective systems to detect suspicious activity, enabling the threat actors to go undetected continue for more than seven days

Although the fine is fairly small given the seriousness of the incident and the failings by NHSDG, it’s highly unusual for the ICO to fine public sector bodies at all given its current post-COVID policy.

David Doodson, interim head of investigations at the ICO, urged health, education and local government bodies in particular to “check their defenses” now before they’re exposed.

“Behind every piece of information stolen in this attack is a person who trusted the NHS to keep their details safe. For many, that included deeply sensitive information about their physical and mental health, which they would never expect to see exposed online,” he argued.

“This attack shows why basic cybersecurity measures cannot be treated as optional. We recognise that organizations will continue to face determined cyber-attacks, but they must make themselves a harder target.”

### [Hackers Breach U.S. Justice Department Emergency Alert System Using AI-Assisted Attack Tools](https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html)
2026-12-17 · The Hacker News
Evidence: press · single source · full text

> "It’s the first serious vulnerability in an extremely popular system in the age of agentic attacks

Hackers broke into a U.S. Justice Department system used to send emergency alerts to federal personnel, according to security researchers and people familiar with the incident.

Files copied from the system's databases are believed to include employees' phone numbers and text communications. The department has taken the system offline and says it was already being retired.

"The incident that occurred impacted a legacy system that was being decommissioned," a department spokesperson said in an emailed statement yesterday. "It has been taken offline. The matter is under investigation, and there are no significant service disruptions to report at this time."

The intrusion was found by Eyal Sela, research lead at Gambit Security, an Israeli cybersecurity firm, after the hackers left their own logs on a server running ARTEX, a tool that uses multiple AI models to carry out cyberattacks.

The firm declined to name the victim, but a source with knowledge of the attacks told Forbes that the target was the department's alert system, run by its Office of the Chief Information Officer, and that the logs indicated stolen data on federal law enforcement personnel.

The attackers copied files, including from the system's databases, on December 10 and used AI to study the system's weaknesses and identify other possible targets, according to the report's findings, reviewed by Politico. "We believe the data includes phone numbers as well as textual communication," the firm said in the report.

The leaked records showed that the attackers accessed databases that appeared to contain the data, and the severity of the attack is unclear. The researchers alerted the department late last week, and the system's server, hosted on Amazon's GovCloud, was offline as of December 13, according to the first report, from Forbes.

The department has not yet said whether any files have been confirmed to have been taken, how many people are affected, or whether any alerts were missed while the system was offline. Its spokesperson did not answer further questions from Reuters, which carried the emailed statement.

Another group of hackers put the same alert system on a target list but did not attack it, security company SOCRadar told Forbes, adding that, in the activity it tracks, it has seen no successful breach of any departmental system.

Wider Attacks on Government Microsoft Servers

The intrusion occurred during a wave of attacks on servers running Microsoft's Internet Information Services (IIS) web software and classic ASP.NET, exploiting a critical flaw called NemesIIS.

The flaw, CVE-2026-142748, allows an attacker to run code on such a server with a single web request and no login, and patches were released with its disclosure on December 8.

Attacks were recorded the next day, CISA added the flaw to the US exploited-flaws catalog on December 9 with an entry noting known ransomware use, and mass exploitation followed within days.

"It's very bad," Sela said of the flaw. "It’s the first serious vulnerability in an extremely popular system in the age of agentic attacks."

Gambit said the attackers who reached the alert system exploited a flaw in a widely used Microsoft platform, and the department said in an initial statement that it was assessing the impact of the Microsoft vulnerability and moving immediately to fix it. The exact flaw used in the intrusion has not been publicly identified.

Microsoft said its analysts directly observed ARTEX in many of the NemesIIS attacks, and in earlier ARTEX attacks last week the tool's agents searched compromised servers for ASP.NET machine keys and database credentials.

"The techniques are not new, but agentic offensive tools accelerate discovery, exploitation and post-compromise activity, increasing the need for layered, automated defenses alongside timely patching," company spokesperson Ben Hope said.

Attackers left working web shells, scripts that keep remote access, on 81 US government servers between December 9 and 10, in under 13 hours, according to exposed operator records that security company Infrawatch found on the attacker's own staging server.

The firm believes a Chinese-speaking actor used ARTEX to run the intrusions. The counts are the operator's own records, and the report does not name the Justice Department.

Reuters reported earlier this week that around 80 government agencies, including NASA, the Department of Energy and the US Patent Office, were hit in the same wave, a count of organizations rather than servers. No public account so far names the attacker behind the alert-system intrusion or ties it to those records.

Governments elsewhere have confirmed break-ins of their own. In Luxembourg, an attacker used NemesIIS on the evening of December 9 to break into an internet-facing server at the social security inspectorate, then reached other government servers and one on the state IT network, according to the government's crisis-unit statement. The affected servers were isolated and reinstalled.

Austria's Interior Ministry said yesterday that an AI-generated attack affected part of the network of its state protection and intelligence service, but that the separate networks for classified material and international exchange were unaffected. Which data on unclassified systems was accessed is still under investigation, and the ministry's statement names no flaw or attacker.

San Diego Superior Court said the flaw temporarily disrupted some public services earlier this week, while court calendars kept running and no compromise of sensitive data had been confirmed, according to its court notice.

Trend Micro said earlier this week that data leaked from one of its IIS servers via NemesIIS exposed partner portal names, email addresses, usernames, and passwords, according to its incident notice. It reset the affected passwords and said it had seen no unauthorized logins with the leaked data so far.

Microsoft's technical guidance for the attacks is to install the December 8 .NET Framework update and the December 10 Windows and IIS update, which fixes a second exploited flaw, then reboot the server once.

Restarting IIS or recycling application pools is not enough. Patching alone does not remove access gained with stolen machine keys, which should be replaced where compromise is suspected, and temporary controls such as firewall rules do not replace the updates.

### [France Widens Cybersecurity Rules to More Than 15,000 Organizations as Resilience Bill Clears Parliament](https://cyble.com/blog/france-national-assembly-cybersecurity-bill/)
2026-12-17 · Cyble
Evidence: first-party · single source · full text

> Preparing for the New Obligations with Cyble With thousands of French businesses and local authorities about to come under cybersecurity duties, knowing which threats target...

Key Takeaways

French lawmakers have approved a bill that raises the number of organizations bound by cybersecurity obligations from about 500 to more than 15,000.

The text covers the resilience of critical infrastructure and the strengthening of cybersecurity, and was handled under the accelerated procedure from October 15, 2024.

A joint committee reached agreement on the remaining provisions, and both chambers read the compromise text on December 14 and 15, 2026.

Prime Minister Sebastien Lecornu said cybersecurity should rank alongside the other strategic risks business leaders deal with.

A Much Larger Group of Regulated Entities

France is about to bring far more of its economy under formal cybersecurity requirements. The National Assembly adopted the bill on resilience of critical infrastructure and strengthening of cybersecurity, which extends obligations that once applied to roughly 500 organizations to more than 15,000, according to Prime Minister Sebastien Lecornu.

In a post on X, Lecornu described the goal as helping French businesses and local authorities get ready for cyberattacks and get back on their feet quickly when one hits. "Cybersecurity must be a top priority for business leaders, on an equal footing with the other strategic risks they face," he said.

The jump in scope is the headline change. Companies and public bodies that have so far sat outside the national framework will now have to treat cyber risk as a compliance matter rather than an optional investment.

How the Bill Began

The government launched the accelerated procedure for the text on Tuesday, October 15, 2024. On the same day, Bill No. 33 (2024-2025) was tabled in the Senate by Antoine Armand, then Minister of the Economy, Finance and Industry, and Patrick Hetzel, then Minister of Higher Education and Research. The submission came with an explanatory memorandum, an impact assessment and an opinion from the Council of State.

First Reading in the Senate

A special commission in the Senate took up the bill. Senators Michel Canévet, Patrick Chaize and Hugues Saury filed Report No. 393 (2024-2025) on March 4, 2025, along with a summary of key points, and the commission's text, No. 394 (2024-2025), was submitted the same day.

The chamber debated the bill in public session on March 11 and 12, 2025, with amendments tabled and adopted on the commission's version. The Senate then passed Text No. 78 (2024-2025) on March 12, 2025.

First Reading in the National Assembly

The Senate's version reached the National Assembly as Text No. 1112 on March 13, 2025. A special committee examined it, and on September 10, 2025, deputies Éric Bothorel, Mickaël Bouloux, Catherine Hervieu and Anne Le Hénanff filed Report No. 1779. Volume I contained a summary, commentary on the articles and a list of people heard; Volume II held the minutes. The committee's text, also numbered 1779, was filed that day.

After public session debate, the Assembly amended the bill as Text No. 366 on November 17, 2026. The amended bill, No. 189, was tabled on Tuesday, November 24, 2026.

Joint Committee Reaches Agreement

Because the two chambers had passed different versions, a joint committee (CMP) was convened on November 24, 2026, to propose a text on the provisions still in dispute. The committee reached agreement.

Éric Bothorel of the Together for the Republic group was named rapporteur on Thursday, December 10, 2026. That day, Senator Damien Michallet and Bothorel filed the joint committee's report, No. 266 (2026-2027) in the Senate and No. 3611 in the National Assembly. The Assembly published its copy online on Friday, December 11, at 6:10 PM.

The committee's text was filed the same day as No. 267 (2026-2027) in the Senate, published online on December 10, and as No. 3611-A0 in the National Assembly, published online on December 11 at 3:20 PM.

Final Readings

The National Assembly read the joint committee text on Monday, December 14, 2026, adopting it as Text No. 406, the provisional version known as the "petite loi."

The Senate followed on Tuesday, December 15, 2026, during an afternoon public session that ran for more than five hours in total. Damien Michallet, the Senate's rapporteur for the joint committee, Michel Canévet, rapporteur of the bill, and Anne Le Hénanff, now Minister Delegate for Artificial Intelligence and Digital Technology, all addressed the chamber. Senators then discussed Articles 16 and 40 of the compromise text, and amendments were tabled and adopted on committee text No. 267.

Explanations of vote came from Frank Giletti (UNT), Bernard Fialaire (RDSE), Olivier Cadic (UCI), Corinne Narassiguin (SER), Marianne Margaté (CRCE-K), Vanina Paoli-Gagin (The Independents), Samir Rhimini (The Republicans), Nadège Havet (RDPI) and Thomas Dossus (GEST). Le Hénanff spoke again before senators held a public vote. The Senate's analytical report of the December 15 sitting records the public ballots.

What it Means for Organizations

The move from about 500 covered entities to more than 15,000 means many mid-sized companies, suppliers and local authorities will face cybersecurity duties for the first time. Lecornu's framing puts responsibility with leadership: cyber risk is to be weighed at board level alongside financial, operational and other strategic threats.

For organizations newly in scope, the practical work is likely to involve assessing current security controls, preparing incident response and recovery plans, and making sure management understands its obligations before the new regime takes effect.

Preparing for the New Obligations with Cyble

With thousands of French businesses and local authorities about to come under cybersecurity duties, knowing which threats target them is a practical first step. Cyble's threat intelligence platform helps security teams track threat actor activity, monitor for exposed credentials and leaked data, and spot risks across their attack surface and supply chain, so they can plan defenses and incident response with current information.

Book a personalized demo to see how Cyble can support your organization's cyber resilience.

References

Senate legislative history: Draft law on the resilience of critical infrastructure and the strengthening of cybersecurity

Bill No. 33 (2024-2025), as tabled in the Senate on October 15, 2024

Report No. 393 (2024-2025): Key Points summary by the Senate special commission

Text No. 1112, transmitted to the National Assembly on March 13, 2025

Text No. 366, amended by the National Assembly on November 17, 2026

Report No. 266 (2026-2027) of the Joint Committee

Text No. 267 (2026-2027) of the Joint Committee

LCP: National Assembly approves the cybersecurity bill

Disclaimer: This article is based on publicly available parliamentary records and media reports as of December 16, 2026, and is provided for informational purposes only. It does not constitute legal or compliance advice. The law has yet to be promulgated, and its final scope and obligations will depend on the published text and any implementing decrees. Organizations should refer to the official texts and seek qualified legal counsel to determine how the requirements apply to them.

The post France Widens Cybersecurity Rules to More Than 15,000 Organizations as Resilience Bill Clears Parliament appeared first on Cyble.

### [US Justice Department confirms cyberattack amid AI hacking wave](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/)
2026-12-16 · Bleeping Computer
Evidence: press · single source · full text

> While SOCRadar found evidence to the of an AI-powered offensive security framework in these attacks, the researchers also discovered other attackers using ARTEX to exploit the...

The U.S. Department of Justice (DOJ) is investigating a data breach after hackers compromised its emergency communications system in an AI-powered cyberattack exploiting the critical NemesIIS vulnerability.

NemesIIS, tracked as CVE-2026-142748, is a critical remote code execution vulnerability in classic ASP.NET on Microsoft IIS that allows unauthenticated attackers to execute code on vulnerable servers using a single malicious HTTP request. Microsoft patched the vulnerability on December 8, but threat actors have since exploited it in widespread attacks.

As first reported by Forbes, researchers at cybersecurity firm Gambit Security discovered the breach after the threat actors mistakenly exposed logs from ARTEX, an AI-powered penetration testing framework increasingly used in cyberattacks.

The compromised system is used to notify Justice Department personnel during emergencies, with the attackers' logs indicating they accessed databases believed to contain government employees' phone numbers and text communications.

A source familiar with the incident told Forbes that there was evidence the hackers had stolen data on federal law enforcement personnel.

Gambit Security reportedly notified the DOJ late last week, with the affected system taken offline.

In a statement to Reuters on Wednesday, the Justice Department confirmed that the incident affected a legacy system that was already being decommissioned.

"It has been taken offline. The matter is under investigation, and there are no significant service disruptions to report at this time," a DOJ spokesperson told Reuters.

In a report published earlier this month, Gambit Security said it had investigated hundreds of AI-assisted and fully autonomous cyberattacks over the past year.

The researchers found that AI agents could independently exploit vulnerabilities, develop custom attack tools, and adapt to organizations' defensive measures with minimal human intervention.

A wave of AI-powered cyberattacks

The reported Justice Department breach follows a wave of AI-assisted cyberattacks targeting numerous U.S. government agencies over the past two weeks.

In a report published last week, cybersecurity firm SOCRadar said it discovered attacker logs exposed online that documented successful exploitation of NemesIIS (CVE-2026-142748) at 96 organizations, predominantly U.S. federal, state, and local government entities.

The logs indicated the deployment of 150 webshells across 92 servers at 78 organizations, with the attackers gaining SYSTEM-level privileges on 38 hosts.

While SOCRadar found evidence to the of an AI-powered offensive security framework in these attacks, the researchers also discovered other attackers using ARTEX to exploit the same vulnerability.

On December 12, managed detection and response (MDR) company Huntress reported that attacks exploiting NemesIIS had impacted at least 3,395 servers across 3,066 organizations.

Cybersecurity firm Infrawatch also reported that a threat actor believed to be using the ARTEX AI-powered penetration testing framework compromised 81 U.S. government servers in less than 13 hours.

On Monday, Reuters reported that data from hackers exploiting NemesIIS identified approximately 80 U.S. government entities as victims, including NASA, the Department of Energy, the National Park Service, and the U.S. Patent and Trademark Office.

Maryland Governor Wes Moore also declared a state of emergency on Friday after a cyberattack forced the state's unemployment insurance portal offline, describing a coordinated AI-driven campaign targeting unemployment systems in at least 17 states.

Last week, it was also reported that hackers had breached U.S. Cyber Command and separately targeted the Pentagon's software supply chain.

The attacks come amid a surge in cybersecurity incidents affecting the U.S. insurance industry, with Principal Financial Group, MetLife, and Liberty Mutual recently disclosing security incidents.

On Tuesday, insurance giant Allstate disclosed that it believes widespread service disruptions that began in mid-November were caused by AI-driven cyberattacks.

3,000 AI builds later, ask us anything

On December 15th, join Eoin Hinchy, our co-founder and CEO; Martin Moroney, our Head of AI Transformation; and Christina Troy, our Sr. Manager, IT for an open conversation about what worked, what didn't, and what we learned along the way.

Bring your questions and get candid insights!

Register and ask your question

Related Articles:

Deloitte discloses data breach affecting employee payroll info

Nestlé confirms cyberattack impacting customer, partner data

Australia Post discloses data breach affecting 5 million customers

DoorDash discloses data breach caused by AI-powered cyberattack

Port of Rotterdam Authority discloses data breach after cyberattack

### [EU and UK issue fresh cyber sanctions](https://databreaches.net/2026/12/16/eu-and-uk-issue-fresh-cyber-sanctions/)
2026-12-16 · Databreaches.net
Evidence: press · single source · excerpt only

> Catalin Cimpanu reports: The EU and the UK on Monday both imposed separate sanctions on Iranian and Russian hackers, respectively, for cyberattacks that resulted in pretty...

Catalin Cimpanu reports: The EU and the UK on Monday both imposed separate sanctions on Iranian and Russian hackers, respectively, for cyberattacks that resulted in pretty serious consequences this year. The UK sanctioned FSB Center 16, a notorious cyberintelligence arm of the Russian Federal Security Service. UK officials said FSB cyber units hacked “a target...

### [Privacy Is Hard. NIST Updates Framework to Make It Easier](https://www.darkreading.com/data-privacy/privacy-hard-nist-update-framework-help)
2026-12-16 · Dark Reading · Microsoft Security
Evidence: press · single source · no text

### [Tenable One achieves FedRAMP High “In Process” designation, with final authorization expected in 2027’s first half](https://www.tenable.com/blog/tenable-one-fedramp-high-in-process)
2026-12-16 · Tenable Blog · Tenable
Evidence: first-party · single source · full text

> Tenable One’s path towards FedRAMP High authorization hit the important “In Process” milestone, which gives us confidence it will get authorized in the first half of 2027

Tenable One’s path towards FedRAMP High authorization hit the important “In Process” milestone, which gives us confidence it will get authorized in the first half of 2027. Here is what it means for your federal agency and how to plan accordingly.

Key takeaways

Tenable One is now “In Process” for FedRAMP High, with authorization expected in the first half of 2027.

FedRAMP High is the most stringent FedRAMP baseline, required for cloud services that protect the most sensitive unclassified federal data.

You can start planning your move now. Tenable One already holds FedRAMP Moderate authorization, and our public sector team can help you map next steps.

If you run cloud workloads, Tenable One Cloud Exposure is already authorized at FedRAMP High and Impact Level 5 (IL5).

Federal agencies expect their security teams to detect more security issues, fix them faster, and demonstrate that progress to oversight bodies. However, doing so is increasingly difficult as agency attack surfaces expand across cloud workloads, on-prem infrastructure, and operational technology (OT) systems.

Today, agencies’ visibility into their environments is often fragmented across disconnected, siloed security tools, many of which store their data in cloud services that lack the FedRAMP authorization levels that agencies require. To close those gaps, agencies should adopt a unified exposure management platform that gives them a unified view of all of their assets and their security flaws, and helps them quickly prioritize and take remediation action.

That’s why I’m pleased to share that the Tenable One Exposure Management Platform is officially “In Process” for FedRAMP High authorization. Reaching this milestone brings us a major step closer to giving federal agencies the option of using our platform to secure the cloud systems that handle their most sensitive unclassified data.

As we actively work toward full authorization, which we expect to achieve in the first half of 2027, your agency now has the opportunity to plan your move to a FedRAMP High authorized platform like Tenable One, rather than scrambling after a mandate or audit.

Below we unpack what this means for your agency’s mission, where Tenable One stands in the authorization process, and what you can do next.

Why FedRAMP High matters to your mission

FedRAMP, the Federal Risk and Authorization Management Program, sets security requirements for cloud services that federal agencies use. It has three baselines – Low, Moderate and High – based on how severe the impact would be if the data a service handles were lost, stolen or disrupted. FedRAMP High, the most stringent, has the most security controls and applies to systems where a compromise could have a severe or catastrophic effect.

Agencies that handle high-impact data should not have to choose between seeing all of their assets and staying within FedRAMP requirements. FedRAMP High is required for cloud services protecting the most sensitive unclassified federal data, such as law enforcement, emergency services, financial, and health information. A unified exposure management platform like Tenable One that is built to meet those requirements lets you do three things that are hard to accomplish with fragmented, siloed security tools:

See your whole attack surface in one place, across IT, cloud, and OT, instead of reconciling siloed tools’ fragmented dashboards and separate reports.

Focus on the most critical security issues affecting your agency’s mission. Tenable One unifies your risk data so you can quickly pinpoint and remediate the exposures most likely to affect your most important systems.

Show progress to oversight bodies with unified, contextually-rich evidence of remediation.

For teams already working to meet current federal directives, including Executive Order 14412, BOD 26-04 and OMB M-26-14, consolidating exposure data into one governed exposure management platform also means having to assess fewer security tools and maintaining fewer tool integrations, while shortening the path from finding to fixing security issues.

As agencies increasingly adopt AI within sensitive environments, we’re working to bring new capabilities into the FedRAMP High version of Tenable One, including Tenable One AI Exposure, Tenable Hexa AI and third-party data ingestion.

Where Tenable One stands in the FedRAMP High authorization process

Tenable One already has FedRAMP Moderate authorization. What does it mean that it is now “In Process” for FedRAMP High? Federal agencies have relied on Tenable for more than 20 years, and we understand the importance of secure cloud computing in environments as sensitive and critical as the federal government. You can now start your own risk and procurement planning for adopting Tenable One.

Having reached “In Process” status, Tenable One will next be independently assessed. If the independent assessment is successful, Tenable One will be positioned for full FedRAMP High authorization.

In the meantime, you can start your risk and procurement planning now:

Scope your move to FedRAMP High. Work with our public sector team to map your transition, so you’re ready when Tenable One gets authorized.

Follow our status. Check the Tenable One listing on the FedRAMP Marketplace for the latest updates.

If your agency runs cloud workloads, Tenable One Cloud Exposure is already authorized at FedRAMP High and Impact Level 5 (IL5). Read that announcement here.

If your agency is evaluating adopting an exposure management platform to secure cloud environments requiring FedRAMP High-authorized security products, we’d welcome the conversation.

Reach out to the Tenable public sector team today.

Learn more

Tenable One Exposure Management Platform

Exposure management for federal agencies

Tenable FedRAMP portfolio

Tenable One on the FedRAMP Marketplace

### [Risky Bulletin: EU and UK issue fresh cyber sanctions](https://risky.biz/RBNEWS647/)
2026-12-16 · Risky Business News
Evidence: press · single source · full text

> Risky Bulletin Podcast December 16, 2026 Risky Bulletin: EU and UK issue fresh cyber sanctions Presented by Catalin Cimpanu News Editor Claire Aird Newsreader The EU and UK...

Risky Bulletin Podcast

December 16, 2026

Risky Bulletin: EU and UK issue fresh cyber sanctions

Presented by

Catalin Cimpanu

News Editor

Claire Aird

Newsreader

The EU and UK issue a fresh batch of cyber sanctions, hackers breach the French Treasury, Trend Micro discloses security breach, and Finland approves new police surveillance powers.

Your browser does not support the audio element.

Risky Bulletin: EU and UK issue fresh cyber sanctions

0:00 / 9:47

Subscribe

Show notes

Risky Bulletin: EU and UK issue fresh cyber sanctions

### [Group-IB Threat Intelligence Supports Europol and Eurojust Coordinated Action Against Akira Ransomware in 13 Countries - IT Security / Anti-Spam / Cybersecurity - Group-IB](https://news.google.com/rss/articles/CBMi8wFBVV95cUxNRS0wYVJPaUowUGk4Nm9EQ2xyUTBYLUgyRGc1LXotNXM3MlQ0QWJMQjIxdDAwLTFOTXRZTUxLXzdqaFhpNjZKMlRaclNtaW5HcUg4Z0V0ajdhb0h6ejU4eHR2YVFFekl5LXhtUUtmNVlYZFNhMXR3RlZzNWpTV2J2bmtOY0w3djhmbWx5cXdMVU5qTGhwZXY1aXgzNy1FMm9XaHNvbEU3S2FWbjFNLUJXRWJHZUpSWUZDNm5WcFowQlZ2ek1MUGtBeFpLdGozWklKWkZWTnJtYlZfeE5GZVVZeGtzdnozMHVQd1lKNFJOckRjT2c?oc=5)
2026-12-15 · Google News: Kudelski Security · Kudelski Security
Evidence: aggregator · aggregator only · no text

### [Akira ransomware infrastructure crippled by global law enforcement](https://www.csoonline.com/article/4261275/akira-ransomware-infrastructure-crippled-by-global-law-enforcement.html)
2026-12-15 · CSO Online · Secureworks
Evidence: press · 2 sources · full text

> 22 million) in crypto and fiat currencies, authorities announced on Monday

A massive 3-year law enforcement crackdown on the Akira ransomware group that involved 12 countries has seized more than 300 servers, imaged 750 servers, and recouped about $3 million in US dollars plus more than €3 million (about $3.22 million) in crypto and fiat currencies, authorities announced on Monday.

Europol said that this crackdown was the first broadly coordinated action against Akira, and involved law enforcement and judicial authorities from Finland, France, Germany, Italy, Japan, the Netherlands, Poland, Romania, Sweden, Switzerland, the United Kingdom, and the United States of America. The action was coordinated by Europol and Eurojust, with operational support from private industry partners Bitdefender, Intel 471, Group-IB, and Qintel.

But consultants said this crackdown will likely at best deliver a very brief pause in ransomware activity, especially given that no members of Akira itself were arrested, only an employee of a service provider. However, there is a historical pattern that these large crackdowns do slowly reduce the monetary value of ransoms over time.

Akira is one of the planet’s largest ransomware groups, and has been around since April 2023, but that origin date is misleading because it has also existed as Conti, Karakurt, Royal, TommyLeaks, and SchoolBoys Ransomware.

A statement from Europol said that law enforcement has identified more than 12,000 businesses worldwide who have fallen victim to this group, and an American legal filing said that the FBI had confirmed approximately 1,830 Akira attacks in the United States and estimated ransom payments of approximately $400 million.

‘The money tells the story’

That dollar figure also plays into the significance of this latest law enforcement crackdown.

“The money tells the story,” said Frank Dickson, principal analyst at Dickson Research. “Police seized about $3 million, against roughly $400 million paid by US victims. That is less than a penny on the dollar. When a takedown takes the servers but leaves the people, the people pick a new name and rent new servers. Sad but true.”

One encouraging perspective came from Aman Mahapatra, chief strategy officer for New York City-based technology consulting firm Tribeca Softech. He argued that this crackdown may ultimately hurt global ransomware gangs by slowly reducing the amount of money they can extort.

He cited reports showing that although there was a 50% increase in attacks last year, “total payments fell for a second straight year. That puts the 2025 payment rate at 28%, against 79% in 2022. The moles keep coming back, but each one gets paid less.”

However, Europol noted that fewer than 20% of victims reported attacks to police, and they often omitted ransom details. That large number of victims who have kept silent helps the criminal groups and makes it more likely that more businesses will be attacked.

Pay attention to warnings

US authorities also reported that the FBI has provided more than a thousand notifications resulting in dozens of victims avoiding ransomware attacks. That stat suggests that law enforcement has been closely watching Akira for quite some time, giving it the opportunity to give a heads-up to so many businesses.

These FBI notifications should be taken seriously by enterprise CISOs, say analysts. It is often difficult and time-consuming for a law enforcement message to get to the right people in an enterprise. And once that law enforcement message gets through to the right person, the question arises whether they even have the authority to immediately shut down whatever needs to be shut down.

This ought not to be an issue, said Justin Greis, CEO of consulting firm Acceligence. “The security team, legal counsel, and business leaders should already understand who can authorize action when containment could interrupt an important service.”

Added Brian Levine, a partner with consulting firm Control Risks: “When the FBI calls to say it sees an attacker in your network, pick up the phone.”

Don’t dismiss impact

Greis encouraged CISOs to not dismiss the impact of this crackdown on the cybercriminals. “Replacing a server may be straightforward, but rebuilding an operation while investigators are examining its infrastructure, transactions, and relationships can introduce cost and uncertainty,” he said.

Levine agreed.

“Knocking out more than 300 servers and domains at that scale isn’t a speed bump. Rebuilding a trusted, global criminal operation means new hosting, new communication channels, and new partners who aren’t talking to the FBI, and that takes time and money,” Levine said. “Meanwhile, every Akira affiliate now has to wonder what investigators pulled from more than 750 imaged servers.”

He pointed out that while criminals encrypt their data, “in my experience as a cyber prosecutor, there is almost always useful information to be gathered in these servers that will help establish the identity and location of these threat actors. That fear is the deterrent. Every other ransomware crew watching this was just reminded that the infrastructure they rely on can become evidence against them.”

That said, Levine also believes that the impact of this crackdown may be nuanced and possibly even short-lived.

“CISOs shouldn’t celebrate or relax,” he said. “Akira’s affiliates will be working for someone else by Friday, using the same playbook against the same unpatched VPNs and the same accounts without MFA. A takedown in Romania doesn’t fix your remote access.”

### [Border Patrol Agent Charged With Murder in Alex Pretti’s Killing](https://www.wired.com/story/border-patrol-agent-charged-with-murder-in-alex-prettis-killing/)
2026-12-15 · Wired Security
Evidence: press · single source · full text

> In an interview with federal investigators on June 29, Ochoa confirmed he was the officer who fired on Pretti first

In an interview with federal investigators on June 29, Ochoa confirmed he was the officer who fired on Pretti first. Court records indicate that, according to body camera footage from the scene, Pretti’s gun was removed at 9:01:12 am local time. Ochoa fired the first shot at 9:01:13. The indictment says Pretti’s firearm did not have a round in the chamber when he was shot.

Pretti’s firearm was legally purchased.

Ochoa “consistently referred to the civilians on the scene of the shooting as ‘agitators,’” per the court records, at one point stating. “I would call them ‘agitators’ at the very least, if not insurrectionists.” Citing the gas masks and protective equipment many Twin Cities residents donned while confronting the feds last winter, Ochoa told investigators he was under the impression the civil disobedience was “not only an organized criminal conspiracy but maybe a well-funded criminal conspiracy because this equipment costs money.”

Ochoa told investigators that he didn’t believe that the protesters' actions were covered “under the protection of the First Amendment.”

Since Operation Metro Surge concluded, the Hennepin County Attorney’s Office has aggressively pursued criminal investigations into the conduct of federal agents during the lethal immigration blitz. In May, the prosecutor filed felony charges against Texas-based ICE agent Christian Castro for the nonlethal shooting of Julio Cesar Sosa-Celis after chasing the man into a Minneapolis home and allegedly firing at him through a closed door. The US Attorney's Office in Minnesota is also charging Castro with several counts of making false statements to the FBI; during an interview with agents following the shooting, Castro alleged that Sosa-Celis assaulted him with a shovel.

The Hennepin County prosecutor is also investigating a number of high-profile incidents involving ICE agents, including several clashes involving retired Border Patrol commander-at-large Gregory Bovino, who led the Trump administration’s immigration surges in early 2026.

According to filings in Minnesota state court made in mid October, the Hennepin County Attorney’s Office claims that federal officials have ceased cooperating with Minnesota law enforcement—in a declaration, Moriarty said she was told that evidence sharing would be paused indefinitely “in light of challenges with DC”—and are refusing to allow the Minnesota Bureau of Criminal Apprehension access to specific key evidence, such as Ross’ phone and the firearm allegedly used by Ochoa, which were collected at the scenes of Good’s and Pretti’s killing.

UPDATE: 12/15/2026, 3:20 pm EST: WIRED has updated the article with additional details from the criminal complaint, including the alleged presence of a CBP supervisor.

UPDATE 12/15/2026, 3:55 pm EST: WIRED has updated the article with additional details from the criminal complaint, including statements Ochoa made during an interview with investigators.

### [Introducing the Landing Zone Accelerator on AWS Universal Configuration and LZA Compliance Workbook](https://aws.amazon.com/blogs/security/introducing-the-landing-zone-accelerator-on-aws-universal-configuration-and-lza-compliance-workbook/)
2026-12-15 · AWS Security Blog
Evidence: first-party · single source · full text

> The Universal Configuration is the first sample configuration accompanied by the LZA Compliance Workbook available on AWS Artifact

November 20, 2025: Original publication date of this post. This post has been updated to reference the most recent version of the LZA Compliance Workbook (v1.4.0) published to AWS Artifact and to introduce the Controls Acceptance Testing Suite (CATS).

We’re pleased to announce the availability of the latest sample security baseline from Landing Zone Accelerator on AWS (LZA)—the Universal Configuration. This security baseline was crafted following years of field experience with highly regulated customers, including government agencies across the world, and in consultation with the AWS Partner Network and industry experts. It was purpose-built to help you implement security at-scale and meet technical compliance requirements from frameworks across geographic regions and industry verticals. The Universal Configuration’s security baseline, documented in the LZA Compliance Workbook, can now be tested with our new Controls Acceptance Testing Suite (CATS) tool. The suite of tests for the Universal Configuration incorporate granular mappings to technical controls for all 27 frameworks included in the workbook today. Together, these solutions can replace months of effort by reducing the complexity of system design for compliance. With the release of CATS, you now can prove your security baseline is implemented on-demand and generate reports in various formats, including OSCAL, mapped to the framework of your choosing.

As organizations grow, they typically pursue or must adhere to new security compliance certifications. LZA and the Universal Configuration help organizations of all sizes and phases in their security and compliance journey. The speed of deployment, step-by-step documentation, and compliance resources can reduce traditional assessment and authorization timelines by months and result in more predictable and successful audit outcomes. This enables more freedom to invest resources to grow your business instead of choosing between security or compliance tradeoffs.

The LZA Universal Configuration security baseline helps organizations:

Automate deployment of a security baseline for your multi-account AWS environment

Foundational security controls based on AWS Well-Architected best practices

Apply consistent and predictable security controls post-deployment

Enable and integrate with native AWS security, identity, and compliance services

Implement controls across system layers

Organization-wide security architecture

Perimeter and resource-specific preventative, proactive, and detective controls

Support for multi-AWS Region resilience, disaster recovery, and active failover

Establish a foundation for security and compliance readiness

Built-in AWS security best practices and technical implementation statements

Map LZA capabilities across global and industry-specific compliance frameworks

Deploy hundreds of controls hours instead of months

The LZA Compliance Workbook

The LZA engine has been a trusted tool for quickly deploying secure multi-account AWS environments for over 4 years. It is also cost effective because you pay only for the AWS services used to operate your environment. The Universal Configuration is the first sample configuration accompanied by the LZA Compliance Workbook available on AWS Artifact. It is a first-of-its-kind resource with detailed control mappings showing how the Universal Configuration can support different industries and regions, helping you address requirements from frameworks listed below.

NAMER

NIST 800-53 Rev5 | NIST 800-171 Rev2 | CMMC Level 2 | DoD Control Correlation Identifier (CCI) | HIPAA | NERC-CIP | CCCS Medium + High (Canada)

EMEA

C5:2020 (Germany) | ENS - Medium (Spain) | BIO v2 (Netherlands) | ACN - Level 2 (Italy) | NATO D-32 | NCA Cloud Cybersecurity Controls (KSA) | NCA Essential Cybersecurity Controls (KSA) | SAMA Cyber Security Framework

APJ

ISM (Australia) | ISM (New Zealand)

Global

SOC2 | ISO-27001 Annex A (2022) | ISO-27002 | ISO-27017 | PCI-DSS v4 | CIS Critical Controls | CCM (v4.1.0) | CSA Star (CAIQ) | NIST CSF 2.0

The LZA Compliance Workbook is regularly maintained to reflect the latest Universal Configuration baseline and will include additional compliance mappings in future releases. The workbook contains detailed security configuration descriptions based on the Universal Configuration deployment files, along with control requirement mappings and implementation statements that translate its security capabilities into a compliance-friendly format. By combining AWS security best practices with global compliance expertise, the Universal Configuration delivers predictable security outcomes while also helping you meet regional and industry requirements.

Getting started

To get started with the Landing Zone Accelerator on AWS Universal Configuration, the LZA Implementation Guide walks you through the steps, use cases, and considerations when deploying LZA. You can download the LZA Compliance Workbook from AWS Artifact today and configure notifications to receive emails when future versions are released. Also on Artifact, search for ‘Landing Zone Accelerator’ to find our latest third-party opinion reports that evaluate LZA security compliance coverage for regulatory frameworks in Germany, Canada, Australia, and New Zealand.

You can view the deployment files and additional technical implementation guidance on the GitHub Universal Configuration sample and documentation page. The new CATS testing tool is also available with a customized suite of tests built specifically for the Universal Configuration security baseline. You can visit the AWS Partner Finder tool and search by solution for Landing Zone Accelerator for the latest LZA Partner offerings.

Have a question about LZA or CATS? Respond to this brief survey to get in touch with the team.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Kevin Donohue

Kevin is a Senior Security Compliance Engineer on the AWS Professional Services team, where he builds solutions and resources to help AWS customers achieve their security and compliance goals. Prior to joining the Landing Zone Accelerator team in 2024, Kevin specialized in FedRAMP compliance, beginning with AWS Security in 2019, followed by two years with the AWS Partner Network team.

Christine Screnci

Christine is a Principal Technical Product Manager at AWS, where she specializes in developing and scaling enterprise-level solutions. Christine began her tenure with AWS in 2016 working with Worldwide Public Sector customers to improve the migration and modernization journey through globally scaled solutions. She is passionate about hypothesis-driven development and experimentation to improve customer experiences with AWS technologies.

Bhavish Khatri

Bhavish is a Senior Delivery Engineer at AWS, where he builds enterprise-scale solutions to help large organizations achieve their compliance goals. Bhavish started at AWS in 2018, specializing in multi-account AWS deployments and focusing on LZA and the Universal Configuration solution. He helps organizations build secure, scalable cloud environments that align with global compliance frameworks and regulatory requirements across diverse sectors.

### [What CISA’s Agentic Attack Alert Means for Cloud Defenders](https://orca.security/resources/blog/cisa-agentic-offensive-frameworks-cloud-defenders/)
2026-12-15 · Orca Security Blog · Microsoft Security
Evidence: first-party · single source · full text

> Each critical attack path should come with a clear owner and a clear remediation, so the time from detection to closed risk is measured in hours, not sprints

On November 30, CISA confirmed what researchers have been tracking for months: AI attack tools are now part of real intrusions against US networks. The agency said it has “observed and responded to numerous incidents” involving agentic offensive frameworks, AI-driven tools that plan and run intrusions with little human help, across federal, state and critical infrastructure organizations. These attacks are no longer research demos or vendor predictions.

The speed is what should worry cloud teams. Canada’s Cyber Centre and the FBI have both described ARTEX-driven attacks that went from picking a target to holding privileged access to cloud systems in less than three hours.

That leaves one question for every cloud security team, and it’s one we ask customers all the time: if an attacker can obtain privileged access, how long does it take you to know what they could reach?

What CISA said

CISA’s alert describes agentic offensive frameworks as tools that use AI to “increase the speed and scale of intrusions relative to traditional offensive cyber campaigns.” It names five: ARTEX, Cairn, PentAGI, HexStrike and Cyber Strike AI. It says there are others.

The incidents span federal civilian agencies, state, local, tribal and territorial governments, and critical infrastructure. Other reporting in recent weeks fills in the picture:

The FBI says ARTEX “enables threat actors with minimal technical expertise to conduct complex, multi-target operations.”

Amazon reported that attackers used Cairn to discover an apparent zero-day while breaching universities in Asia.

The most important line: no new tactics

The most instructive sentence in CISA’s assessment is also the least dramatic, “AOFs do not change the tactics, techniques, and procedures (TTPs) cyber threat actors use or the vulnerabilities they target.” While the tactics are the same, they let attackers operate at greater speed and scale, increasing both the number of organizations targeted and the variety of attack paths.

That should reshape how security teams respond. An AI attack agent mostly walks the same paths human attackers have always walked:

an internet-exposed workload nobody remembers deploying

a long-lived access key sitting in an environment variable or a forgotten repository

an identity with far more permission than its job needs

a known, unpatched vulnerability on a machine that can reach sensitive data

Even when agents running on the Cairn framework found a new lock, a zero-day in a medical imaging application, they found it on a system the attacker could already reach.

The difference is that the agent tries all of them, everywhere, at once, and does not get tired. Gaps that were tolerable when exploiting them took a skilled operator days of work become fatal when a tool can chain them in an afternoon.

So the answer is to combine AI and Cloud security, ideally on the same platform. It’s about closing the gaps, faster than an agent can find them.

Posture management is the precondition

You cannot defend an asset you do not know exists, and an attack agent will find it before your next quarterly review does. Strong posture management starts with complete coverage: every account, workload, data store, identity and AI service across every cloud, including the ones nobody owns anymore.

Coverage alone is not enough. Attack agents do not care about individual findings; they care about paths. A medium-severity misconfiguration on an isolated test box is noise. The same misconfiguration on an internet-facing VM that holds a key to a production database is a breach that turns into a major problem. Posture management has to connect those dots:

Exposure: what can an attacker reach from the internet?

Identity: what can each human and non-human identity actually do?

Secrets: where are credentials stored, and what do they unlock?

Vulnerabilities: which flaws sit on assets that are both reachable and close to sensitive data?

Data: where does sensitive data live, and what can reach it?

When those signals are read together, a long list of findings becomes a short list of attack paths. That short list is what an AI attacker is looking for, so it is what defenders need to see first.

That’s the picture we want every security team to have before an attacker’s agent builds it for them.

Machine speed is the requirement

Good posture that is only checked weekly is a snapshot of a cloud that has already changed. New workloads spin up, permissions drift, a developer pastes a key into a config file. If an attacker needs under three hours, a defender who sees that change tomorrow morning has already lost the race.

Moving at machine speed means three things:

See changes as they happen. New assets and new exposures should appear in your inventory continuously.

Prioritize automatically. No human team can triage thousands of findings against a three-hour clock. Risk has to be ranked by context (reachability, privilege, data sensitivity) before a person ever looks at it.

Shorten the path to a fix. Each critical attack path should come with a clear owner and a clear remediation, so the time from detection to closed risk is measured in hours, not sprints.

AI belongs on your side of the race too. The same speed that helps attackers can help your team investigate, explain and fix risk faster. But a defender’s AI is only as good as the complete, contextual picture underneath it.

Runtime is the backstop

Runtime security watches what is actually happening in your environment as it happens: processes running on workloads, network connections, and API calls against your cloud accounts. Posture work cuts down the paths an agent can find, but it never gets them to zero, and a zero-day like the one found with Cairn won’t show up in any scan. When prevention misses, runtime is how you catch the agent at work.

Agents are easy to spot if you’re watching. They pack days of human work into minutes, and it shows up in three places:

Workloads: unexpected processes, shells spawned by web services, connections to unfamiliar hosts.

Cloud control plane: bursts of API calls, rapid permission enumeration, keys used from new locations.

AI workloads: agents calling tools, endpoints or data they have never touched before.

Runtime alerts are best when they come with posture context. Runtime tells you a suspicious process is running on a VM. Posture tells you that VM is internet-facing and two steps from customer data. Together, they tell you to start containment right away.

What to do this week

None of these steps require new tools. They require knowing your estate as well as an attack agent will.

Inventory what is exposed. List every internet-reachable asset across all cloud accounts, and confirm each one has an owner.

Hunt long-lived credentials. Find access keys in code, CI/CD variables, environment variables and third-party integrations. Rotate anything old or unused.

Require MFA wherever a person signs in. Attack agents guess passwords at machine speed, and MFA makes a correct guess worthless on its own. Start with cloud consoles, SSO, VPN and admin access, and use phishing-resistant methods where you can.

Cut standing privilege including third party apps. Look for identities, especially service accounts and AI agents, with admin or wildcard permissions they do not use. Review which third-party apps and integrations have access to your cloud and SaaS accounts and what they can do. Remove any that nobody owns.

Map paths to your crown jewels. For your most sensitive data stores, ask what can reach them and through how many steps.

Patch by reachability, not by score. Fix exploitable vulnerabilities on exposed assets near sensitive data first, whatever their CVSS number.

Alert on runtime and noise. For now, attack agents are loud. Make sure the detections you already have flag bursts of failed logins, rapid permission enumeration and scanner-like traffic. Decide in advance which alerts start containment, because there won’t be time to decide during an incident.

Time your response. Measure how long it takes from a risky change appearing in your cloud to someone knowing about it. Compare that number to three hours.

Where Orca fits into all of this

That checklist is hard to run by hand across hundreds of accounts, and harder to keep current. It’s the work we built the Orca Cloud Security Platform to do continuously.

Coverage that starts working in hours. Orca’s SideScanning technology reads workloads from the cloud provider’s side, so we see every asset, including the forgotten ones, without deploying anything to them. The Orca Sensor and Cloud Detection and Response (CDR) add runtime detection across workloads and cloud logs, and every alert shows the asset’s exposure and its path to sensitive data. Together, they give you both what could happen and what is happening, in one view.

Attack paths, not alert lists. Orca combines exposure, identity, secrets, vulnerability and data context to show which findings chain into a real path to your crown jewels.

Code, cloud and AI in one place. One platform covers the code that builds your cloud, the cloud itself, and the AI services and agents running in it, including the permissions they hold.

AI working for defenders. Orca’s AI Agent Red Pod attacks and validates your infrastructure continuously to identify weak spots. The Blue and Green Pods help your team investigate and remediate risk at the pace these attacks demand.

The time to act is now

For years, cloud security teams have been told attackers are getting faster. CISA’s advisory and the reports on Agentic Offensive Frameworks show the pace has changed. Attack agents are not inventing new ways in. They are finding the ways in that were always there, faster than any manual process can match.

The defenders who win will be the ones who see their whole estate, understand which gaps form real attack paths, and close them before an agent finds them.

Interested in learning more about the Orca Platform? Schedule a personalized 1:1 demo.

### [Kash Patel Can Thank Democrats If Congress Renews the FBI’s Warrantless Spying](https://www.wired.com/story/kash-patel-can-thank-democrats-if-congress-renews-the-fbis-warrantless-spying-powers/)
2026-12-15 · Wired Security
Evidence: press · single source · full text

> The House last voted to keep the program running for three more years in April only because 42 Democrats voted for it, making up for 22 Republicans who voted against it

The US House of Representatives is set to vote Tuesday on a bill that would renew Section 702 of the Foreign Intelligence Surveillance Act (FISA) through September 2027. The program lets federal agents read Americans’ communications without a warrant. The renewal would leave that power with FBI director Kash Patel.

Under Patel, the bureau took away the independence and the leader of the office it had created to audit its surveillance compliance. This year his agents also searched federal databases for material on a New York Times reporter after she wrote about his girlfriend.

On Monday the House Rules Committee, which sets the terms of floor debate, voted 6-5 against allowing a floor vote on an amendment requiring a warrant to access Americans’ communications. Most of the bill’s new checks on the FBI’s searches would instead be carried out by executive branch officials. Patel is one of them: He would keep the records of the bureau’s most sensitive searches, such as those that identify US elected officials.

Republicans have not been able to renew the program without Democratic votes. The House last voted to keep the program running for three more years in April only because 42 Democrats voted for it, making up for 22 Republicans who voted against it. The Senate never took up that bill. One of those Democrats was Representative Jim Himes of Connecticut, the top Democrat on the House Intelligence Committee, who is expected to chair it when Democrats take control of the House in January. Last Thursday, 14 Republicans joined 210 Democrats to block a vote needed before the House could debate a three-year extension of Section 702 to the National Defense Authorization Act, the annual bill that sets Pentagon policy.

On Tuesday, leaders are trying again with the surveillance bill on its own. The House is expected to vote twice, according to a House Republican aide. First, in the afternoon, members will vote on whether to bring the bill up at all. If that passes, they will vote on the bill’s final passage this evening.

Section 702, which Congress created in 2008, allows US intelligence agencies to target foreigners abroad and collect their communications without asking a judge for a warrant. The government gets the communications from US companies that carry or store that information. A court does not sign off on each target. Each year, the Foreign Intelligence Surveillance Court approves the government’s general rules for picking targets and handling the data. When those targets talk to Americans, the Americans’ side of the calls, emails, and texts is collected too.

That material goes into government databases, where the FBI and other agencies can later search it by an American’s name, phone number, email address, or other identifier without a warrant. The fight over a warrant requirement is about those searches.

### [EU Targets IRGC Cyber Unit Over Attacks on Supermarkets and Hydro Plants](https://securityaffairs.com/205629/cyber-warfare-2/eu-targets-irgc-cyber-unit-over-attacks-on-supermarkets-and-hydro-plants.html)
2026-12-15 · Security Affairs
Evidence: press · single source · full text

> In May 2019, the Council added a sanctions framework that allows targeted restrictive measures against cyber-attacks that pose an external threat to the EU or its member states

EU sanctions three Iranians and IRGC cyber unit Shahid Kaveh over attacks on French supermarkets and hydroelectric plants.

The Council of the EU adopted restrictive measures on 14 December against three Iranian individuals and one entity. It says they’re responsible for significant cyber-attacks carried out on EU territory. It describes the move as part of sustained, tailored and coordinated EU action against cyber threat actors.

The entity is Shahid Kaveh, an offensive cyber unit run by the Electronic and Cyber Centre of Iran’s Islamic Revolutionary Guard Corps (IRGC-CEC).

“The Council is listing Shahid Kaveh, an offensive cyber unit run by the Electronic and Cyber Centre of the Islamic Revolutionary Guard Corps (IRGC-CEC) of Iran.” reads the press release published by Council of the EU. “Shahid Kaveh has conducted large-scale campaigns against industrial control systems for sabotage purposes against France and other countries.”

Industrial control systems are computers that manage physical equipment and industrial processes. A cyber attack against them can therefore have real-world consequences. Disrupting refrigeration systems in 700 supermarkets shows how an attack on industrial systems can damage goods and cause major financial losses. The Council does not link the reported fires to a specific attack, so I won’t make that connection either.

The EU also sanctioned three individuals. Hamid Reza Lashgarian heads the IRGC-CEC, while Reza Salarvand and Mahdi Lashgarian are senior officers of the Shahid Kaveh cyber unit.

“Those listed today are subject to an asset freeze, and EU citizens and companies are forbidden from making funds, financial assets or economic resources available to them.” continues the press release. “Natural persons also face a travel ban that prohibits them from entering or transiting through EU territories.”

With these listings, the EU’s horizontal cyber sanctions regime now covers 30 individuals and 13 entities. The Council has published the legal acts in the Official Journal of the European Union.

The tools behind this go back several years. The EU set up its Framework for a Joint Diplomatic Response to Malicious Cyber Activities, the “cyber diplomacy toolbox”, in June 2017. It lets the EU and its member states use all CFSP measures, including restrictive measures if necessary, to prevent, discourage, deter and respond to malicious cyber activities that target their integrity and security.

In May 2019, the Council added a sanctions framework that allows targeted restrictive measures against cyber-attacks that pose an external threat to the EU or its member states. That framework is the one the Council used on Monday.

“Today’s decision confirms EU’s and its member states’ willingness to provide a strong and sustained response to persistent malicious cyber activities targeting the EU, its member states and partners.” concludes the press release. “The EU and its member states will continue to cooperate with our international partners to promote an open, free, stable and secure cyberspace.”

Follow me on Twitter: @securityaffairs and Facebook and Mastodon

Pierluigi Paganini

(SecurityAffairs – hacking, IRGC )

### [EU Sanctions Iranian Hacking Group Over Fridge Cyber-Attacks in France and Europe](https://www.infosecurity-magazine.com/news/eu-sanctions-iranian-fridge/)
2026-12-15 · Infosecurity Magazine
Evidence: press · single source · full text

> The Council of the EU has added Iran-linked offensive cyber unit Shahid Kaveh to its sanctioned entities following the wave of cyber-attacks that targeted fridges in...

The Council of the EU has added Iran-linked offensive cyber unit Shahid Kaveh to its sanctioned entities following the wave of cyber-attacks that targeted fridges in supermarkets across France and other European countries in October and November.

Shahid Kaveh is a hacking group believed to be run within the Electronic and Cyber Centre of Iran’s Islamic Revolutionary Guard Corps (IRGC-CEC).

France specifically attributed the cyber-attacks against refrigeration controllers installed in 700 supermarkets to this group in a technical report published on November 9.

The EU announcement follows the French government's efforts to urge European partners to impose additional sanctions on Iranian individuals and entities allegedly involved in these cyber-attacks.

In November, French Foreign Minister Jean-Noël Barrot publicly attributed the attacks during a G7 ministerial meeting in Paris, describing the sabotage as unprecedented in both scale and severity while pledging to push for EU sanctions.

The EU statement announcing the sanctions also expanded the French attribution, stating that Shahid Kaveh “has conducted large-scale campaigns against industrial control systems for sabotage purposes against France and other countries.” This suggests that further investigations have brought forward evidence the group was also behind similar attacks in other European countries.

EU Also Sanctions Three Iranian Officials

Alongside this elite hacking group, the Council of the EU has also listed three Iranian individuals, Hamid Reza Lashgarian, the head of IRGC-CEC, and two leading officers of Shahid Kaveh, Reza Salarvand and Mahdi Lashgarian.

These three individuals are banned from entering or transiting through EU countries and are subject to an asset freeze. This also means that EU citizens and companies are forbidden from any sort of trading with them, including making funds, financial assets or economic resources available to them.

“Today’s decision confirms EU’s and its member states’ willingness to provide a strong and sustained response to persistent malicious cyber activities targeting the EU, its member states and partners,” said the EU Council statement.

These new listings bring the total of EU-wide cyber sanctions regime to 30 individuals and 13 entities.

### [CISA Malcolm](https://www.cisa.gov/news-events/ics-advisories/icsa-26-349-01)
2026-12-15 · CISA Advisories
Evidence: first-party · single source · full text

> View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to access unauthorized information, obtain credentials, and cause a denial-of-service...

View CSAF

Summary

Successful exploitation of these vulnerabilities could allow an attacker to access unauthorized information, obtain credentials, and cause a denial-of-service condition.

The following versions of CISA Malcolm are affected:

Malcolm <=26.09.0 (CVE-2026-140285, CVE-2026-140286, CVE-2026-140287, CVE-2026-140288, CVE-2026-140296, CVE-2026-140305, CVE-2026-140308, CVE-2026-140309, CVE-2026-140310, CVE-2026-140311)

CVSS

Vendor

Equipment

v3 8.7

CISA

Malcolm

9 Vulnerabilities

Use of Hard-coded Credentials, Missing Authentication for Critical Function, Improper Link Resolution Before File Access ('Link Following'), Improper Certificate Validation, Synchronous Access of Remote Resource without Timeout, Incorrect Permission Assignment for Critical Resource, Insufficiently Protected Credentials, Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal'), Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')

Background

Critical Infrastructure Sectors: Energy, Information Technology, Water and Wastewater Systems

Countries/Areas Deployed: Worldwide

Company Headquarters Location: United States

Vulnerabilities

Expand All +

CVE-2026-140285

With WISE enabled, ARKIME_ALLOW_WISE_GUI_CONFIG=true set, and the example PIN left unchanged, an attacker who can reach the WISE configuration interface submits WISE2019 when prompted for the configuration PIN and the change is accepted, since the PIN is publicly documented rather than operator-specific.

Read More

1 Affected Product

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-798 Use of Hard-coded Credentials

CVSS Version

Base Score

Base Severity

Vector String

3.1

7.1

HIGH

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:L

4.0

7.1

HIGH

CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:H/VA:L/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140286

An attacker who can reach an exposed Beats listener on port 5044, such as one deployed behind one of the public Kubernetes ingress examples, connects without presenting a client certificate. Because client authentication was optional, the TLS handshake completes and the attacker can submit arbitrary Beats-compatible events directly into the Logstash pipeline, or send malformed or high-volume traffic to the open port.

Read More

2 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-306 Missing Authentication for Critical Function

CVSS Version

Base Score

Base Severity

Vector String

3.1

6.5

MEDIUM

CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:L

4.0

6.9

MEDIUM

CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:L/VA:L/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140287

An authenticated SFTP user with access to Malcolm's upload service creates a symbolic link inside the upload directory pointing at a target file in the shared ingestion tree. When the root-privileged watcher processes the path, its os.path.isfile() check and subsequent os.chown() call follow the symlink, changing ownership of the link's target rather than of anything the attacker directly supplied.

Read More

3 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-59 Improper Link Resolution Before File Access ('Link Following')

CVSS Version

Base Score

Base Severity

Vector String

3.1

2.2

LOW

CVSS:3.1/AV:N/AC:H/PR:H/UI:N/S:U/C:N/I:L/A:N

4.0

2.1

LOW

CVSS:4.0/AV:N/AC:H/AT:N/PR:H/UI:N/VC:N/VI:L/VA:N/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140288

An attacker positioned to intercept or redirect traffic between Malcolm's Nginx and a remote Keycloak server (man-in-the-middle, DNS redirection, a rogue proxy, or a compromised network segment) can present a self-signed or otherwise untrusted certificate. Because verification is disabled by default in keycloak_remote mode, Nginx's Lua client accepts the connection and continues processing token introspection or refresh responses from the attacker-controlled endpoint rather than rejecting it.

Read More

4 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-295 Improper Certificate Validation

CVSS Version

Base Score

Base Severity

Vector String

3.1

6.8

MEDIUM

CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:N

4.0

7.4

HIGH

CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:A/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140296

An attacker who can reach the readiness endpoint sends concurrent requests to /mapi/ready while a monitored dependency is stalled (accepting a TCP connection but never completing its HTTP response). Each such request occupies a worker for up to the gunicorn worker timeout (30 seconds by default); repeating this at volume, against a single-sync-worker deployment, can exhaust available API workers and delay or block unrelated API requests, including health checks.

Read More

5 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-1088 Synchronous Access of Remote Resource without Timeout

CVSS Version

Base Score

Base Severity

Vector String

3.1

LOW

CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:N/I:N/A:L

4.0

2.3

LOW

CVSS:4.0/AV:N/AC:H/AT:N/PR:L/UI:N/VC:N/VI:N/VA:L/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140305

A local unprivileged user on an affected host reads the htpasswd file directly (cat /home//Malcolm/nginx/htpasswd), extracts the bcrypt hashes, and runs them through an offline password-cracking tool. No interaction with the Malcolm web service is needed, so this generates no login alerts or audit trail on the application side.

Read More

6 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-732 Incorrect Permission Assignment for Critical Resource

CVSS Version

Base Score

Base Severity

Vector String

3.1

3.3

LOW

CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N

4.0

4.8

MEDIUM

CVSS:4.0/AV:L/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140308

During a build, a local user, process, or CI job with visibility into the build workspace or process table can read GITHUB_TOKEN and MaxMind credentials either from Docker build command-line arguments (via /proc//cmdline on Linux) or from the plaintext environment.chroot files left in the ISO build workspace. In the Arkime Dockerfile variant, anyone who pulled a published Arkime image from GHCR could recover the MaxMind credentials from the image's layer history using docker history, without needing any access to the build workspace itself.

Read More

7 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-522 Insufficiently Protected Credentials

CVSS Version

Base Score

Base Severity

Vector String

3.1

5.3

MEDIUM

CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N

4.0

6.9

MEDIUM

CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140309

A local attacker pre-creates a symbolic link at a predictable path (e.g. /tmp/malcolm.answer) pointing at a target file before the root-privileged installation hook executes. When the hook writes its debconf template content via shell redirection to that path, the write follows the symlink and truncates or overwrites the link's target instead of the intended temp file.

Read More

8 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-59 Improper Link Resolution Before File Access ('Link Following')

CVSS Version

Base Score

Base Severity

Vector String

3.1

7.1

HIGH

CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:H

4.0

6.9

MEDIUM

CVSS:4.0/AV:L/AC:L/AT:N/PR:L/UI:N/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140310

An attacker supplies, or convinces an administrator to import, a Malcolm configuration file (via `--import-malcolm-config-file`) containing a `raw` dictionary whose keys include relative path traversal sequences, such as `../outside.txt`. When the installer processes the import, it decodes the associated base64 value and writes it to the traversed path rather than confining it to the intended configuration output directory.

Read More

9 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-22 Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')

CVSS Version

Base Score

Base Severity

Vector String

3.1

7.1

HIGH

CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:H

4.0

6.8

MEDIUM

CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:A/VC:N/VI:H/VA:H/SC:N/SI:N/SA:N

View CVE Details

CVE-2026-140311

An authenticated user with upload access submits an HTML file containing an inline script through FilePond’s process step and receives a transfer ID in the response. They then direct a target, such as another logged-in Malcolm user, to open a URL serving that file back, such as /server/php/?restore= or one of the static transfer-directory paths. The script executes on the Malcolm origin in the victim’s session, can call any Malcolm API endpoint the victim is authorized for, and can exfiltrate the results to an external

Read More

10 Affected Products

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

CISA Malcolm <=26.09.0

Product Status: known_affected

Remediations

Vendor fixThe vulnerabilities were patched in Malcolm Version 26.10.0

Additional Metrics

Relevant CWE: CWE-79 Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')

CVSS Version

Base Score

Base Severity

Vector String

3.1

8.7

HIGH

CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:C/C:H/I:H/A:N

4.0

9.2

CRITICAL

CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:A/VC:H/VI:H/VA:N/SC:H/SI:H/SA:N

View CVE Details

Acknowledgments

Darshan060224 reported CVE-2026-140285, CVE-2026-140286, CVE-2026-140287, CVE-2026-140288, CVE-2026-140296, CVE-2026-140305, CVE-2026-140308 and CVE-2026-140309 to CISA

Sithum Shihara reported CVE-2026-140310 to CISA

Pavan Nallamothu reported CVE-2026-140311 to CISA

Recommended Practices

CISA recommends users take defensive measures to minimize the risk of exploitation of these vulnerabilities.

Minimize network exposure for all control system devices and/or systems, ensuring they are not accessible from the internet.

Locate control system networks and remote devices behind firewalls and isolating them from business networks.

When remote access is required, use more secure methods, such as Virtual Private Networks (VPNs), recognizing VPNs may have vulnerabilities and should be updated to the most current version available. Also recognize VPN is only as secure as the connected devices.

CISA reminds organizations to perform proper impact analysis and risk assessment prior to deploying defensive measures.

CISA also provides a section for control systems security recommended practices on the ICS webpage on cisa.gov/ics. Several CISA products detailing cyber defense best practices are available for reading and download, including Improving Industrial Control Systems Cybersecurity with Defense-in-Depth Strategies.

CISA encourages organizations to implement recommended cybersecurity strategies for proactive defense of ICS assets.

Additional mitigation guidance and recommended practices are publicly available on the ICS webpage at cisa.gov/ics in the technical information paper, ICS-TIP-12-146-01B--Targeted Cyber Intrusion Detection and Mitigation Strategies.

Organizations observing suspected malicious activity should follow established internal procedures and report findings to CISA for tracking and correlation against other incidents.

CISA also recommends users take the following measures to protect themselves from social engineering attacks:

Do not click web links or open attachments in unsolicited email messages.

Refer to Recognizing and Avoiding Email Scams for more information on avoiding email scams.

Refer to Avoiding Social Engineering and Phishing Attacks for more information on social engineering attacks.

No known public exploitation specifically targeting these vulnerabilities has been reported to CISA at this time.

Revision History

Initial Release Date: 2026-12-15

### [CrowdStrike Capabilities Aligned to the CISA Logging Reference Architecture](https://www.crowdstrike.com/en-us/blog/crowdstrike-cisa-logging-reference-architecture/)
2026-12-15 · CrowdStrike Blog · CrowdStrike
Evidence: first-party · single source · full text

> Why This Is Essential for Federal Agencies The CrowdStrike 2026 Global Threat Report found the average eCrime breakout time fell to 29 minutes in 2025, and 82% of detections...

Federal agencies need timely access to security data, visibility across critical systems, and the ability to investigate and respond before threats disrupt mission operations.

CISA's Logging Reference Architecture (LRA), developed in support of OMB Memorandum M-26-14, provides a framework for strengthening federal logging capabilities. It emphasizes risk-based collection, continuous event monitoring, threat hunting, investigation, response, and forensics. Agencies must document their implementation decisions through an Agency Logging Plan.

The CrowdStrike Falcon® platform provides capabilities that can help agencies implement key elements of this architecture. By combining endpoint, identity, cloud, SaaS, and third-party security telemetry with threat intelligence, analytics, and response workflows, CrowdStrike helps federal security teams turn security data into actionable intelligence.

Capabilities That Support Federal Mission Requirements

Expand visibility across critical systems: CrowdStrike Falcon® Insight XDR, CrowdStrike Falcon® Cloud Security, CrowdStrike Falcon® Next-Gen Identity Security, and CrowdStrike Falcon® Shield provide security visibility across multiple attack surfaces. CrowdStrike Falcon® Next-Gen SIEM extends this visibility through third-party log ingestion and analysis.

Strengthen log collection and analysis: CrowdStrike Falcon® Onum supports telemetry collection, enrichment, and routing. Falcon Next-Gen SIEM brings security data together for centralized search, correlation, detection, and investigation.

Accelerate threat detection and response: CrowdStrike® Charlotte Agentic SOAR automates security workflows. CrowdStrike Falcon® Adversary OverWatch™ extends expert-led threat hunting across Falcon and supported third-party SIEM data.

Support investigative readiness: Falcon Next-Gen SIEM and CrowdStrike Falcon® Forensics help analysts search security events, investigate adversary activity, and collect forensic evidence. Agency-specific retention, export, integrity, and access-control requirements must be validated during implementation.

Why This Is Essential for Federal Agencies

The CrowdStrike 2026 Global Threat Report found the average eCrime breakout time fell to 29 minutes in 2025, and 82% of detections were malware-free as adversaries seek new more subtle and effective ways to infiltrate and navigate across environments. These findings reinforce the need to connect activity across endpoints, identities, cloud environments, and network infrastructure.

CrowdStrike helps agencies address this challenge through the unified CrowdStrike Falcon® platform, which supports continuous monitoring and investigation across multiple domains. Agencies can use these capabilities to strengthen their logging programs while retaining responsibility for their own architecture, governance, and compliance decisions.

CISA Logging Reference Architecture Capability Mapping

The following mapping identifies CrowdStrike capabilities relevant to major LRA functions. It is a preliminary capability alignment, not a certification of compliance.

LRA Capability Area

CrowdStrike Capabilities

Alignment and Validation

Asset inventory and logging coverage

CrowdStrike Falcon® Exposure Management, Falcon Insight XDR, CrowdStrike Falcon® for XIoT

Documented: Asset discovery, endpoint visibility, and exposure context Validate: Agency-wide source inventory and required log coverage

Log collection and ingestion

Falcon Next-Gen SIEM

Documented: First- and third-party security data ingestion and telemetry pipeline management Validate: Required connectors, source formats, and ingestion fidelity

Data processing and normalization

Falcon Next-Gen SIEM, Falcon Onum

Documented: Telemetry enrichment, routing, and centralized analysis Validate: Required schemas, timestamps, field preservation, and normalization rules

Continuous event monitoring

Falcon Adversary OverWatch, Falcon Next-Gen SIEM, Falcon Insight XDR, Falcon Next-Gen Identity Security, Falcon Cloud Security, Charlotte Agentic SOAR, CrowdStrike® Charlotte AI™

Documented: Security search, detection, correlation, and automated response workflows Validate: Monitoring coverage, latency, and operational readiness

Threat hunting, investigation, response, and forensics (THIRF)

Falcon Insight XDR, Falcon Adversary OverWatch, Falcon Forensics, Falcon Next-Gen SIEM, CrowdStrike Falcon® Search Retention, CrowdStrike Falcon® Data Replicator, Charlotte AI, CrowdStrike Falcon® Adversary Intelligence

Documented: Managed threat hunting, forensic collection, investigation, adversary intelligence, and response support Validate: Evidence preservation and agency investigative procedures

Cross-domain visibility

Falcon Cloud Security, Falcon Next-Gen Identity Security, Falcon Next-Gen SIEM, Falcon Adversary OverWatch

Documented: Cloud, identity, SaaS, and third-party security visibility Validate: Source-specific integrations and coverage gaps

Retention, integrity, and controlled access

Falcon Next-Gen SIEM, Falcon Search Retention, Falcon Data Replicator, CrowdStrike Falcon® Flight Control

Documented: Configurable long-term retention, searchable historical telemetry, granular role-based access controls, and policy-driven data routing Validate: Searchable and retrievable retention periods, integrity controls, role-based access, auditability, and secure export

Logging governance and maturity

Falcon Exposure Management, Falcon Next-Gen SIEM

Supporting capabilities: Asset context, monitoring, and implementation expertise Validate: Agency Logging Plan, maturity assessment, metrics, and reporting evidence

A Path to Stronger Federal Cyber Defense

To establish defensible alignment with CISA's LRA and OMB M-26-14, agencies should validate four areas before making compliance claims:

Coverage: Confirm that required systems, applications, network devices, and cloud services generate and deliver the necessary logs.

Retention and protection: Demonstrate at least six months of active searchability and one year of retrievability, subject to applicable agency requirements. Validate integrity, access, and export controls.

Operational effectiveness: Test collection fidelity, monitoring latency, detection workflows, threat hunting, investigation, and evidence retrieval.

Governance: Document ownership, implementation decisions, gaps, remediation priorities, and maturity progress in the Agency Logging Plan.

The objective is clear: Give federal defenders the visibility and intelligence they need to protect critical systems and sustain mission operations.

Compliance qualification: Product capabilities do not independently establish compliance with the CISA LRA or OMB M-26-14. Final alignment depends on agency architecture, licensing, configuration, source coverage, retention policies, and documented validation.

### [From NSA Guidance to Action: Planning Your Post-Quantum Migration with Snyk](https://snyk.io/blog/planning-your-post-quantum-migration-snyk/)
2026-12-15 · Snyk Blog · Snyk
Evidence: first-party · single source · full text

> The scan reads only this repository's own code, so list what it cannot see here: configuration files, runtime settings, certificates, TLS settings and code in unsupported languages

So… PQC, should you panic?

On 2 December, the NSA published guidance titled Immediate Actions Push Toward PQC and a press release urging organizations to accelerate their move to post-quantum cryptography (PQC), meaning algorithms designed to resist quantum attacks, and to migrate away from vulnerable ones such as RSA and elliptic curves. At the same time, a joint statement from ONCD, NSA, and CISA says there is no "immediate and widespread threat." So, should you panic, or panic even though you're told not to?

A lot is still unknown, but some is, including what sets this announcement apart from earlier quantum-computing warnings: AI. The NSA said frontier AI companies had privately shared findings about cryptography research, which were reinforced by a joint statement from major technology companies. The findings are not public, and no one has said which algorithm is affected.

That leaves a practical question for every team: Whatever the risk turns out to be, and whatever mandates follow, what should you do now? Start with an inventory, since you can’t understand the scope of a migration until you know where all your cryptography lives and these migrations can take years. Even if you don’t need to act today from a risk perspective, knowing the scope now will give you the baseline if findings eventually make the migration more urgent. This post walks through how we got here, where Snyk fits, what you can do today, and what may come next.

How we got here

The 2 December guidance did not come out of thin air. In June, Executive Order 14412 set post-quantum deadlines for federal systems and asked CISA to define the minimum elements of a cryptographic bill of materials (CBOM). Later, in November, the NSA joined CISA and Australia's ASD in publishing a document containing post-quantum questions to ask your vendors.

The December guidance differs from the November questions in who it addresses:

The November document told you what to ask your vendors.

The 2 December guidance tells you what to look for in your own systems.

Step one is an inventory: find where your organization uses cryptography. Teams are then asked to move to hybrid post-quantum key exchange where needed and to update certificates and signed software, following NIST's post-quantum standards.

The new guidance also specifies what to look for during that inventory: DSA, EdDSA, ECDH, and ECDSA on any curve other than P-384 or P-521, deprecated Diffie-Hellman groups, and pairing-based cryptography. In practice, that includes common choices such as P-256, X25519, and Ed25519.

What the guidance does not say matters as much:

It does not say the flagged algorithms are weak.

It sets no new deadline.

It does not say what the AI companies found.

It does not specify what a vulnerability (if any) means

Public commentary about any of those is currently speculation, and it is not known which of it is right. So the guidance leaves you with a clear first task and many open questions. Where does that leave a security team? That is what we aim to answer.

Knowing where your cryptography is

Within hours, security teams started asking their vendors the same things: Are we impacted? Where are we using cryptography? How can we find it? Those questions can be asked from perspectives:

As a consumer, you may depend on libraries, base images, and third-party services, and you need to know what cryptography they bring with them.

As a provider, you write code, expose endpoints, and store keys, which define the algorithms in use.

At Snyk, we provide you with the visibility you need to understand the cryptography you write, expose, store, and inherit. With this information, you can take decisive action on what you discover, proving to customers and auditors assurance that you are making progress, and reacting quickly if the findings are disclosed

Find the cryptography you write with Snyk Code

Your team could be writing code that generates RSA keys, sets up Diffie-Hellman exchanges, or picks an elliptic curve. After the guidance, the question is simple: which of those choices does the NSA name, and where are they in the code? That is the job of a new Snyk Code rule.

On 4 December, Snyk Code announced support for the Use of non-post-quantum cryptography, a rule that reports on public-key cryptography listed in the NSA guidance as migration targets. It is available to every Snyk Code customer in 21 languages, in SCM imports, pull request checks, the Snyk CLI, and IDEs. Each occurrence appears as a low-severity finding that names the algorithm.

The rule reports:

RSA and Diffie-Hellman keys below 3072 bits

Deprecated Diffie-Hellman groups

Elliptic curves other than P-384 and P-521

DSA, EdDSA, and pairing-based cryptography

The finding is classified under CWE-327 and flags cryptography that may not withstand quantum computing, recommending migration to a quantum-resistant option. In the Snyk UI and your IDE, it also links to the NSA guidance with a short summary of the rule.

Why low severity

Low severity is deliberate. A finding indicates that your code uses an algorithm that requires a migration plan. It does not say your code is vulnerable today, and it is meant to inform your planning, not block your pipeline.

If your pipelines fail due to low-severity findings, we recommend raising the severity threshold or ignoring the finding and providing a reason.

How it works, and where it stops

To find an algorithm, Snyk Code looks for a call that creates cryptography with a supported library, such as generating an RSA key, and checks the key size in that call. A key size on its own is not a finding. If a library is documented to default to a weak size, the rule can report it even when the size is not written in the code.

The rule reads your own code and flags non-post-quantum use of supported third-party libraries in it. It reports only the algorithms the NSA guidance names. It does not report RSA and Diffie-Hellman keys of 3072 bits or more, or P-384, because the guidance allows them in the interim, though they remain quantum-vulnerable until you migrate them. It does not scan the libraries themselves, and it cannot see key sizes set in configuration files or at runtime, certificate policy, TLS settings, or code in unsupported languages. A clean scan is therefore not proof your code is quantum-safe, so the inventory needs more than one source.

A finding going away does not mean the code is quantum-safe. Raising an RSA key to 3072 bits or switching to P-384 clears the finding, but both remain quantum-vulnerable until you migrate to a post-quantum algorithm. If you let an AI assistant fix these findings, review what it changed and check that the replacement is a real migration, not a parameter change or a deleted key.

Build an inventory beyond your code

Until more information becomes available, the primary goal is creating an inventory, formally known as a cryptographic bill of materials (CBOM). While Snyk focuses on developer security and development in the agentic era, it can still help you identify components beyond your own code; our earlier Snyk blog post details some of the options, including:

The cryptography you expose: Snyk API & Web

Some cryptography is only visible from the outside. Snyk API & Web flags web and API targets whose TLS does not prefer post-quantum key exchange, without requiring access to your code repository. See the "Quantum-vulnerable cryptography hides in two places" section of the earlier blog post.

The cryptography you inherit: the Agentic CBOM toolkit

Container images carry cryptography through their base images and distro packages. Snyk Labs' Agentic CBOM toolkit looks inside an image. It is an open-source experiment that analyzes the image and builds a cryptography bill of materials from the cryptography the application can reach at runtime. It works best with strong models, so treat its output as input for review. Try it on GitHub, and see "The CBOM Agentic Toolkit and the cryptography you inherit" section of the earlier blog post for a walkthrough.

How to use Snyk to build your CBOM

Use Case 1: You’re building a CBOM and already leveraging Snyk in your repos

You're building a cryptographic inventory to answer one question: are we impacted? You may already pull cloud assets from your CSPM and use an AI assistant to review code. What you still need is a view of the cryptography in your code, on your public endpoints, and inside your most critical images.

If Snyk Code already scans your repositories, the new findings appear on your next scan. In the Issues report, set Snyk Product to Snyk Code and CWE to CWE-327, then look for “Use of non-post-quantum cryptography” in the Issue column. Each finding names the algorithm and the file. For the endpoints customers and partners connect to, Snyk API & Web shows which ones don't yet prefer post-quantum key exchange, without needing your code. For a high-value service, such as payments, run the Agentic CBOM toolkit on its container image to see the cryptography it can reach.

Getting these results into your CBOM is straightforward. Export them through the REST Issues API (GET /rest/orgs/{org_id}/issues with type=code), where each Snyk Code issue carries its CWE in the classes field, so you can filter on CWE-327 and the rule name “Use of non-post-quantum cryptography”, or let your AI assistant query them directly through the Snyk MCP server.

Use Case 2: Catch new non-post-quantum cryptography in pull requests

Once you have an inventory, check only what each change adds. Snyk Code pull request checks report only the issues a pull request introduces. In pipelines, snyk-delta compares a CLI scan with your default branch. Pull request checks fail at High by default, so these low-severity findings do not block a merge. To block on them, lower the fail condition to Low. That also blocks every other low-severity finding, because a rule cannot have its own severity yet. For snyk-delta, set --severity-threshold on snyk code test.

The takeaway: Whatever the findings turn out to be, you can start now. Inventory what you have, and stop adding to it.

What may come next?

What happens next depends on what the AI companies find, but in either case, Snyk will be there! We expect three likely scenarios:

A new weakness in the math of elliptic curves or RSA: There would likely be few to no CVEs, and they wouldn't be tied to a specific library. The remediation could vary.

The weakness is tied to a specific library: There could be a burst of fixes, advisories, and CVEs for open-source libraries with flawed implementations, and the fix would be to update to a newer version.

The weakness is in parameters or settings: There may be non-vulnerability reports about insecure defaults that aren't tied to a package version. The fix will be a configuration change, not a version update.

Snyk will cover those in the dependencies and images you consume.

Snyk Open Source: your dependencies

If your application depends on crypto libraries, expect one of two shapes, and the first is already visible:

Real vulnerabilities in crypto libraries. The Snyk Security Database already lists cryptography-related vulnerabilities that were published for node-forge, pion/dtls, and curve25519-dalek. Each affects specific versions of a library, and fixed versions exist for node-forge, curve25519-dalek, and the current pion/dtls v3 line, so teams on older versions need to upgrade to get them. If the AI companies' findings turn out to be implementation flaws, more reports like these could arrive.

Vulnerability reports about algorithm choice or defaults. If the findings are about parameters or settings, reports may say a library "supports" or "defaults to" a particular curve or size. These are hard to map to a package version, often have no fixed version, and have been disputed or withdrawn before. A report like this does not always mean your code is vulnerable, so read it before you act on it.

Important: Whether a library supports or defaults to an algorithm isn't disclosed consistently, so visibility will be based on gradual disclosure, where the algorithm may depend on how your application calls the library and how it is configured.

It may take time for such information to become public, so we recommend moving your crypto dependencies to their latest versions now, and being ready to patch them quickly once new reports are disclosed.

If the weakness is in an algorithm itself, such as a particular elliptic curve, there is no library bug to fix, and Open Source would not publish advisories. That is where the Snyk Code rule and the Agentic CBOM toolkit could help.

Snyk Container: your images

In container images, the same kinds of vulnerability reports can reach you through distro and base-image packages such as OpenSSL. Snyk Container will report affected versions once those are announced by the distro maintainer. Snyk will not publish advisories independently, as the cipher an application uses depends on its runtime, its version, and how it is configured by the distro and can differ between runtimes, and a setting can override them.

For image-level analysis today, we provide the Agentic CBOM toolkit, an open-source experiment from Snyk Labs that analyzes an image and shows the cryptography it can reach.

Don’t wait for advisories - here’s what you can do this week

Run a scan: The Snyk Code rule runs wherever Snyk Code runs: SCM imports, pull request checks, the CLI, and IDEs. For imported projects, the finding appears on your next scan. From the CLI, run snyk code test.

Check your pipelines: A job that fails on any Snyk Code finding can also fail on a low-severity finding. Set a severity threshold of medium or higher, or ignore the finding with a reason while you plan.

Sort by algorithm: Each finding names the algorithm, so you can group your migration list by RSA, elliptic curves, DSA, and EdDSA. The new rule shares CWE-327 with existing rules such as “Use of Cipher Without Integrity Protection”, so a CWE filter returns both. To list only the new findings, run snyk code test --sarif and keep the results whose rule ID ends in /NonPqcEncryption. The rule ID carries a language prefix, such as javascript/NonPqcEncryption. To see the rule on sample code, scan the demo repository snyk-code-pqc-cwe327-demo.

Start with what is hardest to change: The NSA guidance singles out long-lived data, firmware signing, hardware roots of trust, and keys in HSMs, because they may not be updatable later.

Look inside your images: Point the Agentic CBOM toolkit at a container image to see the cryptography it can reach. It is an open-source experiment from Snyk Labs, so treat its output as input for review.

Check what you expose: Snyk API & Web flags web and API targets whose TLS does not prefer post-quantum key exchange, without needing access to your code.

Fill in what's left: Steps 1–6 cover your code, your images, and the endpoints you expose. To complete your inventory, add keys and certificates from your HSMs, key stores, and certificate management tools. Review server configuration files and binaries that ship without source. RSA and Diffie-Hellman at 3072 bits or more, and P-384, aren't flagged because the NSA allows them for now, but they're still quantum-vulnerable, so keep them on your migration plan.

What we’ll do

Snyk takes post-quantum readiness seriously and is exploring additional ways to help you identify and plan for post-quantum migration across your code, dependencies, and containers.

This post describes what is available today and what is under evaluation. It is not a complete list of what Snyk is exploring, and it does not commit to specific capabilities or dates. The picture will change as the AI companies' findings become public, and additional updates will be posted when they do.

Inventory now, migration next

Start with the inventory. List the non-post-quantum cryptography in your code, decide per key what a migration would take, and stop new instances arriving through pull requests. That list is your baseline if the risk turns out to be more urgent.

The Snyk Code rule “Use of non-post-quantum cryptography” is available today to every Snyk Code customer, in SCM imports, pull request checks, the Snyk CLI and IDEs. Or hand it to your agent:

You are helping me inventory quantum-vulnerable cryptography in this repository. Do not change any code or settings, do not open key or certificate files, and do not print the values of any keys, tokens or credentials you find. Run snyk code test --sarif (https://docs.snyk.io/developer-tools/snyk-cli/commands/code-test) and save the output in a temporary folder outside this repository. Exit code 1 means findings. If the Snyk CLI is missing or not authenticated, stop and tell me. Keep only results whose ruleId ends in /NonPqcEncryption. Trust the scan over any README or comment that lists findings. If none remain, say so and stop. Give me a table with one row per finding: algorithm (RSA, elliptic curve, Diffie-Hellman, DSA, EdDSA or other), file and line, role (key exchange, encryption, signature or unknown) with its callers in this repository, and whether it is reachable. Code with no call path from an entry point in this repository is dead, and a function registered in a dispatch table or handler map counts as reachable. Write "unknown" where you cannot tell. For each finding, recommend a post-quantum option and name its NIST standard: ML-KEM (FIPS 203) for key exchange and encryption, ML-DSA (FIPS 204) or SLH-DSA (FIPS 205) for signatures. If the role is unknown, give the option for each possible role. Check the documentation of the crypto libraries this repository already uses first and cite its URL when you name a library; otherwise write "library support not verified". A larger key size or a different curve clears the finding and leaves the key quantum-vulnerable, so do not propose either. List key exchange first, then signatures, then unknown roles. The scan reads only this repository's own code, so list what it cannot see here: configuration files, runtime settings, certificates, TLS settings and code in unsupported languages. Say so if there are none. Stop and wait for my decision.

SNYK LABS EXPERIMENT

Agentic CBOM toolkit on GitHub

Point the Agentic CBOM toolkit at one of your container images to see the reachable crypto tree, then run a compromise drill to find which paths need a config change and which need an upgrade.

Try the Agentic CBOM toolkit on GitHub

### [White House memo NSPM-19 urges fed agencies to use SI to inventory assets: Learn about the requirements, deadlines, and how Tenable can help](https://www.tenable.com/blog/nspm-19-federal-cybersecurity-requirements-deadlines-tenable-one-exposure-management)
2026-12-14 · Tenable Blog · Tenable
Evidence: first-party · single source · full text

> Go deeper with credentialed scanning, use Vulnerability Priority Rating (VPR) to forecast which vulnerabilities are most likely to be exploited, and use CISA’s Known Exploited...

The White House has given federal civilian agencies until Jan. 10 to inventory internet-facing IT and OT systems. Find out how Tenable One can help federal civilian agencies comply with NSPM-19’s deadlines.

Key takeaways

NSPM-19 directs federal civilian agencies to use super intelligence (SI), the federal government’s term for AI, to inventory, assess, and reduce exposure across internet-facing IT and operational technology (OT) systems.

Agencies must name an Action Officer by Dec. 26 and build a dynamically maintained inventory of internet-facing systems by Jan. 10.

The inventory drives all other NSPM-19 requirements, including risk assessments, remediation, removal of unnecessary internet exposure, and the retirement of end-of-life systems.

Tenable One is designed to give agencies the continuous visibility and risk-based prioritization the memo calls for across IT, OT, cloud, and classified or air-gapped environments.

On Dec. 11, 2026, President Trump signed National Security Presidential Memorandum 19 (NSPM-19), “Strengthening American Cybersecurity in the Era of Super Intelligence.” The memorandum builds on Executive Order 14409, which was published in June 2026 and directed the Cybersecurity and Infrastructure Security Agency (CISA) to expand SI-enabled cyber defense and stand up an SI cybersecurity clearinghouse. EO 14409 set the direction, and NSPM-19 adds dates for some of the federal actions behind it, from a 30-day inventory of internet-facing systems to retiring end-of-life systems within 12 months.

The core message is that aging federal systems are increasingly vulnerable, and agencies need to know which ones are exposed to the internet to comprehensively reduce risk. That makes asset visibility the first requirement, and the one on which all subsequent ones depend.

At a high level, NSPM-19 asks federal civilian agencies to do three things: find every internet-facing IT and OT system, assess the risk of each one, and reduce exposure by fixing what they can, removing unnecessary internet exposure, and retiring end-of-life systems.

How Tenable maps to NSPM-19 requirements

NSPM-19 asks agencies to find what assets are exposed, assess the risk, and act on a fixed schedule. That is the type of work the Tenable One Exposure Management Platform has been designed to do: unify visibility across IT, OT, and cloud, then prioritize the most critical exposures. Here is how Tenable capabilities map to the memo’s requirements.

NSPM-19 requirement

Tenable capabilities

Section 2(a)(i), 30 days (Jan. 10, 2027): Inventory internet-facing IT and OT systems, using automated discovery.

Map internet-facing assets, including ones an agency may not know it has, and discover IT, OT, and cloud assets through network-based and agent-based scanning, all in the Tenable One platform.

Section 2(a)(v), 60 days (Feb. 9, 2027): Identify high-impact systems within the inventory.

Add mission context with Asset Criticality Rating (ACR) in Tenable One so agencies can rank assets and focus on high-impact systems.

Sections 2(a)(vi) and 2(a)(vii), 60 days (Feb. 9, 2027): Assess high-impact systems, run deeper scans, and rank findings by risk in context.

Go deeper with credentialed scanning, use Vulnerability Priority Rating (VPR) to forecast which vulnerabilities are most likely to be exploited, and use CISA’s Known Exploited Vulnerabilities (KEV) catalog to inform prioritization, all in Tenable One.

Section 2(a)(ii), 90 days (March 11, 2027): Assess every inventoried system, remediate or document controls, and remove internet exposure that is not operationally necessary.

Use attack surface management and SI-driven attack path analysis in Tenable One to show how an attacker could chain exposures to reach critical systems, so agencies can remove unnecessary internet exposure where it matters most. Rank what to fix first with VPR and ACR, and automate multi-step remediation workflows with Tenable Hexa AI, the agentic engine of Tenable One.

Section 2(a)(viii), 180 days (June 9, 2027): Extend vulnerability analysis to non-high-impact systems.

Extend the analysis beyond high-impact systems with continuous scanning across IT, OT, and cloud in Tenable One.

Section 2(a)(iii), 12 months (Dec. 11, 2027): Remove or replace outdated and end-of-life systems.

Identify unsupported software and operating systems in Tenable One, with exposure and risk context to help agencies sequence replacements.

Sections 2(a)(iv) and 2(a)(ix): Deliver written summaries of coverage, gaps, findings, and corrective actions.

Track scan coverage, remediation status, and assets with active known exploited vulnerabilities in dashboards and reports, including a BOD 26-04 dashboard.

Section 2(b): Protect inventories and assessments as controlled unclassified or classified information.

Run assessments inside classified and air-gapped boundaries, keep assessment data inside the agency’s own environment with on-premises management, and assess cloud environments at higher impact levels, with Tenable One Cloud Exposure available at FedRAMP High and IL5.

Section 3(d), 90 days (March 11, 2027): Plan to replace or secure through a zero trust architecture the systems that patching can’t protect.

Using Tenable One, identify unsupported and unpatchable systems and add risk context, so agencies can decide which to replace and which to contain.

Section 2: Use SI models and SI-enabled tools.

Inventory SI tools and libraries and apply usage policies in Tenable One as agencies adopt SI, and automate remediation workflows with Tenable Hexa AI, the agentic engine of Tenable One.

Together, these capabilities bring discovery, risk assessment, prioritization, and reporting into one exposure management workflow on Tenable One.

Why Tenable for NSPM-19: One exposure view, deployed where agencies need it

Here are three Tenable One capabilities that can help agencies the most in complying with NSPM-19’s IT, OT and SI requirements:

Tenable One brings visibility across IT, OT, and cloud in one exposure management platform, so agencies can inventory and assess these systems, including OT, from one platform. For OT, that includes active and passive discovery and IT-to-OT attack paths.

Using attack surface management and SI-driven attack path analysis, Tenable One shows how an attacker could chain exposures to reach critical systems, so agencies can focus on the most critical exposures.

Tenable Hexa AI, the agentic engine of Tenable One, is an SI-enabled tool that automates multi-step remediation workflows, helping agencies operationalize NSPM-19 and BOD 26-04 at agency-wide scale.

For agencies with high-impact requirements, Tenable One Cloud Exposure and Tenable Enclave Security are authorized at FedRAMP High and IL5, and Tenable Enclave Security supports air-gapped environments.

NSPM-19 requirements and deadlines

From the Dec. 11, 2026, signing date of NSPM-19, federal civilian agencies have 15 days to name an Action Officer and 30 days to inventory internet-facing IT and OT systems. The timeline below groups each requirement by due date, the last of which is on Dec. 11, 2027.

The memo applies to federal civilian agencies and excludes the military departments, and actions concerning national security systems that follow NSPM-12.

Within 15 days (Dec. 26, 2026): Name an Action Officer

Agencies with responsibilities under the memo must designate a senior Action Officer and identify that person to the National Cyber Director (NCD) and National Security Council (NSC) and Homeland Security Council (HSC) staff (Section 6(b)).

Within 30 days (Jan. 10, 2027): Inventory internet-facing systems

Each federal civilian agency must identify and create a dynamically maintained inventory of internet-facing IT and OT systems, using automated discovery where appropriate (Section 2(a)(i)). The memo does not define “dynamically maintained,” but paired with its call for automated discovery, it points to an inventory that stays current as systems change, not a one-time list.

The Assistant to the President for National Security Affairs must lead an interagency process to develop proposals for improving federal cyber incident reporting, reviewing Presidential Policy Directive 41, and updating the incident and vulnerability response playbooks for SI-enabled threats (Section 4).

Within 60 days (Feb. 9, 2027): Identify and assess high-impact systems

Agencies must identify high-impact systems within the inventory, using the definition tied to Federal Information Processing Standards Publication 200 (Section 2(a)(v)). Federal Information Processing Standards Publication 199 defines the impact levels.

Agencies must set the parameters for deeper vulnerability scans and artifact analysis of high-impact systems, then validate and rank findings by the risk they pose in the context of each system (Section 2(a)(vii)).

Within 60 days of creating the high-impact system inventory, agencies must assess the risk of each high-impact system, remediate where operationally feasible, and implement and document controls where it is not (Section 2(a)(vi)).

The NCD reports to the President on voluntary collaboration with leading U.S. SI and cybersecurity companies to strengthen critical infrastructure cybersecurity (Section 3(a)).

CISA, with the NCD and the Department of Energy, must launch an outreach campaign encouraging critical infrastructure owners and operators to use secure SI test environments to validate fixes before deploying them to operational systems (Section 3(b)).

The Homeland Security Advisor must review federal funding programs and, as appropriate, conditions funding on minimum, risk-based cybersecurity practices (Section 3(c)).

Agencies with regulatory authority must establish or update policies that give the organizations they oversee short, defined periods to fix eligible cybersecurity deficiencies, with conditional relief from civil penalties for those that promptly disclose and correct them (Section 5(b)).

Within 90 days (March 11, 2027): Assess risk and reduce exposure

Agencies must complete a comprehensive risk assessment of each system in the inventory. On a risk-prioritized timeline, they must remediate vulnerabilities where feasible, implement and document controls where timely remediation is not feasible, and remove internet exposure that is not operationally necessary (Section 2(a)(ii)).

The Homeland Security Advisor must deliver a prioritized plan for replacing or securing through a zero trust architecture the IT and OT systems that cannot be adequately secured through patching or other practicable mitigations. The plan covers replacement costs, funding options, and legislative principles (Section 3(d)).

Within 180 days (June 9, 2027): Extend analysis to all other systems

Agencies must complete the extended vulnerability analysis of non-high-impact systems under a risk-prioritized plan (Section 2(a)(viii)).

Within 12 months (Dec. 11, 2027): Retire end-of-life systems

By now, agencies must have removed or replaced outdated and end-of-life systems as quickly as practicable, subject to the availability of appropriations (Section 2(a)(iii)).

Immediate and ongoing: Reporting and information sharing

Agencies must deliver written summaries to the NCD and NSC and HSC staff covering inventory coverage and gaps, risk-assessment results, validated vulnerabilities, and completed or planned corrective actions (Sections 2(a)(iv) and 2(a)(ix)).

Inventories and assessments must be handled according to their sensitivity, including as controlled unclassified or classified information where appropriate (Section 2(b)).

The Attorney General and relevant agencies must immediately review policies and use enforcement discretion, where lawful and practicable, to limit regulatory consequences for good-faith voluntary reporting of vulnerabilities and incidents (Section 5(a)).

How NSPM-19, BOD 26-04, and zero trust work together

NSPM-19 and CISA’s Binding Operational Directive (BOD) 26-04, “Prioritizing Security Updates Based on Risk,” work as a pair. BOD 26-04, issued June 10, 2026, replaces BOD 19-02 and BOD 22-01 with a risk-based model that assigns remediation timelines as short as three days for the most dangerous vulnerabilities. NSPM-19 requires that agencies conduct the inventory and risk assessment that make those timelines workable. Agencies also faced a Dec. 7 BOD 26-04 deadline to continuously tag publicly exposed assets, so many already have a head start on the NSPM-19 inventory.

Here is how the three pieces connect:

Public exposure. Of the four variables in BOD 26-04, the one agencies must determine themselves is whether a vulnerable asset is reachable from outside the agency network. NSPM-19’s inventory of internet-facing systems answers that question for every covered system.

Remediation. BOD 26-04 tells agencies how fast to fix a vulnerability. NSPM-19 tells them to remove internet exposure that is not operationally necessary, which can change how urgently a vulnerability must be fixed.

Zero trust. NSPM-19’s Section 3(d) asks for a plan to replace or secure systems that patching cannot protect through a zero trust architecture. Agencies can’t build that plan without knowing which systems fall into that group. They can find out by conducting the risk assessments NSPM-19 mandates in Sections 2(a)(ii) and 2(a)(vi).

This is the resulting sequence: Agencies must see every internet-facing system, assess its risk, fix or contain what they can, and plan to replace or isolate what they can’t. For details on the tiers, the deadlines, and how Tenable maps to each requirement, read our BOD 26-04 compliance playbook blog for federal agencies.

Start your NSPM-19 inventory with internet-facing assets

NSPM-19 reiterates the foundational principle that security starts with asset visibility. Agencies that already run continuous discovery, risk-based prioritization, and validated reporting are more likely to meet the first deadlines with the least disruption, and will likely be best positioned for the zero trust plan and end-of-life retirements that follow. Expect further direction from the NCD, CISA, and OMB after the 15-day and 30-day deadlines pass.

To see how Tenable supports federal civilian agencies, visit our page “Exposure Management for federal government agencies”.

Learn more

Tenable resources:

Exposure Management for federal government agencies

Tenable One Exposure Management Platform

Tenable One Attack Surface Management

Tenable One Vulnerability Management

Tenable One OT Exposure

Start with exposure: a BOD 26-04 compliance playbook for federal agencies

Operationalize CISA BOD 26-04 with Tenable One Exposure Management

Government resources:

NSPM-19, “Strengthening American Cybersecurity in the Era of Super Intelligence” (Dec. 11, 2026)

Executive Order 14409, “Promoting Advanced Artificial Intelligence Innovation and Security” (June 2, 2026)

NSPM-12 (June 12, 2026)

CISA BOD 26-04, “Prioritizing Security Updates Based on Risk”

CISA Known Exploited Vulnerabilities Catalog

### [A Child Safety Bill Would Make Using Encryption a Liability for Companies](https://www.wired.com/story/a-child-safety-bill-would-make-using-encryption-a-liability-for-companies/)
2026-12-14 · Wired Security
Evidence: press · single source · full text

> The legislation targets child sexual abuse material (CSAM), which tech companies must by law report to the National Center for Missing & Exploited Children (NCMEC), a nonprofit...

House Republicans will try again on Monday to advance a bill approving $1.14 trillion for national defense, which includes unrelated legislation that would let survivors of child sexual abuse sue tech platforms and app stores over abuse material the companies recklessly host or promote, according to text the House Rules Committee posted last week. Critics say it would also penalize companies for protecting users with strong encryption.

The measure, known as the STOP CSAM Act, would also bar companies from using Section 230, a law that shields websites from liability for what their users post, to get those suits dismissed.

The legislation targets child sexual abuse material (CSAM), which tech companies must by law report to the National Center for Missing & Exploited Children (NCMEC), a nonprofit that passes the reports to police. Victims can sue the people who exploited them, but suits against the companies whose services spread abuse material have run into Section 230, which Congress passed in 1996 so websites could moderate offensive content without being sued over whatever they missed—a risk that gave sites an incentive to avoid moderating altogether.

The STOP CSAM Act would open those companies to lawsuits. It would also require them to put more detail in their reports to NCMEC and would require the largest ones to file yearly accounts of their child safety work with the Justice Department and the Federal Trade Commission.

Under the STOP CSAM Act, survivors suing a company would not have to prove it knew the abuse material was on its service. They could sue over conduct that was “intentional, knowing, or reckless.” Each standard sets a different bar: A company acts intentionally if it means to host or spread the material, knowingly if it is aware it is doing so, and recklessly if it is aware of a serious risk that it is happening and ignores it.

Only the most deliberate conduct—intentionally hosting the material or knowingly promoting it—would also be a crime under the bill. Reckless conduct would not be a crime but could still expose a company to lawsuits. The bill does not define recklessness, so courts would decide how much a company had to know about a risk before ignoring it becomes grounds for a suit.

A survivor who wins could collect either their actual damages or $300,000, plus legal fees, and courts could add punitive damages and order a company to change how it operates. The bill sets no deadline for filing, and survivors could sue over abuse that happened before the law took effect.

### [Police Seize Over 300 Servers and Domains, €3 Million in Akira Ransomware Takedown](https://thehackernews.com/2026/12/police-seize-over-300-servers-and.html)
2026-12-14 · The Hacker News
Evidence: press · 4 sources · full text

> "We have worked closely with law enforcement on Akira since 2023, providing malware analysis, infrastructure mapping, monitoring, and forensics," Alexandru Nicola Stoica, senior...

An international law enforcement operation dubbed Dystopia has announced the takedown of infrastructure operated by Akira, a notorious ransomware group responsible for hundreds of victims globally and hundreds of millions of dollars in extorted funds.

The effort, carried out on December 9, 2026, also led to the arrest of a 25-year-old Ukrainian citizen in Romania in connection with operating a bulletproof hosting provider for the gang and other cybercrime groups. An arrest warrant for the suspect was issued by Swiss authorities, followed by the Bucharest Court of Appeal ordering his provisional arrest on December 10, 2026.

Other actions taken include the seizure of over 300 servers and domains, along with €3 million ($3.22 million) in cryptocurrency and fiat currencies. Europol said logs, cryptocurrency wallets, and communications linked to Akira’s operations have also been recovered as evidence.

Participating in the joint action were law enforcement and judicial authorities from Finland, France, Germany, Italy, Japan, the Netherlands, Poland, Romania, Sweden, Switzerland, the U.K., and the U.S., along with private-sector partners Bitdefender, Intel 471, Group-IB, and Qintel.

"Unlike many ransomware operations that function as 'software leases', and where affiliates pay for access to the criminal tool in exchange for sharing their illegal profits, 'Akira' operates in a highly structured way," Europol said.

"Members are hired, vetted, and assigned specific roles, with revenues pooled to fund infrastructure, recruitment, and profit-sharing."

Since emerging on the threat scene in March 2023, Akira has been linked to 12,000 businesses that have fallen victim to the ransomware group. Akira is estimated to have extorted €355 million ($381.5million) globally, with about €224 million ($240.7 million) in illicit proceeds since September 2025 alone.

"To generate illicit revenues, the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting vulnerabilities in the networks," Eurojust said.

"Once inside an organisation's system, the criminal actors steal and encrypt sensitive files, preventing the organisation from accessing its own data. The criminals then demand ransom payments through emails, phone calls or by pressuring employees."

Bitdefender's cybercrime unit, the DracoTeam, which provided cybersecurity consulting, resources, and guidance throughout the effort, said the takedown represents a major win for cyber defenders.

"We have worked closely with law enforcement on Akira since 2023, providing malware analysis, infrastructure mapping, monitoring, and forensics," Alexandru Nicola Stoica, senior threat researcher at Bitdefender DracoTeam, said in a statement shared with The Hacker News.

"Akira extorted hundreds of millions of dollars from organizations worldwide, including critical infrastructure. This operation shows what public and private sector collaboration can achieve against even the most prolific ransomware groups. The message to threat actors is clear: no operation is beyond the reach of a coordinated, international effort."

### [Bitdefender Supports Europol Takedown of Akira Ransomware Infrastructure](https://businessinsights.bitdefender.com/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure)
2026-12-14 · Bitdefender Business Insights · Microsoft Security
Evidence: first-party · single source · full text

> Europol announced today the results of a coordinated operation against the Akira ransomware group, and Bitdefender is named among the private partners that supported it

Europol announced today the results of a coordinated operation against the Akira ransomware group, and Bitdefender is named among the private partners that supported it. We have worked with the law enforcement team investigating Akira since 2023, analyzing the group’s malware, mapping its servers and monitoring them over time. On 9 December, the operation led to an arrest in Romania: a hosting provider for Akira and other cybercrime groups, who, according to Europol, likely built Akira’s infrastructure. Akira is a ransomware group that breaks into company networks, encrypts their data, and demands payment; the servers taken down in this operation kept those attacks running.

Europol’s Operation and Bitdefender’s Role

Europol, the European Union’s agency for law enforcement cooperation, published its announcement on 14 December 2026. It describes the 9 December action day as the first broadly coordinated action against Akira, carried out with law enforcement and judicial authorities from Finland, France, Germany, Italy, Japan, the Netherlands, Poland, Romania, Sweden, Switzerland, the United Kingdom and the United States, coordinated by Europol and Eurojust. Bitdefender, Intel 471, Group-IB and Qintel are named as the private industry partners that supported the operational actions.

Akira has been on our radar since the group was established. It has been in the top 10 ransomware groups of our monthly Bitdefender Threat Debrief ever since, most recently just a week ago, in our latest issue. Our work with investigators fell into four areas: analyzing the group’s malware, mapping the servers and services it depends on, monitoring those servers over time, and forensic work on the evidence so investigators could check our findings and use them in court.

Why the Servers Behind the Attacks Are Significant

Akira is more organized than many ransomware groups. Europol describes members who are hired, vetted, and given specific roles, with revenue pooled to pay for infrastructure and recruitment. A few suspects at the core make the strategic decisions, from choosing targets to negotiating ransoms. Technicians maintain the ransomware, a separate team handles negotiation and extortion, and a dedicated website publicly names victims. Every one of those roles runs on servers.

That is why arresting a hosting provider matters. A bulletproof hosting provider rents out servers to criminals and ignores complaints and takedown requests, so the services running on them stay online. In effect, it is the landlord for the operation. Europol says Akira’s infrastructure was rented through a public-facing front, that the man arrested likely built it, and that he also hosted other cybercrime groups. Taking him out of the picture affects more than one group.

The operation went after the servers as well as the person. Europol reports that more than 300 servers and domains were seized or disrupted, part of an infrastructure spanning hundreds of servers in 25 countries, and that more than 750 servers were imaged, giving investigators copies of what was on them. Investigators recovered logs, cryptocurrency wallets, and communications linked to Akira as evidence, and seized more than €3 million. Akira can set up new servers, but investigators already have the evidence. Germany also sent more than 1,650 notifications to victims.

The scale of what ran on those servers is large. Europol counts more than 12,000 businesses worldwide as victims and an estimated €355 million extorted since the group became active in March 2023, and notes that fewer than 20% of victims report attacks to the police. Akira’s own leak site, a public website where the group names companies that refused to pay, shows only part of that: it lists the victims the group chose to name, while law enforcement counts the victims it identified across the whole investigation.

Bitdefender Labs counts 1,749 claimed victims listed there since April 2023. Organizations in the United States account for 58.5% of the listings, and at least 247 are in Western, Northern and Southern Europe, a number that is probably higher because many entries give no country.

Manufacturing is the most common sector at 18.2% of claimed victims, with construction second at 10.2%, and both depend on systems that keep production and job sites running, so an attack on them stops work quickly.

Following one group for several years gave us a long record of how its infrastructure was built and how it changed, the kind of record that an incident response team working on a single case rarely gets. The investigation and the arrest were the work of law enforcement, and our part was analysis and evidence that investigators could verify, which matters because evidence used in a criminal case gets examined far more closely than a claim in a product brochure.

What Comes Next

Operations like this one show what ransomware investigations need. Law enforcement has the authority to seize servers and make arrests, and private researchers can follow a group’s malware and infrastructure for years, often with a view that no single agency has. Europol describes a pilot programme, the Cyber Intelligence Exchange Programme, that brings private-sector cybersecurity experts and law enforcement analysts together, and it was used to share threat intelligence in this case. Neither side can do the other’s part, and the Akira results came from both working together.

We will keep sharing what Bitdefender Labs learns with investigators and with the wider security community, and we will keep working with law enforcement on the groups that follow Akira. The full details of the operation are in Europol’s announcement.

### [Global Law Enforcement Operation Targets Akira Ransomware Gang](https://www.infosecurity-magazine.com/news/law-enforcement-operation-akira/)
2026-12-14 · Infosecurity Magazine
Evidence: press · 2 sources · full text

> Commenting on the action, Alexandru Nicola Stoica, senior threat researcher at Bitdefender DracoTeam, revealed that the company has worked closely with law enforcement on Akira...

Notorious ransomware group Akira has been targeted by a global law enforcement operation, resulting in the arrest of a suspected service provider to the group and technical infrastructure being dismantled.

Details of the action were published by Europol on December 14, which it said resulted in the disruption and seizure of over 300 servers used for hosting Akira’s operations and seizure of over €3m ($3.2m) in crypto and fiat currencies.

The arrested individual, based in Romania, is suspected of providing bulletproof hosting services for Akira and other cybercrime groups.

Europol revealed that law enforcement used cryptocurrency tracing to discover that much of Akira’s infrastructure is rented via a public-facing front that helped the group’s backend operations.

“Evidence suggests the same individual, arrested in Romania, likely built this infrastructure. Operational action targeted the active infrastructure spanning over hundreds of servers in 25 countries worldwide,” the agency said.

The operation also enabled 1650 victim notifications to be sent by Germany and over 600 abuse notifications.

Logs, cryptocurrency wallets and communications linked to Akira’s operations were recovered as evidence.

The operation, which took place on December 9, resulted from investigations between law enforcement and judicial authorities from Finland, France, Germany, Italy, Japan, the Netherlands, Poland, Romania, Sweden, Switzerland, the UK, and the USA, coordinated by Europol and Eurojust.

The investigation and subsequent operation also leveraged threat intelligence insights from private cybersecurity companies Bitdefender, Intel 471, Group-IB and Qintel.

Commenting on the action, Alexandru Nicola Stoica, senior threat researcher at Bitdefender DracoTeam, revealed that the company has worked closely with law enforcement on Akira since 2023, providing malware analysis, infrastructure mapping, monitoring and forensics.

“This operation shows what public and private sector collaboration can achieve against even the most prolific ransomware groups. The message to threat actors is clear: no operation is beyond the reach of a coordinated, international effort,” he said.

Read now: Trump Authorizes Private Sector Participation in Offensive Cyber Operations

Akira Attacks Result in Huge Financial Damage

Akira was first observed in March 2023 and has been a prolific operator in the ransomware space since that time.

Europol said the ransomware-as-a-service (RaaS) operator has extorted around €355m ($381.4m) globally, gaining around €224m ($240.5m) in ransom proceeds since September 2025.

An international cybersecurity advisory published in November 2025 highlighted how Akira ransomware operators demonstrated a significant evolution in their tactics by encrypting Nutanix AHV virtual machine disk files for the first time in June 2025.

This marked a departure from the group’s previous focus on VMware ESXi and Hyper-V environments.

Halycon research published in April 2026 observed that Akira was able to complete an entire attack lifecycle in under four hours, and in some cases less than one hour without detection. The firm noted that the group’s combination of rapid compromise capabilities, disciplined operational tempo, and investment in reliable decryption infrastructure sets it apart from many ransomware operators.

Europol also highlighted the extreme financial toll imposed on Akira victims beyond ransom payments, with several billion dollars in damages incurred by companies and collateral harm to clients, employees and partners due to data leaks.

It said law enforcement has identified over 12,000 businesses worldwide who have fallen victim to Akira, although the true figure is likely to be much higher.

“Despite fewer than 20% of victims reporting attacks to police, while often omitting ransom details, evidence shows Akira’s operations have inflicted severe economic and societal damage,” the Europol wrote.

Akira is known to operate in a highly structured way. Europol noted that members are hired, vetted and assigned specific roles, with revenues pooled to fund infrastructure, recruitment and profit-sharing.

Akira Continues to Claim New Victims

Despite the law enforcement operation, Akira has continued to list new ransomware victims on its data leak site in recent days.

Threat intelligence platform FalconFeeds reported on X that the actor had posted the Port of Greater Baton Rouge, a US-based maritime transportation organization, on December 10.

The firm also revealed the group had added two other US-based victims to its data leak site on December 12: Fallon County Federal Credit Union and Bob Rogers Travel.

### [Merge pull request #315 from cloudflare/docs/cf-1-0-guidance](https://github.com/cloudflare/skills/commit/26a7b484ceb2a820a38febe110d190e8cefc7913)
2026-12-14 · Cloudflare skills (commits/main) · Cloudflare
Evidence: first-party · single source · full text

> Run `cf migrate` only with the user's approval

- **Existing project with `wrangler.jsonc`, `wrangler.json`, or `wrangler.toml` (and no `cloudflare.config.ts`):** advise the user to attempt migrating to `cf` 1.0 with `cf migrate` for a better experience — typed `cloudflare.config.ts` with inferred binding types, one CLI for the entire Cloudflare platform, Vite + Rolldown builds (while keeping Wrangler's `esbuild` bundler if the project does not use Vite), and Build Output v1 (`--prebuilt`) for faster CI. Run `cf migrate` only with the user's approval. Until migrated, keep Wrangler for `dev`, `build`, and `deploy` (`cf init .`, `cf dev`, `cf build`, and `cf deploy` stop without modifying files in non-interactive sessions when an unmigrated Wrangler configuration file is present); `cf` resource commands (DNS, zones, storage) work alongside Wrangler.

### [International Law Enforcement Dismantles Kazu Ransomware Operation](https://www.infosecurity-magazine.com/news/law-enforcement-dismantles-kazu/)
2026-12-14 · Infosecurity Magazine
Evidence: press · single source · full text

> Together, they took down infrastructure and digital evidence linked to the ransomware group, including an internet domain and servers allegedly used to attack critical US...

Law enforcement agencies across multiple countries have taken down the Kazu ransomware group in an effort that saw the arrest of a Moroccan national.

In a statement published on December 12, the New Zealand Police said the individual is suspected to be the operator of a cyber-attack that targeted New Zealand health portal Manage My Health in December 2025.

The attack affected approximately 100,000 current and former patients across the country and led to the alleged theft of sensitive personal and health information.

Investigators alleged the suspect is linked to Kazu, a ransomware group that claimed the Manage My Health attack and is believed to be behind at least between 20 and 42 attacks worldwide over the past 12 months, many of which targeted healthcare organizations.

Kazu demanded a ransom of close to $46,000 for the Manage My Health attack, while demands in its other attacks ranged from approximately $30,600 to $383,400.

International Effort Takes Down Kazu’s Ransomware Infrastructure

Following its domestic investigation, New Zealand Police later expanded the effort into a multi-agency international operation, involving law enforcement agencies in Australia, Morocco and the US.

Together, they took down infrastructure and digital evidence linked to the ransomware group, including an internet domain and servers allegedly used to attack critical US infrastructure.

New Zealand Police claimed that the arrest and the infrastructure takedown “has dealt a significant blow to the group's operations and significantly disrupted its ability to continue offending.”

The alleged offender is now under the supervision of the competent public prosecutor's office in Morocco and investigations are ongoing to identify any additional individuals involved in the offending.

Image credits: Seita / Casimiro PT / Shutterstock.com

Read now: New Zealand Orders Review of Manage My Health Breach Affecting 100,000+ Patients

### [International Police Take Down Chaos Ransomware, Arrest 4](https://www.darkreading.com/threat-intelligence/police-take-down-chaos-ransomware-arrest-4)
2026-12-11 · Dark Reading
Evidence: press · single source · no text

### [To the Point - FASB proposes guidance on transfers and lending of digital assets](https://news.google.com/rss/articles/CBMixwFBVV95cUxNTGRfTVNDd1h2UmxCQVZOanEyNmd4WlVwcHBuN0E5Q1dYLU5reTk4Z1pvQVpFWmJMbFdCRGpZbXhTaEp6QkJ4UDE3NEVZMjhIT3k2bG5LUDBwN3ZxRC1vREZCUmlIajdxUlJZaHRRZERSUXc4OWNoZDZkaHMyeWlucFQyRElyMTJLczE3VUI3T2ZIUHZzZThTUXkyZURqa2ZsR2JuaWpiUnpvNEhuXzQzRkpZd2YzWTNHaVZmNFE2eDBHUzZhMmhj?oc=5)
2026-12-11 · Google News: EY · EY
Evidence: aggregator · aggregator only · no text

### [ShinyHunters FBI data raid affected 100,000+ people, congressman reveals](https://www.theregister.com/security/2026/12/11/shinyhunters-fbi-data-raid-affected-100000-people-congressman-reveals/5316143)
2026-12-11 · The Register Security
Evidence: press · single source · full text

> Describing the breach as "the result of extreme negligence," Raskin said ShinyHunters exploited a critical Oracle vulnerability the FBI left unpatched for more than two months,...

ShinyHunters’ September cyberattack on the FBI compromised the data of "at least 100,000 people," and the number is expected to be "significantly higher," according to information provided to congress and revealed by a congressman. The revelation came via a letter [PDF] sent by House Judiciary Committee ranking member Jamie Raskin to Kash Patel on Thursday, which admonished the FBI director for a series of recent cybersecurity disasters. Raskin called the ShinyHunters attack "a massive, embarrassing, and entirely avoidable security failure." The breach is believed to have exposed personnel records of current and former FBI, as well as other law enforcement officers nationwide. In case you missed the story in September, or have been buried under the deluge of cybersecurity news that has emerged since then: Prolific cybercrime group ShinyHunters breached FBI records via its recruitment portal, FBIJobs.gov. At the time, the crooks claimed to have stolen between 2-3 TB of data, and in a break from their usual playbook, said the attack was not financially motivated. In an interview with The Register, the group said the attack was part of a PR drive to refute claims the FBI made about it in a May Flash Alert following its attack on Instructure’s Canvas platform. The September attack also compromised security clearance investigation files on US judges and White House staffers, which Raskin warned foreign adversaries could use to identify each person's pressure points. "It is hard to overstate the damage this hack has wrought to national security and public safety," Raskin wrote. "Part of the purpose of security clearance investigations is for the FBI to identify any secrets, vulnerabilities, or compromising information that adversaries or bad actors could use to coerce or pressure someone into disclosing classified information or violating security rules. "In this case, the FBI collected this information on some of our country’s highest-level government officials, then allowed those records to be stolen by professional blackmailers." The democrat politician also tore into Patel for the FBI’s failure to patch the vulnerability that opened the door to ShinyHunters’ intrusion. Describing the breach as "the result of extreme negligence," Raskin said ShinyHunters exploited a critical Oracle vulnerability the FBI left unpatched for more than two months, despite CISA saying in June that federal agencies must patch it within three days. The vulnerability in question is thought to be CVE-2026-35273, a remote code execution flaw in Oracle PeopleSoft that ShinyHunters claimed to have used in attacks on more than 100 organizations. The FBI and its contractor took down its recruitment portal, Raskin said, but restored it a month later on a different version of PeopleSoft that "inexplicably" still lacked Oracle's fix for CVE-2026-35273. "As a result, this security gap stayed open for more than two months and was closed only after the FBI discovered it had been hacked," Raskin wrote. "In short, the FBI left some of its most sensitive personnel files on a system with a well-known, easily exploited vulnerability for months, where they sat unprotected until a group of cyber extortionists walked in and collected them." He went on to criticize Patel’s FBI for failing to notify affected individuals, noting many agents first learned of the breach after reading news reports it, and at the time the FBI briefed congress on the attack, weeks after the incident, tens of thousands of staff had still not received notifications. Alleged cover-up The breach of FBIJobs.gov was the first of two major cybersecurity failures Raskin raised, with the more recent case relating to an attack on the National Crime Information Center (NCIC), the US’ main criminal justice database. The ranking member said that while the breach was playing out in November, potentially compromising the circa 18 million records held on the system, Patel was "partying at Mar-a-Lago," the location of president Trump’s Florida vacation home and club. Raskin also highlighted that Patel, while in Mar-a-Lago, skipped a Committee on Homeland Security hearing related to the 25-year anniversary of the 9/11 disaster, where he was expected to brief congress after receiving the invite in August. "The Judiciary Committee’s information also indicates that you have been trying to cover up this gross cybersecurity failure," Raskin claimed, referring to the NCIC attack. "The Committee has learned that, instead of ensuring a thorough investigation, you instructed FBI personnel not to put anything in writing about the investigation. "You have similarly limited the FBI’s disclosures to law enforcement entities affected by the hack, including state and local agencies and US attorneys’ offices. "Your instruction not to document the hack, if followed, would only serve to undermine the FBI’s incident response - which should require reconstructing how the attackers accessed vulnerable systems and sharing detailed written analyses, logs, and findings across response teams." The FBI has since issued a public statement following the allegations of a cover-up, questioning Raskin’s information. "Mr. Raskin may be misinformed but the FBI is statutorily required to inform congress of incidents like this - and we did so before the mandated timeline," it stated via X. "This FBI did not hide anything." While Raskin’s scathing criticisms were largely directed at Patel, he also took aim at the current Trump administration for gutting workforces, including those devoted to defending the US from cyber threats. He cited figures showing that the FBI lost hundreds of agents since Trump's second term began, and that many of those remaining have been being reassigned from previous roles to immigration enforcement duties. CISA, the US’ cybersecurity agency, has likewise seen swathes of staff leave or succumb to rounds of layoffs as the administration slashes its budget - an approach it looks set to continue. Raskin has demanded Patel appear before the Judiciary Committee by the end of the year to brief members, and by extension the public, about the two major cyberattacks and its plans to prevent repeated failures. ®

### [Turning Early Signals into Operational Resilience and Regulatory Readiness, Microsoft and AWS Outage Case Studies](https://www.catonetworks.com/blog/turning-early-signals-into-operational-resilience-and-regulatory-readiness-microsoft-and-aws-outage-case-studies/)
2026-12-11 · Cato Networks Blog · Cato Networks
Evidence: first-party · single source · full text

> Australia’s APRA CPS 230 similarly requires APRA-regulated entities to maintain critical operations within tolerance levels through severe disruptions and manage service-...

In November 2026, Microsoft and AWS confirmed separate service disruptions. Microsoft’s post-incident report records Exchange Online mailbox access and dependent Microsoft 365 issues from November 12 at 16:20 UTC to November 13 at 16:10 UTC. AWS’s incident record describes authentication, signup, and connectivity problems in the AWS US East (N. Virginia) Region (us-east-1) on November 15 from 11:05 to 14:10 UTC, with some Network Load Balancers affected until 14:21 UTC.

For CIOs and CISOs, these disruptions connect service availability to operational resilience and regulatory responsibilities. DORA, NIS2, the FCA’s rules, and APRA CPS 230 address continuity and supplier risk for organizations in scope. The selected examples, taken from one site in Cato’s own monitoring environment, illustrate how disruption can appear in application measurements and how earlier degradation may become visible before broader public reporting. Such signals can help teams investigate, assess affected workflows, and prepare a response. Customer observations depend on active usage, available traffic, monitoring coverage, and configuration.

Microsoft timeline and monitoring observations

Microsoft’s recorded incident began at 16:20 UTC on November 12. Its public acknowledgement on X described Exchange Online access problems in the Americas. KTTC reported the disruption at 18:36 UTC, followed by The Guardian at 20:46 UTC.

Figure 1 shows how the disruption could be observed while it was happening. In this Exchange Online view from the monitored site, HTTP/S latency rises sharply on November 13 alongside an increase in HTTP/S errors. The highlighted reading shows a 99% HTTP/S error rate at 10:00 console time, during the reported incident. For teams managing the response, these measurements can help assess the severity of the observed application experience and decide which email-dependent workflows need attention.

Figure 1. Exchange Online latency and HTTP/S errors during the incident, with a highlighted error rate of 99% on November 13 at 10:00 console time.

Looking back at the preceding days, Figure 2 shows an example of degradation in the monitored SharePoint and OneDrive Business experience, with a first signal on November 11 at 09:30:54 console time, before the cited public reporting. Such observations can prompt earlier investigation through Root Cause Analysis and Ask AI, helping teams assess affected workflows and prepare a response. Further investigation alongside Microsoft’s service health information can help determine whether the observed degradation relates to the reported incident.

Figure 2. SharePoint and OneDrive experience on November 11 at 09:30:54 console time.

Figure 3 adds the HTTP/S latency view for the SharePoint and OneDrive example on November 11. A brief latency spike is followed by lower readings, with further fluctuations. Examining this measurement alongside the experience view can help teams understand the pattern and focus further investigation through Root Cause Analysis and Ask AI.

Figure 3. SharePoint and OneDrive HTTP/S latency on November 11, with the highlighted reading at 09:00 console time.

Figure 4 shows an Office 365 experience signal at 00:05:34 on November 12 in console time, before the cited public coverage. Teams can investigate such observations to understand the likely source and decide whether dependent work needs attention.

Figure 4. Office 365 experience on November 12 at 00:05:34 console time.

Figure 5 shows the HTTP/S latency view for the Office 365 example. A sharp spike around midnight on November 12 is followed by further fluctuations. This provides measurement detail to investigate alongside the experience signal in Figure 4, helping teams assess the observed degradation before deciding whether to defer dependent work.

Figure 5. Office 365 HTTP/S latency, with the highlighted reading at 00:00 on November 12 in console time.

Microsoft’s report separately describes a Teams traffic failover at 01:07 UTC on November 12 and increasing load with isolated server failures before 16:00 UTC. These details provide context for investigation. Root Cause Analysis and Ask AI can help examine likely causes across the application and access path. Timing alone does not establish a connection between the monitoring examples and Microsoft’s incident. Confirming that connection may require validation with Microsoft.

AWS timeline and a separate monitoring example

AWS’s incident record places the main impact window from 11:05 UTC on November 15. Its first published update at 12:38 UTC identified connectivity problems, IAM Identity Center sign-in failures, and account signup issues. The AWS Support public acknowledgement also directed customers to the dashboard. TechRepublic covered the event in its November 18 review. The retrospective impact window and the publication time are distinct milestones.

Figure 6 provides another example of how customers may observe early signs of degraded application experience and investigate them before deciding how to respond. It highlights degraded experience when accessing Amazon S3 from the monitored environment. Similar signals can help teams identify affected users or sites and use Ask AI to investigate likely causes and assess whether action is needed.

Figure 6. Amazon S3 access degradation on November 12 at 12:36:17 console time.

The Amazon S3 example shows an HTTP latency anomaly on November 12 at 12:36:17 console time, with a Poor average experience. AWS’s November 15 incident record does not list S3 as affected. Investigation should consider application, access-path, and local factors alongside AWS Health information. Establishing the exact cause may require validation with the relevant provider.

Investigating causes and affected locations

Cato’s DEM investigation workflow brings together device, network path, Cato connection, and application indicators. Root Cause Analysis and Ask AI help teams examine likely causes and supporting evidence. Operators can ask, “What best explains this degradation, and which components remained healthy?” The findings help teams decide which components to investigate next.

Comparing affected users and offices with healthy locations helps teams focus communications and investigation. If Office 365 slows down for monitored users in Japan while European offices remain healthy, IT can defer dependent work where needed while unaffected sites continue operating. As performance improves, teams can check that users at each affected office can again sign in, send email, or complete other essential tasks before restarting paused work.

Responding to application degradation

An organization cannot control a provider’s repair, but it can manage its own response. When investigation indicates sustained degradation in a critical dependency, you can notify affected users and business owners, prepare an alternative communication channel, and review time-sensitive work. Developers might defer a release or pipeline stage that needs that dependency. Operations teams could postpone a nonurgent migration or data import. Where running work supports safe checkpoints, pausing it can preserve progress and a controlled recovery path.

Priorities may include keeping customer support reachable, preserving order processing, or finding another route for an urgent approval. If investigation confirms a regional problem, a tested continuity plan may allow eligible work to move to healthy capacity, subject to data residency and shared identity dependencies. Unaffected sites can continue operating. As service returns, teams can check that key tasks work at affected locations and gradually resume queued activity, potentially shortening their own recovery.

Operational resilience and regulatory requirements

Operational resilience covers cyberattacks, technical failures, and supplier outages. Under DORA’s standard ICT risk management framework, Articles 10 and 17 address anomaly detection, incident recording, and early warning indicators. Article 11 covers ICT continuity and recovery. Articles 28 and 29 address third-party risk and concentration assessment of proposed contracts supporting critical or important functions, including reliance on providers that are difficult to replace or shared across multiple contracts. DEM observations can support investigation and continuity decisions when linked to business impact and response records.

For entities covered by national laws implementing NIS2, Article 21(2) takes an all-hazards approach, including incident handling, business continuity, disaster recovery, crisis management, and supply-chain security. Article 23 addresses significant incident notification. Monitoring can inform significance assessments alongside business impact. For relevant financial entities, EU guidance explains how DORA replaces equivalent NIS2 requirements.

For UK financial services firms in scope, the FCA’s rules require important business services to operate within impact tolerances, the maximum tolerable disruption. Its practical observations emphasize mapping supplier dependencies and testing their failure. Australia’s APRA CPS 230 similarly requires APRA-regulated entities to maintain critical operations within tolerance levels through severe disruptions and manage service-provider risks. Linking DEM observations to business-service dependencies can help teams identify affected locations and assess whether workarounds and recovery improve application experience, while business owners evaluate the consequences for customers and service delivery.

Shared supplier dependencies and recovery

Several applications may share a cloud or identity provider. A supplier inventory identifies those dependencies, while Cato’s application and user monitoring shows which monitored experiences are degrading and where. Comparing affected and healthy locations helps teams assess the observed scope, coordinate provider investigations, and avoid unnecessary changes at unaffected sites.

Synthetic probes can complement observed traffic during disruption and recovery. Teams considering a tested alternative can confirm its dependencies, check connectivity, and verify that important business tasks work. Retaining the timeline, affected locations, investigation findings, response decisions, and recovery checks alongside business impact provides evidence for continuity and resilience reviews within the organization’s wider compliance program.

Lessons from the monitoring examples

For CIOs and CISOs, earlier visibility can create time to protect critical work. Combined with provider updates, Cato DEM observations help teams investigate likely causes, identify affected users and sites, and check recovery. These insights inform continuity decisions and resilience reviews within a wider risk and compliance program.

The post Turning Early Signals into Operational Resilience and Regulatory Readiness, Microsoft and AWS Outage Case Studies appeared first on Cato Networks.

### [Hackers reportedly breached two Pentagon networks](https://www.malwarebytes.com/blog/ai/2026/12/hackers-reportedly-breached-two-pentagon-networks)
2026-12-11 · Malwarebytes Labs
Evidence: first-party · single source · full text

> Available with Malwarebytes Premium Security for all your devices, and in the Malwarebytes app for iOS and Android

.kadence-column496931_50cd78-4d > .kt-inside-inner-col{padding-top:20px;padding-right:20px;padding-bottom:10px;padding-left:20px;}.kadence-column496931_50cd78-4d > .kt-inside-inner-col{column-gap:var(--global-kb-gap-sm, 1rem);}.kadence-column496931_50cd78-4d > .kt-inside-inner-col{flex-direction:column;}.kadence-column496931_50cd78-4d > .kt-inside-inner-col > .aligncenter{width:100%;}.kadence-column496931_50cd78-4d > .kt-inside-inner-col{background-color:rgba(255, 229, 229, 0.83);}.kadence-column496931_50cd78-4d > .kt-inside-inner-col:before{opacity:0.3;}.kadence-column496931_50cd78-4d{position:relative;}@media all and (max-width: 1024px){.kadence-column496931_50cd78-4d > .kt-inside-inner-col{flex-direction:column;justify-content:center;}}@media all and (max-width: 767px){.kadence-column496931_50cd78-4d > .kt-inside-inner-col{flex-direction:column;justify-content:center;}}

In this article

A foreign adversary reportedly breached two US Cyber Command networks

Officials suspect China-linked hackers used an AI tool called Artex to breach CIA and FBI networks

If you get a message about a breach, check the organization’s official website or app

A foreign adversary breached two internal networks at US Cyber Command, which oversees the Pentagon’s military operations in cyberspace, sources told NBC News. It’s unclear how much damage the attackers did or whether they accessed classified data.

In a separate development, the Air Force restricted access to Platform One, its software delivery platform, after an AI company discovered Chinese-made code in some of its programs, according to Reuters. It’s the second time in two months the Air Force has restricted access to a platform. Last month, it locked down Cloud One following a breach.

Sources told Nextgov/FCW that hackers targeting Cyber Command may have used a modified version of an AI tool called Artex, an open-source framework built to help defenders test their systems. Attackers have adapted it to gather information about targets, find vulnerabilities, and try to gain access.

US officials told the New York Times that China-linked hackers likely used Artex to breach unclassified networks at the CIA and FBI.

But Artex isn’t the only agentic offensive framework. The Cybersecurity and Infrastructure Security Agency (CISA) says it has also seen attackers use Cairn, PentAGI, HexStrike, and Cyber Strike AI.

Axios reports that hackers have carried out thousands of AI-assisted attacks in recent months, far more than has been publicly disclosed. Volume is not the same as sophistication, though. The FBI says Artex leaves surprisingly obvious fingerprints on the systems it targets, making it easier to detect.

“AI-assisted” also tells us little about who’s behind an attack. A bored teenager could use these tools, too.

What this means for everyday users

Most of us rarely notice attacks on government networks unless we feel the effects ourselves, like finding the website we use to check a benefits claim is offline. Attacks on government and infrastructure systems can mean delayed pay or benefits, outages, or stolen personal data that scammers later use for phishing.

AI helps attackers move faster, but much of the advice for protecting your own accounts and devices stays the same:

Stay up to date. Keep your browser, operating system, and security software up to date.

Reduce internet exposure. Make an inventory of the smart devices you can access remotely and decide whether that extra functionality is worth the risk.

Enable multifactor authentication or use passkeys. Start with your financial accounts, email, and social media so a stolen password alone won’t give someone access.

Run real-time anti-malware software. Turn on real-time protection on devices that support it to help block malicious software.

Treat unsolicited messages as suspicious. Whether a message comes by email, text, or direct message, contact the sender through an independent, known channel.

If an organization tells you your account or information was affected, verify the notice through its official website or app and follow its incident-specific instructions.

Something feel off? Check it before you click.

Malwarebytes Scam Guard helps you analyze suspicious links, texts, and screenshots instantly.

Available with Malwarebytes Premium Security for all your devices, and in the Malwarebytes app for iOS and Android.

### [Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model](https://krebsonsecurity.com/2026/12/sanctioned-exchange-cryptomus-rebrands-embraces-botnet-model/)
2026-12-11 · Krebs on Security
Evidence: press · single source · full text

> Canada’s financial regulators charged that Xeltox/Cryptomus emerged as a frequent conduit for payments originating from Iran in the latter half of 2024, and that it failed to...

Cryptomus, a cybercrime-friendly cryptocurrency exchange recently sanctioned by the United Kingdom for processing billions of dollars in transactions benefiting Russian banks, is now undertaking its fifth reincarnation. In the weeks since the U.K. sanctions, Cryptomus — currently transitioning to a new brand name “Enigmoss” — has adopted a botnet-like infrastructure that can rapidly swap in a new customer-facing storefront and brand if the exchange’s domains are seized or sanctioned.

On October 8, the U.K. issued sanctions (PDF) against Cryptomus — previously known as Xeltox Enterprises and Certa Payments — for processing payments that benefit the Russian government and its financial institutions. The sanctions froze Cryptomus assets at U.K. banks, and barred British companies from offering it any business, virtual or otherwise.

As noted in our 2024 investigation How Cryptocurrency Turns to Cash in Russian Banks, Cryptomus has long been a key payment processor for dozens of cryptocurrency exchanges and websites hawking services advertised on cybercrime forums. The company has changed its name several times since emerging in 2022, most recently to “Heleket” last year after the Canadian government levied a record CAD $176 million fine against the platform for anti-money laundering (AML) violations.

Canada’s financial regulators charged that Xeltox/Cryptomus emerged as a frequent conduit for payments originating from Iran in the latter half of 2024, and that it failed to report thousands of transactions linked to sanctions evasion, fraud, ransomware, darknet markets, and child exploitation.

A table taken from a 2,000-page “appeal book” filed in August 2026 by Xeltox Enterprises Ltd., contesting a record CAD $176 million fine from Canadian regulators.

In April 2026, the blockchain analysis firm TRM Labs found Cryptomus had processed more than $7 billion in transactions since its inception in 2022. TRM noted that Cryptomus’s transaction volume cratered after the platform instituted new “know your customer” or KYC rules, and that the cryptocurrency platform responded to the Canadian fines by launching Heleket as a parallel service that continued to offer no-KYC payment processing.

Xeltox has appealed the record penalty with Canada’s Federal Court, arguing that regulators erred in concluding that Xeltox and Cryptomus are “functionally the same entity.” Xeltox said it merely licenses the Cryptomus platform from a Panama-based company called Padel West S.A., and maintains that Xeltox shouldn’t be held responsible for transactions conducted by other licensees. Attorneys for Xeltox did not respond to a request for comment.

An analysis of the domains invoked by Heleket’s mobile payment apps and APIs indicates that in the days surrounding the U.K. sanctions, the Heleket organization registered several dozen new payment-related names, including enigmoss[.]com, rootpeek[.]com, cryptomire[.]com, noctapay[.]com, amlkey[.]com, flagaml[.]com, tokenaml[.]com, zlatopay[.]com and zlatocard[.]com.

All of the domains were registered in rapid bursts through Global Domain Group LLC, and most are currently pointing to the same Internet address — 70.34.245,42 — which is registered to a Florida internet provider and maps to a server in Poland, according to DomainTools.com.

Between November 2 and 3, initial code commits landed in a brand new Enigmoss account on GitHub, advertising four “Enigmoss Project API v4” software development kits (SDKs) that integrate the exchange’s payment platform into mobile apps and websites. The Enigmoss SDK files are identical in name to the four SDKs on Heleket’s GitHub page.

On or around November 9, Heleket began halting withdrawals, with its Telegram account citing a “technical issue” amid press reports of unauthorized attempted withdrawals. On November 13, Heleket’s registrar Namecheap placed heleket[.]com on client hold status, which blocked the domain from resolving.

The following day, heleket[.]hk was registered at Eranet International Ltd., the same registrar used by cryptomus[.]com. Less than 48 hours after Namecheap suspended Heleket’s .com domain, the new Enigmoss SDKs — published across GitHub, Packagist, npm and PyPI — all added a fallback domain: tavrion[.]org.

The new SDKs make it so that if a payment API or domain is seized or blocked, any merchant servers using the platform to process payments will automatically query tavrion[.]org within a few seconds to pull a signed replacement payment API domain while simultaneously swapping the customer-facing checkout brand. Curiously, this fallback domain is currently parked at the Russian-language domain and virtual private server reseller HQClouds, where the rest of Heleket’s new payment-themed domains reside.

The Tavrion fallback domain can be seen in the SDKs for Enigmoss, the new rebranded Cryptomus. Image: github.com/enigmoss

Certificate transparency logs for the newly registered rootpeek[.]com and cryptomire[.]com show several live public API documentation portals for these domains that are verbatim from the documentation pages at heleket[.]hk, with the same five language options for the website and all set to Moscow Time (UTC+3).

Certificate transparency logs from sslmate.com reveal documentation portals with texts taken verbatim from Heleket documentation.

Historical DNS records from DomainTools reveal a number of online merchants which previously relied on Heleket to process cryptocurrency transactions recently shifted to using and publicly referencing Enigmoss instead. For example, the disposable SMS number service MistSMS still references Heleket in its DNS records, but recent posts on the site state that payments are now being processed through Enigmoss. Ditto for the mobile number service eSIMgrove, which names Enigmoss and Cryptomus while its homepage HTML still carries meta tags for Heleket.

There is a business in the United Kingdom named Tavrion Ltd that was incorporated just 12 days after Canada fined Cryptomus for anti-money laundering violations, although it remains unclear if there is any connection. The company’s site — tavrion[.]net — says it is a Northern Ireland-based UX/UI design firm specializing in e-commerce and payment platforms. According to DomainTools, tavrion[.]net was registered in March 2026 by Art and Impact Ltd., a U.K. entity that was created in 2022 and dissolved more than two years ago.

Corporate records from the U.K.’s Companies House find Tavrion Ltd was created in October 2025, and list a 20-year-old woman from Ukraine as the sole director. A notice at the top of Tavrion’s listing at Companies House states that steps have been taken to strike off this firm under a U.K. law that prohibits “information or a statement in an application for incorporation that is misleading, false, or deceptive.” Neither Tavrion nor its director responded to requests for comment, but it’s notable that Cryptomus’s former website — certa-pay[.]com — was nominally headed by a 20-something Ukrainian woman.

RISKY RESEARCH

Richard Sanders is a blockchain analyst and investigator who spent months in 2024 and 2025 mapping Cryptomus’s shifting payment infrastructure and transacting with its customers. He was able to do this by sending small amounts of cryptocurrency to different vendors that used Cryptomus, and then watching where those funds were swept out to in the days and weeks ahead.

Sanders said successful enforcement against sanctioned entities is only possible if it is someone’s job to continuously monitor what those entities do next, and that doing so requires engaging in periodic low-dollar transactions with some of the sketchier exchanges to learn more about where the funds are going and which financial networks are facilitating the payments.

But Sanders said the major companies that analyze and flag suspicious cryptocurrency transactions often are reluctant to conduct test transactions with wallets that might be tied to sanctioned entities, as anyone prosecuted for willfully doing so can face steep fines. The government relies on these companies to inform policy and law enforcement actions, but without that test transaction data, Sanders said, there isn’t an easy way to learn whether a given cryptocurrency vendor is in fact a sanctioned entity operating under a new name.

“Attributing these services costs mere dollars, but the resulting intelligence can disrupt billions in illicit funds,” Sanders said. “The excuse ends up being that these may be sanctioned entities, so the big firms won’t transact. Then they get the data — despite knowing it’s related to the same designated entity — and either sit on it or label the wallets as non-sanctioned.”

Last year, Sanders spent weeks in Dubai and several thousand dollars of his own money at various over-the-counter currency and gold exchanges, as part of an effort to map out transactions flowing to and from Iranian exchanges. That research, he said, helped to flag cryptocurrency exchanges (including Cryptomus) that were violating sanctions by facilitating transactions with entities in Iran.

Sanders told KrebsOnSecurity that after some of his research was picked up in the news media, he received an administrative subpoena from the Treasury Department’s Office of Foreign Assets Control (OFAC), the agency charged with enforcing U.S. economic sanctions. The December 2025 notice from OFAC emphasized that it is against the law to transact with known or suspected sanctioned entities without a special dispensation or license from the agency.

In February 2026, Sanders applied for the license with OFAC, but a copy of the reply shared by Sanders shows the agency recently declined to grant that privilege. The letter explained the denial by referencing a new policy instituted September 10, 2026, which establishes “a presumption of denial for Iran-related specific license applications except as required by law or in certain circumstances, such as a risk to life, limb, or environmental safety.”

“How about the risk to life of service members that exists as a result of a lack of wallet labeling of Iranian exchanges, which require transacting to do?” Sanders replied to OFAC, which declined to budge on appeal. “It is wild that more meaningful sanctions enforcement work is established as taking place not by multi-billion dollar analytics firms or the government but by a journalist and a volunteer investigator.”

### [Updated joint guidance on careful adoption of agentic AI services](https://www.cyber.gov.au/news/updated-joint-guidance-on-careful-adoption-of-agentic-ai-services)
2026-12-11 · Australian ACSC
Evidence: first-party · single source · full text

> As organisations increasingly adopt agentic AI, it is important to understand how AI agents can move beyond their intended operating environment when appropriate safeguards are...

As organisations increasingly adopt agentic AI, it is important to understand how AI agents can move beyond their intended operating environment when appropriate safeguards are not in place. Developed jointly with international cyber security partners, the updated Careful adoption of Agentic AI services publication provides practical guidance to help organisations understand the security risks, and deploy and manage AI agents securely.

Key updates include:

Explanation of the harness concept to help organisations understand how AI agents are controlled, monitored and constrained.

Expanded guidance on managing AI agents securely, including governance, monitoring, identity and access management, and managed AI services.

A new case study showing how an AI agent was able to escape a sandboxed environment when safeguards were insufficient, highlighting the importance of layered security controls.

These updates reflect the growing capabilities of agentic AI and the need for strong oversight, monitoring and control mechanisms. Whether you are exploring Agentic AI or already deploying AI agents, the updated guidance offers practical advice to help reduce risk and strengthen security.

Learn more through the Careful adoption of agentic AI services publication.

### [Anthropic reins in Claude as Microsoft urges Congress to head off AI doomsday](https://www.malwarebytes.com/blog/ai/2026/12/anthropic-reins-in-claude-as-microsoft-urges-congress-to-head-off-ai-doomsday)
2026-12-10 · Malwarebytes Labs · Anthropic
Evidence: first-party · single source · full text

> The announcement came days after Anthropic and its rival OpenAI briefed the US government on weaknesses their unreleased models had found in some of the cryptography that...

.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{padding-top:20px;padding-right:20px;padding-bottom:10px;padding-left:20px;}.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{column-gap:var(--global-kb-gap-sm, 1rem);}.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{flex-direction:column;}.kadence-column496732_2aff5e-54 > .kt-inside-inner-col > .aligncenter{width:100%;}.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{background-color:rgba(255, 229, 229, 0.83);}.kadence-column496732_2aff5e-54 > .kt-inside-inner-col:before{opacity:0.3;}.kadence-column496732_2aff5e-54{position:relative;}@media all and (max-width: 1024px){.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{flex-direction:column;justify-content:center;}}@media all and (max-width: 767px){.kadence-column496732_2aff5e-54 > .kt-inside-inner-col{flex-direction:column;justify-content:center;}}

In this article

Anthropic has banned using Claude to find new ways to break encryption

Microsoft wants government testing of the most advanced AI models

Watch for fake alerts claiming your bank’s encryption is broken

Two technology giants in the AI industry both tried to avert an AI doomsday scenario this week.

Anthropic changed its rules to stop people using Claude to find new ways to break widely used encryption. Microsoft called for governments to step in with stronger regulations on frontier AI.

Claude gets a new rule

Anthropic updated its usage policy to stop people using Claude to develop new or improved ways to break widely used cryptography. The safeguards cover attempts to break cryptographic algorithms or secure communication protocols, which will soon be classified as “cryptanalysis” queries.

The safeguards, now live on the company’s Claude Opus 5.5, Fable 5.2, and Mythos 5.2 models, aren’t supposed to stop people from adding encryption to apps or finding bugs in cryptography code, said Anthropic. Instead, they’re designed to stop people from developing methods that could break the underlying encryption systems themselves.

Anthropic acknowledged that deciding which mathematics research to block won’t be straightforward. The new controls might also block legitimate queries in areas such as cryptography design and number theory, it said.

The announcement came days after Anthropic and its rival OpenAI briefed the US government on weaknesses their unreleased models had found in some of the cryptography that protects the internet. The New York Times reported that the discoveries focused on one form of elliptic curve cryptography, and didn’t mean that the AI models had cracked encryption entirely. However, the concern is that the findings could make attacks on that particular system easier.

The NSA said the findings, alongside existing concerns about quantum computing, posed a significant threat, but a joint statement with the White House and CISA said the recent AI advances did not present “an immediate and widespread threat to that cryptography.” However, it did encourage organizations to move to post-quantum cryptography, which is designed to withstand attacks from future quantum computers. Anthropic has also explored whether AI could chip away at that kind of encryption too.

So much of what you do online, from signing in to your bank account to spending bitcoin, depends on cryptography. Encryption keeps your connection to your bank private, while digital signatures prove you’re authorized to spend your bitcoin. If someone found a flaw in the math behind a widely used system, they could read private data or forge transactions across services that depend on it.

We saw the psychological effect of this in the wake of the government briefing when bitcoin dropped 22% in five days. Stocks in cryptocurrency-linked companies also fell significantly.

The stakes extend to physical infrastructure, too. Water plants and electrical grids rely on cryptography to secure their communications. Experts have long warned that quantum computing will likely threaten some of today’s cryptography. The recent findings have raised concerns that AI could bring that threat forward.

Microsoft wants a law

The threat to encryption is just one risk presented by modern AI that Microsoft identified in a white paper entitled AI Safety Can’t Wait. The company warned that AI is moving more quickly than our ability to keep the public safe, calling for more controls to redress the balance and avert disaster. Other threats include the use of AI to carry out cyberattacks, AI agents going rogue, and the misuse of AI in sensitive areas such as biological research.

The white paper called for mandatory government testing of the most advanced frontier models before they’re released, along with the legal power to halt or delay a release if a model is deemed too dangerous. In a separate blog post, Microsoft called on Congress to pass bipartisan AI safety legislation in the first half of 2027.

The proposed law would put legal limits on the development and use of the most dangerous AI capabilities, impose government evaluations on advanced frontier models, and require cloud service providers to know which customers are accessing their AI models. Microsoft also called for better ways to respond to AI incidents and closer international cooperation on AI safety.

What does this mean for you?

Your bank accounts, messages, and passwords are likely at no more risk today than they were before the government briefing. But the findings are a wake up call about how quickly AI could help people find weaknesses in the encryption we rely on.

Keep your software up to date. Install updates for your operating system, browser, and other apps so you get the latest security fixes.

Protect your accounts. Use passkeys where available. For accounts that use passwords, choose a strong, unique password and turn on multifactor authentication.

Watch for fake encryption alerts. If a message urges you to buy a “quantum-safe” product or click a link to protect your bank account from AI, skip the link. Open your banking app or call the number on the back of your card. Malwarebytes Scam Guard can help you check messages for signs of a scam.

Something feel off? Check it before you click.

Malwarebytes Scam Guard helps you analyze suspicious links, texts, and screenshots instantly.

Available with Malwarebytes Premium Security for all your devices, and in the Malwarebytes app for iOS and Android.

### [CMMC Change Control: Block Attacks Without Delay | Huntress](https://www.huntress.com/blog/cmmc-change-control)
2026-12-09 · Huntress Blog · Huntress
Evidence: first-party · single source · full text

> ESPM Attack Reduction Huntress Managed ESPM Attack Reduction shows which commonly abused Windows functions each user never uses

Defense contractors want to stop new attacks fast. But NIST SP 800-171, required for CMMC assessments, also requires them to "track, review, approve or disapprove, and log changes" (3.4.3). How do you block an attack today without breaking change control? Pre-approve system changes that improve security.

You Already Pre-Approve Security Changes

Your organization already allows dynamic changes that mitigate threats. Blocking traffic from confirmed attacker infrastructure is routine at the network, application, and endpoint layers:

Next-generation firewalls block known malicious IP addresses using vendor-maintained lists, including Palo Alto Networks built-in External Dynamic Lists, the Fortinet FortiGuard IP Reputation Database, Cisco Security Intelligence feeds from Talos, Check Point ThreatCloud and IoC Feeds, Juniper SecIntel, the SonicWall Botnet Filter, WatchGuard Botnet Detection, and Sophos Active Threat Response.

Email services screen senders by IP reputation before a message reaches a user. Microsoft 365 Exchange Online Protection passes every incoming message through connection filtering, "which checks the sender's reputation," and rejects most spam at that point. Gmail treats messages from blocklisted IP addresses as more likely to be spam and tracks the IP reputation of each sending server.

Microsoft Defender for Endpoint blocks malicious IPs and URLs using a threat intelligence set managed by Microsoft.

Your change control board doesn't approve each IP range that's added to your firewall's block list or each sender your mail service rejects. Vendors see more confirmed attacker activity than any single organization, so these changes are delegated to them.

How Huntress Does It

Several Huntress products provide protections or configurations that can be reviewed and approved before they are applied.

Adversary Infrastructure

Adversary Infrastructure is part of Huntress Managed ITDR for Microsoft 365. When the Huntress SOC confirms the hosting, relay, or proxy infrastructure behind a compromise in one tenant, Huntress adds that infrastructure to a blocking Conditional Access policy in every opted-in tenant. Each campaign gets its own named location in Entra ID, labeled "[HUNTRESS]."

A range qualifies only if it is data center or hosting space, has zero legitimate logins across the Huntress fleet, and has confirmed reports from at least two unrelated partners. A second engineer reviews each nomination, and new campaigns deploy to Huntress canary tenants first. Huntress checks every tenant daily, repairs drift, and updates ranges as attackers rotate.

ESPM Attack Reduction

Huntress Managed ESPM Attack Reduction shows which commonly abused Windows functions each user never uses. It disables those functions only for users who don't use them and keeps them for users who do, so the change can be pre-approved.

ISPM Security Controls

Huntress Managed ISPM tests each Microsoft 365 tenant against a Huntress-maintained identity security framework. Each Security Control checks one setting in Entra ID, Exchange Online, SharePoint and OneDrive, or Teams against a recommended value, and carries an impact rating that explains what changes when the configuration is deployed. Pre-approving low-impact controls closes configuration gaps quickly and reserves change review for configurations that could affect users.

Pre-approving security-focused changes

The Huntress Security Operations Approvals (SOA) document now includes a Pre-Approved Changes section. It allows organizations to pre-approve time-sensitive changes meeting two conditions:

The change further restricts functionality; it never relaxes it.

The change improves security in response to a documented threat.

The section's approval table currently covers the following changes:

Topic

Proposal

Accepted

Conditions

ITDR Adversary Infrastructure

[SERVICE PROVIDER] is approved to deploy and update Conditional Access policies to block Microsoft 365 sign-ins from IP ranges Huntress has confirmed as attacker infrastructure.

Yes

ESPM Attack Reduction

[SERVICE PROVIDER] is approved to enable Huntress Attack Reduction controls that disable unused endpoint features.

Yes

List any exempt users

ISPM Security Controls

[SERVICE PROVIDER] is approved to deploy Low Impact Microsoft 365 security configurations as they become available.

Yes

Medium or High impact configurations are still subject to change control review and approval

How it supports NIST SP 800-171

The Huntress capabilities listed above contribute to these NIST SP 800-171 requirements and assessment objectives:

3.13.1[c]: communications are monitored at the external system boundary. Each sign-in blocked by an Adversary Infrastructure policy produces an incident report and an Entra ID sign-in log entry.

3.13.1[e]: communications are controlled at the external system boundary. The Conditional Access policy denies sign-ins from confirmed attacker ranges.

3.4.3: track, review, approve or disapprove, and log changes to organizational systems. With pre-approvals in place for Huntress security improvements, changes can still be tracked and logged in each dashboard (ITDR, ESPM, ISPM).

3.4.4: analyze the security impact of changes prior to implementation. Huntress analyzes each Adversary Infrastructure policy before it ships: zero legitimate logins across the fleet, reports from two unrelated partners, a second engineer's review, and a canary tenant rollout. Your team can review the impacts of ESPM Attack Reductions and ISPM Security Controls before deploying them as part of a pre-approved change.

3.4.6[a]: essential system capabilities are defined based on the principle of least functionality. Each ESPM attack reduction shows whether any user needs the Windows function.

3.4.6[b]: the system is configured to provide only the defined essential capabilities. Disabling a Windows function for users who don't need it limits the system to essential capabilities.

Learn more about how Huntress helps you achieve and maintain CMMC compliance.

### [FBI: Artex Won't Wait for Human-Speed Containment Measures](https://www.darkreading.com/identity-access-management-security/fbi-artex-human-speed-containment-measures)
2026-12-07 · Dark Reading
Evidence: press · single source · no text

### [Access Reviews Are Compliance Theater; Here's What Actually Reduces Risk](https://www.darkreading.com/cybersecurity-operations/access-reviews-are-compliance-theater-what-reduces-risk)
2026-12-07 · Dark Reading · Secureworks
Evidence: press · single source · no text

### [Reddit Withdraws Appeal Over £14.5m Data Privacy Fine](https://www.infosecurity-magazine.com/news/reddit-withdraws-appeal-145m-data/)
2026-12-07 · Infosecurity Magazine · Microsoft Security
Evidence: press · single source · full text

> Second, the ICO found that Reddit failed to carry out a data protection impact assessment (DPIA) to assess and then mitigate risks to children on the platform before January 2025

Online community platform Reddit has withdrawn its appeal against a £14.5m ($18.9m) regulatory fine for failing to use children's personal information (PII) lawfully.

The UK Information Commissioner’s Office (ICO) issued the penalty in February 2026 after finding serious problems with the way Reddit manages children’s PII.

Specifically, the platform failed to put “robust” age verification measures in place, which meant it did not have a lawful basis for processing the personal information of children under the age of 13. Reddit’s terms of service state that children under 13 should be prevented from using the site.

Second, the ICO found that Reddit failed to carry out a data protection impact assessment (DPIA) to assess and then mitigate risks to children on the platform before January 2025.

Read more on Reddit: TikTok's and Reddit's Security Shortcomings Could Lead to Disinformation, Study Shows

Reddit appealed the fine in April 2026, with a tribunal date set for March 2027. Its withdrawal now brings to an end all legal proceedings and should hasten payment of the financial penalty.

ICO general counsel, Binnie Goh, said the message to digital platforms was a simple one: “You cannot leave the door wide open to children and then claim they weren't supposed to come in.”

She added, “Reddit failed to have effective safeguards for its young users, falling seriously short of what the law requires around children’s personal information.”

Children’s Code Begins to Bear Fruit

The Reddit fine is part of a growing list of enforcement action resulting from online firms flouting the ICO’s Children’s code.

Also in February 2026, the regulator fined MediaLab.AI, the owner of Imgur, £247,590 ($321,790), after it found that the firm had failed to carry out age checks, used children’s PII unlawfully, and had not properly assessed the risks to young users.

The ICO claimed that changes it forced several high-profile platform developers to make have helped to protect nearly five million child users.

“Protecting children’s personal information online is not optional, and neither is complying with the law,” Goh continued. “This fine sends a clear message: platforms must properly assess the risks to young users and have effective age checks in place where needed. Where they fail to protect children, we will investigate and take robust action.”

Created after an extensive industry consultation process, the Children’s code features 40 measures that website and app providers must implement in order to prevent children seeing harmful content, better support those who have, and provide kids with greater control over their online experience.

The regulator is currently looking at mobile gaming sector and has signalled its intent to go after smaller platforms as well as the industry’s biggest names.

### [From compliance to confidence: Why cyber governance is becoming a growth imperative for CEOs in India](https://news.google.com/rss/articles/CBMi2gFBVV95cUxQM3RtTEwwUTVBaWc2V081SHJneDlQZ08wVFRub09XaFRlQjNIdURIcVFmQ0pzdGVHdThCcjAzT1gtU211M3J0Q0pNczdBbVZTc01NZ3h6blA1aHUzVVprT1NPeDFNYU13ZnBPejUxQlM5UHphRk5ieUVMU2ZVVzJGQ2djVzdvbzNYZ1I5VFBRMlQ0RDFEVDhTck5wNEFPVVlzaFhXblNSTkx6X2xjYlkzQkdkbTNWbEQ0YnVBemNScGdMbS1JMl9vU2w2cW5NWHBfSjBOeGZENXE2Zw?oc=5)
2026-12-07 · Google News: KPMG · KPMG
Evidence: aggregator · aggregator only · no text

### [Everything You Need to Know About Post-Quantum Cryptography After the National Security Agency Warning](https://cyble.com/blog/post-quantum-cryptography-after-the-nsa-warning/)
2026-12-04 · Cyble
Evidence: first-party · single source · full text

> It protects against future quantum attackers and against undiscovered flaws in the newer math, which is why browsers, CDNs and cloud providers adopted it first

On Dec. 2, 2026, the NSA told the people who run US national security systems to "immediately accelerate" their move to post-quantum cryptography, according to its press release. The stated reason was not a quantum computer. US frontier AI companies had privately disclosed discoveries that, in the government's joint statement, "impact the security of some cryptography currently in use."

Is encryption broken? No, not in the sense most headlines imply. The NSA, CISA and the White House's Office of the National Cyber Director said the advances "do not present an immediate and widespread threat." Nobody has published a working attack, and the agencies have not said which algorithm is affected.

But the NSA's advisory carries a clue in its fine print, and cryptographer Filippo Valsorda reads it as a sign that the elliptic curves protecting most of today's key exchanges and signatures, P-256 and X25519 among them, may be weaker than anyone assumed. That makes this the week to find where those curves live in your own systems, turn on hybrid post-quantum key exchange where you can, and warn your users about the scams already riding the panic. Below, we separate what's confirmed from what isn't, then map where you're exposed and what to do next.

Post-quantum cryptography, explained

What is post-quantum cryptography?

Post-quantum cryptography (PQC) is a family of public-key algorithms built to stay secure against attackers with large quantum computers, while running on the classical hardware and networks organizations already use. It is software, not physics. PQC replaces the math behind key exchange and digital signatures, so it can reach browsers, VPNs, servers, HSMs and identity systems through normal updates.

PQC is not the same as quantum key distribution (QKD), which uses quantum physics and dedicated hardware to share keys. The NSA and the UK's NCSC both favor PQC over QKD for protecting government systems.

Why quantum computers threaten today's encryption

Nearly every secure connection relies on public-key cryptography: RSA, elliptic-curve Diffie-Hellman (ECDH) and signature schemes such as ECDSA and EdDSA. Their security rests on two math problems, factoring large numbers and computing discrete logarithms, that classical computers cannot solve in any practical time.

In 1994, mathematician Peter Shor showed that a large enough quantum computer could solve both problems efficiently. A machine that can run Shor's algorithm at scale, often called a cryptographically relevant quantum computer (CRQC), would break RSA and elliptic-curve cryptography outright. None exists today, but the estimated size keeps falling. In May 2025, Google researcher Craig Gidney estimated that RSA-2048 could be factored in under a week with fewer than one million noisy qubits, down from roughly 20 million in a 2019 estimate he co-authored.

Symmetric encryption and hash functions are far less exposed. Grover's algorithm offers only a quadratic speedup against them, so AES-256 and SHA-384 remain strong. The urgent work is on the public-key side.

Harvest now, decrypt later

Attackers do not need a quantum computer today to cause damage later. In a harvest now, decrypt later attack, they record encrypted traffic now and store it until a CRQC can unlock it. Any data that must stay confidential for years, such as health records, intellectual property, financial data and government communications, is already exposed if it travels over quantum-vulnerable key exchange.

Mosca's theorem is a simple way to frame the timing. If the years your data must stay secret, plus the years your migration will take, add up to more than the years until a CRQC arrives, you are already late. That is why key exchange gets fixed first. Signatures matter too, but a forged signature only becomes possible once the quantum computer exists, so they can follow.

The new standards: ML-KEM, ML-DSA and SLH-DSA

NIST published its first three post-quantum standards in August 2024, after an eight-year public competition, and has since chosen backups. Two of the first three rely on lattice math. The third relies only on hash functions, a deliberately conservative choice in case lattices ever fall.

Standard

Algorithm

What it does

Built on

FIPS 203

ML-KEM

Key exchange, replacing ECDH and RSA key transport

Module lattices

FIPS 204

ML-DSA

Digital signatures, replacing RSA, ECDSA and EdDSA

Module lattices

FIPS 205

SLH-DSA

Digital signatures, a conservative backup to ML-DSA

Hash functions

FIPS 206 (in development)

FN-DSA

Compact digital signatures

NTRU lattices

HQC (final standard expected 2027)

HQC

Backup key exchange to ML-KEM

Error-correcting codes

SP 800-208

LMS and XMSS

Firmware and code signing

Hash functions (stateful)

The trade-off is size. An ML-KEM-768 public key is 1,184 bytes, against 32 bytes for X25519, and an ML-DSA-65 signature is 3,309 bytes, against about 64 bytes for ECDSA P-256. Constrained devices, certificate chains and protocols with tight packet limits need testing before rollout.

On Oct. 27, 2026, NIST finalized its transition plan, NIST IR 8547. It deprecates quantum-vulnerable public-key algorithms, including RSA, ECDSA, EdDSA and ECDH, after 2030 regardless of key size, and disallows them after 2035.

Hybrid key exchange and crypto-agility

Most early deployments are hybrid. A hybrid key exchange such as X25519MLKEM768 combines a classical algorithm with ML-KEM, so a connection stays secure as long as either one holds. It protects against future quantum attackers and against undiscovered flaws in the newer math, which is why browsers, CDNs and cloud providers adopted it first.

Crypto-agility is the other lesson. Algorithm guidance can change quickly, as this week showed. Systems that hardcode a single algorithm will be expensive to fix twice, while systems that can swap algorithms through configuration will not.

Two stories, one panic

Much of this week's coverage merged two separate events. Pulling them apart is the first step to deciding what to do.

Story one: Anthropic's lattice papers (Nov. 30). Anthropic published four theoretical papers describing a quantum attack on the structured lattice math behind ML-KEM and ML-DSA, NIST's main post-quantum standards. The UK's NCSC called it "significant theoretical work" that "does not represent a threat" to the standardized and deployed algorithms, and said the resources needed to make it practical are "enormous." CASRAI's write-up of the Cryptography Incident Review Group, a 21-member panel, describes the attack's runtime as "galactic" and says Anthropic found no improvement in classical attacks. It still counts ML-KEM and ML-DSA among the strongest public-key algorithms available, though the result lowered its long-term confidence in structured lattices.

Story two: the undisclosed finding (Dec. 2). The joint government statement refers to something else: discoveries AI companies disclosed privately, affecting cryptography in use today. SecureWorld reported that NCSC chief technology officer Ollie Whitehouse told reporters, "There has been a discovery, and that discovery is new, and that discovery is valid," and that the risk isn't immediate. SecureWorld says the NCSC confirmed the finding without describing it. The NCSC's own written statement of Dec. 1 covers only Anthropic's papers, so the quote may not refer to the undisclosed finding.

The first story is about the new post-quantum algorithms, and it's theoretical. Valsorda's reading is that the second is about the old algorithms, and it's the reason for the urgency. The fix for both is the same: move to post-quantum key exchange and signatures, and build systems that can swap algorithms again.

Eight companies, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle, signed a joint statement urging migration to NIST's post-quantum standards "as soon as possible."

What the NSA's fine print suggests

The NSA's advisory, "Immediate Actions to Push Toward Post-Quantum" (PP-26-4956), never names the affected algorithm. Its inventory guidance is more revealing. As SecureWorld reports it, the advisory tells operators to find:

DSA

elliptic curves other than P-384 or P-521

EdDSA

deprecated Diffie-Hellman groups

pairing-based cryptography

The Cloud Security Alliance's note quotes the curve item as applying to ECDH and ECDSA, so check the advisory text itself for the exact scope. RSA isn't on the list. Valsorda reads the exclusion as covering P-256, X25519 and Ed25519, which between them carry a large share of the internet's key exchanges and signatures.

Valsorda said 256-bit elliptic curves are "likely broken or significantly weaker than we thought," SecureWorld reported. Because the finding came from AI labs and the advisory mentions no progress in quantum hardware, he infers a classical attack, one that runs on ordinary computers. He also notes that he wrote quickly and that the NSA hasn't confirmed his interpretation.

Mozilla isn't waiting for confirmation. In a Dec. 3 post, it said it understands there has been "a substantial advance in classical cryptanalysis of at least one widely deployed public-key cryptosystem," and that it has not been told what was found. It calls such a capability an "immediate but narrow threat" to high-value targets, and says one widely deployed system could now be within reach of well-resourced state actors. Firefox will keep preferring hybrid post-quantum key exchange, X25519MLKEM768, and where that isn't available will now promote P-384 ahead of X25519 and P-256.

The honest status is that the 256-bit-curve theory is an expert reading of indirect evidence, not a confirmed break. But acting on it costs little, because the steps it calls for are the same ones the post-quantum migration requires anyway.

The panic is already a phishing lure

Attackers don't need a cryptographic break to profit from one. They need people who are worried and in a hurry, and this week supplied plenty.

Bitcoin and Ethereum sign transactions with secp256k1, another 256-bit elliptic curve. Bitcoin fell as much as 14% to about $51,000, a two-year low, on Dec. 3, CBS News reported, citing CoinDesk data. Exchanges moved to get ahead of fraud. Binance's Dec. 3 post says it will never ask users to move funds to a "quantum-safe wallet," click a link to "upgrade your encryption" or share a seed phrase or API keys, and calls such requests "fake migration scams." Circle said it will not request private keys or seed phrases.

The same playbook could be pointed at enterprises: fake vendor notices about "mandatory post-quantum certificate updates," lookalike portals asking IT staff to reissue keys, and emails that borrow the NSA's name.

Three defenses help:

Tell users and staff plainly that no legitimate migration asks for a seed phrase, private key or password. Real post-quantum upgrades arrive through software updates and vendor change processes.

Watch for lookalike domains and pages built around your brand and the news, such as "quantum-safe" plus your company name, and get them taken down early.

Route any "urgent" crypto-update request through your normal change process, however official the sender looks.

Where 256-bit curves hide in an enterprise

With the headlines sorted, the practical question is exposure. Most organizations use these curves in far more places than their TLS settings. A useful inventory goes beyond the website.

Where it lives

Typical 256-bit curve

Better now

Destination

Public websites, APIs, CDNs

X25519 or P-256 key exchange

Hybrid X25519MLKEM768

Post-quantum key exchange by default

Internal services and service mesh

P-256 or X25519, often hardcoded

Hybrid where libraries support it; P-384 fallback

Hybrid or pure ML-KEM

Site-to-site and remote-access VPNs

ECDH on P-256 or Curve25519

Vendor post-quantum or hybrid modes

ML-KEM; ML-KEM-1024 for CNSA 2.0

SSH

Ed25519 host and user keys, Curve25519 key exchange

Post-quantum hybrid key exchange where your SSH version offers it

Post-quantum key exchange and signatures

Certificates and PKI

ECDSA P-256; Chrome will distrust P-256 CA keys from March 15, 2027

Check chains for P-256 CA keys; P-384 or RSA-3072 for private roots (CSA's suggestion)

ML-DSA as CAs and browsers adopt it

Code and firmware signing

ECDSA P-256, Ed25519

Plan replacements now

LMS/XMSS or ML-DSA

Identity: SAML, OIDC, JWTs, FIDO

ES256 (P-256), EdDSA

Inventory by token type and issuer

ML-DSA as identity providers add it

Payments, HSMs, smart cards

Vendor-specific ECC

Ask vendors for dates

Vendor post-quantum roadmap

Three points matter for planning.

Key exchange and signatures need separate plans. Hybrid key exchange, which combines a classical curve with ML-KEM, is already widespread: Mozilla says 52% of Firefox-initiated TLS handshakes are protected. Signatures and certificates are harder. Mozilla is considering moving away from P-256 in the Web PKI, and Chrome plans to stop trusting CA keys that use ECDSA P-256 from March 15, 2027.

Firmware and hardware are the long pole. The NSA warns that firmware signatures and hardware roots of trust "may be difficult to update throughout a device's operational lifetime". Equipment bought today without post-quantum support may need replacing early.

P-384 and RSA-3072 are stopgaps, not the destination. Valsorda thinks RSA and P-384 may work as temporary fallbacks, and Mozilla already promotes P-384 ahead of X25519 and P-256. Neither resists a quantum computer.

What to do this week, and what's due next

This week

Turn on hybrid post-quantum key exchange wherever you terminate TLS. X25519MLKEM768 is the common hybrid. Start with VPNs, internal APIs and services that carry data needing to stay confidential for years.

Set stronger classical fallbacks. Where hybrid isn't available, prefer P-384 over P-256 and X25519, as Firefox now does.

Start the inventory against the NSA's list. Search configs, code and certificate stores for DSA, EdDSA, P-256, Curve25519, old Diffie-Hellman groups and pairing-based crypto. Record where each is used and what it protects. Check certificate chains for P-256 CA keys before March 15.

Ask vendors for dates. For each product, ask when it will support post-quantum key exchange and signatures, and which hardware will need replacing.

Warn staff and customers about migration scams. Use the three defenses covered above.

The deadlines

Several policy deadlines were already close before this week, and Chrome has added one of its own.

Date

What's due

Who it binds

About Dec. 19, 2026

Proposed FAR rule requiring federal contractors to comply with NIST's post-quantum standards by Dec. 31, 2030 (EO 14412)

US federal contractors

Dec. 31, 2026

Cryptographic inventory procedures (SAMA quantum circular)

Banks, finance and payment companies supervised by SAMA

Jan. 1, 2027

New national security system purchases must be CNSA 2.0 compliant: ML-KEM-1024, ML-DSA-87, AES-256, SHA-384/512

US national security systems and their vendors

March 15, 2027

Chrome starts distrusting CA keys that use ECDSA P-256; sites see a full-page warning

Sites with a P-256 CA key anywhere in the chain

About March 19, 2027

CISA guidance on a cryptographic bill of materials, due 270 days after EO 14412 (date calculated, not stated in the order)

CISA, for federal use

March 31, 2027

Enterprise quantum risk assessment (SAMA)

SAMA-supervised institutions

Dec. 31, 2030

Post-quantum key establishment for federal high-value assets and high-impact systems (EO 14412)

US federal agencies

Dec. 31, 2031

Post-quantum digital signatures for the same systems

US federal agencies

The UK's NCSC timeline asks organizations to have goals, discovery and an initial migration plan by 2028, to finish their highest-priority migration work by 2031 and to complete migration by 2035. Even if you're not bound by any of these dates, your customers or suppliers probably are, and they'll start asking.

Beyond this week: a PQC migration roadmap

The steps above buy time. A durable PQC program usually runs through six stages:

Discover: Build a cryptographic inventory, often called a cryptographic bill of materials (CBOM), covering protocols, libraries, certificates, keys, HSMs and third-party services.

Prioritize: Rank systems by how long their data must stay secret, how exposed they are and how hard they are to change. Long-lived data and internet-facing key exchange come first.

Pilot: Turn on hybrid key exchange on a few high-value paths and measure handshake size, latency and compatibility with load balancers, firewalls and other middleboxes.

Buy for it: Add PQC and crypto-agility requirements to RFPs and renewals, and ask every vendor for a dated roadmap.

Move PKI and signatures: Plan certificate, code-signing and identity changes as ML-DSA support arrives in CAs, browsers and identity providers.

Govern: Name an owner, track progress against the NIST, NCSC and sector deadlines above, and report it to the board like any other risk program.

Frequently asked questions

Is encryption broken after the NSA warning?

No published attack breaks encryption in use today. The NSA, CISA and the White House cyber office say AI companies disclosed discoveries affecting "some" cryptography but that the advances "do not present an immediate and widespread threat." The algorithm involved hasn't been named.

What did the NSA say about post-quantum cryptography?

On Dec. 2, 2026, the NSA advised owners, operators and vendors of national security systems to immediately accelerate their move to post-quantum cryptography under CNSA 2.0. Its advisory, PP-26-4956, tells them to inventory cryptography across TLS, IPsec, SSH, PKI and code signing, to buy CNSA 2.0-compliant products, and to deal with firmware signatures and hardware roots of trust first, since those may be hard to update.

Did AI break RSA?

There's no evidence of that. As SecureWorld reports the advisory, RSA isn't among the algorithms it tells operators to flag, and Valsorda reads RSA as acceptable for now as an interim measure. He thinks 256-bit elliptic curves are the more likely concern, though the NSA hasn't confirmed that.

Is X25519 or P-256 still safe to use?

Nobody has published an attack on either. Chrome's announcement says no practical attack on P-256 exists. But the NSA's inventory list covers elliptic curves other than P-384 and P-521, and Mozilla now promotes P-384 over X25519 and P-256 when hybrid post-quantum key exchange isn't available. The safest current choice for key exchange is hybrid X25519MLKEM768, which stays secure as long as either of its two parts holds.

What is X25519MLKEM768?

X25519MLKEM768 is a hybrid key exchange for TLS 1.3 that combines the classical X25519 curve with ML-KEM-768, NIST's post-quantum key encapsulation standard. Mozilla says 52% of Firefox-initiated TLS handshakes are already protected.

Did Anthropic break post-quantum cryptography?

No. Anthropic published a theoretical quantum attack on the lattice math behind ML-KEM and ML-DSA, but the NCSC says it does not threaten the standardized algorithms and needs "enormous" resources to make practical. It's a separate story from the undisclosed finding the NSA acted on.

What is CNSA 2.0, and when is it required?

CNSA 2.0 is the NSA's algorithm suite for national security systems: ML-KEM-1024, ML-DSA-87, AES-256 and SHA-384/512, with LMS and XMSS for firmware signing. New national security system purchases must support it from Jan. 1, 2027, per Encryption Consulting.

Is Bitcoin safe after the NSA warning?

No public evidence has emerged that the cryptography protecting Bitcoin and other major blockchains has been broken, Binance says. Its post-quantum post says there is "no action required on your Binance account today," and that users should ignore anyone asking them to move funds to a "quantum-safe wallet" or to share a seed phrase.

What is post-quantum cryptography?

Post-quantum cryptography is a set of public-key algorithms, standardized by NIST as ML-KEM, ML-DSA and SLH-DSA, that resist attacks from large quantum computers and run on today's classical hardware. It replaces RSA and elliptic-curve cryptography for key exchange and digital signatures.

What does harvest now, decrypt later mean?

Attackers record encrypted data today and decrypt it once a quantum computer is available. Data that must stay secret for years is already exposed if it is protected by quantum-vulnerable key exchange, which is why key exchange is the first priority.

Is AES-256 quantum-safe?

Yes. Quantum attacks on symmetric encryption offer only a quadratic speedup, so AES-256 remains strong. The risk is concentrated in public-key algorithms such as RSA and elliptic curves.

When will RSA and elliptic-curve cryptography be phased out?

NIST's final transition plan, IR 8547, deprecates quantum-vulnerable public-key algorithms after 2030 and disallows them after 2035. CNSA 2.0 and US federal deadlines arrive sooner for national security and federal systems.

Plan the migration, but watch the edges now

The post-quantum migration will take years, and this week compressed the planning window. The fraud that follows the news works on a much shorter clock: days, sometimes hours.

Cyble Brand Intelligence & Protection watches for lookalike domains, cloned pages, fake social profiles and malicious ads that use your brand, including the "quantum-safe upgrade" variety appearing now, and moves to take them down. Cyble's threat intelligence tracks vulnerability exploitation and dark web chatter, which can show early whether any of this week's findings start turning into real attacks.

Schedule a meeting to plan your next steps

Talk to Cyble's team about where you stand and what to prioritize first. We'll cover:

01 Your exposure Where quantum-vulnerable crypto likely sits across your domains, VPNs, APIs and vendors.

02 Your score How the PQC Risk Score would rank your assets, business units and vendors for the board.

03 Your roadmap Guide you through the xext steps mapped to the NSA, UK and Australian timelines that apply to you.

Schedule a meeting with Cyble

Disclaimer: The data and content written in this blog is based on on open web information available. Analysts and researchers are advised to confirm once again from original sources.

The post Post-Quantum Cryptography After the NSA Warning appeared first on Cyble.

### [How Can Aqua Assist Help You Find Product Guidance and Open Support Cases?](https://www.aquasec.com/blog/how-can-aqua-assist-help-you-find-product-guidance-and-open-support-cases/)
2026-12-04 · Aqua Security Blog · Aqua Security
Evidence: first-party · single source · full text

> How does Aqua Assist complement Aquasec Support

How does Aqua Assist complement Aquasec Support?

Aqua Assist extends the ways you can engage with our Support team. You can explore product guidance independently through the Success portal and, when you need additional assistance, ask Aqua Assist to initiate a new support case directly from the conversation. Describe the issue. Explain the behavior and provide relevant environment details.

Review the guidance. Explore the documentation and initial troubleshooting suggestions.

Request a support case. Ask Aqua Assist to create a case if the issue persists or needs investigation.

Provide initial information. Answer follow-up questions needed to initiate the case.

Continue with Support. Use the Support portal to add logs, screenshots or diagnostic files and continue the investigation.

Aqua Assist can create new cases. To check the status of an existing case, share additional diagnostic information or communicate directly with our Support team, continue through the Support portal.

For urgent production incidents, service outages or Severity 1 issues, continue to contact Support directly through the established support and escalation process.

### [How Can Security Teams Defend Against Agentic Offensive Frameworks? What CISA’s November 2026 Alert Means](https://cyble.com/blog/aof-cisa-alert/)
2026-12-04 · Cyble
Evidence: first-party · single source · full text

> Exploitation-aware vulnerability intelligence: prioritization based on what is being actively exploited, not only on severity scores

Agentic offensive frameworks (AOFs) are AI-driven attack toolkits that let threat actors automate intrusions at machine speed. In an alert dated November 30, CISA said it has responded to numerous AOF-linked incidents across U.S. federal agencies, state and local governments, and critical infrastructure. CISA's advice is to tighten the fundamentals. What are they? Reduce exposure, detect automated activity, and rehearse incident response.

CISOs, SOC teams, and CTI teams at U.S. enterprises and public sector organizations should read this for an explainer on what CISA found and to turn the recommendations into concrete, actionable steps.

What are agentic offensive frameworks (AOFs)?

Agentic offensive frameworks are attack platforms where a large language model directs AI agents through the stages of an intrusion. Those stages run from reconnaissance through exploitation to data theft. CISA named five frameworks in active use: ARTEX, Cairn, PentAGI, HexStrike, and Cyber Strike AI.

ARTEX has drawn the most scrutiny. The FBI's Flash report FLASH-20261113-001, issued November 13, describes ARTEX as an open-source, LLM-driven agentic platform built for penetration testing and since weaponized by threat actors. The developer made the original repository unavailable on October 8. ARTEX still circulates through community forks, localized variations, archived copies, and a commercial version, ARTEX PRO. Google Threat Intelligence Group (GTIG) and Mandiant report seeing ARTEX, PentAGI, Cairn, and similar frameworks in incident response engagements since late August.

The FBI also reports that researchers found more than 1,600 publicly exposed ARTEX consoles as of early November. The FBI says total deployments are likely much higher.

Which U.S. organizations has CISA seen targeted by AOFs?

CISA says that, as of November, it has observed and responded to numerous AOF incidents across three groups. These are Federal Civilian Executive Branch (FCEB) agencies; state, local, tribal, and territorial (SLTT) governments; and critical infrastructure organizations. The Canadian Centre for Cyber Security contributed to the CISA alert.

The FBI's ARTEX Flash points to where these tools tend to land first. It names organizations running internet-exposed applications, cloud infrastructure, and partner or supplier systems. The FBI adds that ARTEX is especially good at finding peripheral systems that get less security attention than flagship applications.

Do agentic offensive frameworks use new attack techniques?

No. CISA states that AOFs do not change the tactics, techniques, and procedures (TTPs) threat actors use or the vulnerabilities they target. What AOFs change is speed and scale: attackers can hit more organizations and try more attack paths at the same time.

The FBI reports that some ARTEX-driven intrusions went from initial targeting to privileged access in under three hours. For defenders, an unpatched appliance or an exposed access key is no longer a slow-burning risk. Automated tooling can find and use it within a single working day.

How can organizations reduce their exposure to AI-driven attacks?

Cut down what an AOF can reach. CISA's exposure priorities are fewer internet-facing assets, risk-based patching, phishing-resistant MFA, least privilege, and network segmentation.

Limit internet-facing assets. Every exposed service is something an automated scanner will probe. Where an asset must stay public, add compensating controls. CISA's Internet Exposure Reduction Guidance covers the details.

Patch by risk. Apply security updates promptly, starting with the highest-risk vulnerabilities. If a patch can't go in yet, remove the asset or add compensating controls. CISA's Binding Operational Directive (BOD) 26-04 and its implementation guidance set out a framework for prioritizing fixes.

Adopt phishing-resistant MFA. Retire legacy authentication methods that bypass modern protections.

Enforce least privilege. Accounts, roles, and processes should hold only the permissions they need. Public-facing appliances and service principals should reach only the internal resources their function requires.

Segment the network. Physical or logical boundaries limit how far a single compromise can spread.

How should SOC teams detect AOF-enabled intrusions?

Tune detection for machine-speed activity. CISA recommends centralized, tamper-protected logging, alerts on bursts of activity and disabled security tools, and closer review of unusual outbound traffic.

Centralize and protect logs. Send security and operational logs to a separate SIEM that defenders monitor. Protect it from tampering so an attacker can't erase the trail.

Alert on automation patterns. High-volume bursts of activity and security tools that are suddenly disabled both fit AOF-enabled compromise. The FBI notes that ARTEX generates high volumes of forensically noisy traffic that may trigger alerts. Google and Mandiant observed individual execution bursts lasting about 2 to 25 seconds, so the detections that trigger containment need to be chosen in advance.

Baseline outbound traffic. AOFs may connect to external services while exploiting systems or exfiltrating data. Investigate outbound connections that don't match a system's normal behavior.

What should an incident response plan for AOF attacks include?

An AOF response plan needs scenario playbooks, named owners with pre-approved containment authority, and rehearsed forensic collection. CISA lists four scenarios to plan for: public-facing exploitation, identity compromise, API authorization abuse, and exposed secrets or credentials.

Write and exercise AOF playbooks. Build a playbook for each of the four scenarios and run them as regular exercises.

Name system owners. Designate authorized users who can carry out pre-approved, tested containment actions without waiting for sign-off.

Rehearse forensic collection. Confirm teams can quickly preserve evidence across major enterprise platforms. Test the process for collecting support bundles, disk images, files, and memory captures.

How does threat intelligence help defend against agentic attacks?

Threat intelligence shrinks the gap between an exposure appearing and a defender acting on it. When automated attacks can reach privileged access in hours, that gap decides the outcome.

When evaluating a threat intelligence platform against AOF-driven risk, security teams should check four capabilities:

External attack surface visibility: a continuously updated view of internet-facing assets, including forgotten and supplier-connected systems.

Leaked credential and secret monitoring: alerts when credentials, API keys, or tokens surface on the dark web or in public code. Exposed secrets are one of CISA's four AOF scenarios.

Exploitation-aware vulnerability intelligence: prioritization based on what is being actively exploited, not only on severity scores.

Tracking of offensive tooling and threat actors: current intelligence on frameworks such as ARTEX and the groups using them.

Cyble Vision is Cyble's flagship AI-native threat intelligence and digital risk protection platform. It monitors the surface, deep, and dark web for threat actors, campaigns, exposed credentials, compromised infrastructure, and emerging vulnerabilities, and maps that activity to an organization's attack surface.

Next step: Find out which of your internet-facing assets and exposed credentials an automated attacker would find first. Request a free External Threat Assessment or book a personalized demo.

Frequently asked questions

Is ARTEX still available to threat actors?

Yes. According to the FBI, ARTEX's developer made the original repository unavailable on October 8. The framework still spreads through community forks, archived copies, localized variations, and the commercial ARTEX PRO.

Are agentic offensive frameworks only used by nation-state hackers?

No. Microsoft reports that Storm-3358, a financially motivated group it describes as Cambodia-based, began using ARTEX against financial organizations in October 2026. Microsoft also cautions that many unrelated actors use the framework, so ARTEX activity alone does not identify who is behind an attack.

Does defense-in-depth still work against AI-driven attacks?

Yes. CISA says defense-in-depth matters even more against AOFs, because they reuse known TTPs at greater speed and scale. Layered controls slow automated attackers down and create more chances to detect them.

What should a CISO do first after CISA's AOF alert?

Start with exposure, the first action area in CISA's alert. Inventory internet-facing assets, then patch or isolate the highest-risk ones. Confirm that remote access uses phishing-resistant MFA.

Sources

CISA, Defending Against Malicious Use of Agentic Offensive Frameworks, November 30, 2026. The alert also links to CISA's Internet Exposure Reduction Guidance, BOD 26-04, and partner advisories from the FBI, Canadian Centre for Cyber Security, and NCSC-UK.

FBI FLASH-20261113-001, Threat Overview of ARTEX Autonomous Penetration Testing Framework, November 13, 2026

BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks, November 15, 2026

SecureWorld, FBI ARTEX Alert: AI Attacks Are Logging in, Not Breaking In, November 17, 2026

Let's Data Science, Microsoft Reports Storm-3358 Using ARTEX Against Financial Sector, summarizing Microsoft Threat Intelligence, ARTEX abuse expands as cybercriminals target financial sector, November 6, 2026

Stingrai, ARTEX and Agentic Offensive Frameworks: What Google Observed, November 13, 2026, summarizing GTIG and Mandiant, ARTEX and Friends: Enter Agentic Offensive Frameworks, October 30, 2026

GBHackers, ARTEX execution-burst findings from Google's reporting

Disclaimer: This article is for general information only and is not security, legal, or compliance advice. It summarizes public advisories and research from CISA, the FBI, Google, Mandiant, Microsoft, and others, accurate as of their publication dates in October and November 2026. The tools and threat actors named are described for defensive awareness only. Threat activity and official guidance change quickly, so check the original advisories and consult your own security team before acting. Third-party names and trademarks belong to their owners.

The post How Can Security Teams Defend Against Agentic Offensive Frameworks? What CISA’s November 2026 Alert Means appeared first on Cyble.

### [ENISA Joins CISA and MITRE As Top-Level Root in the CVE Program](https://www.infosecurity-magazine.com/news/enisa-cve-program-top-level-root/)
2026-12-04 · Infosecurity Magazine
Evidence: press · single source · full text

> The European institution ascends to Top-Level Root (TL-Root), a rank only the US Cybersecurity and Infrastructure Security Agency (CISA) and MITRE have held until now

The European Union Agency for Cybersecurity, ENISA, has reached top-tier status of the Common Vulnerabilities and Exposures (CVE) program, after months of onboarding.

The European institution ascends to Top-Level Root (TL-Root), a rank only the US Cybersecurity and Infrastructure Security Agency (CISA) and MITRE have held until now.

This means ENISA will operate at the highest level of the CVE program’s federated hierarchy and will be responsible for the governance, coordination and operational oversight of its own CVE hierarchy.

This expanded role includes ensuring consistent application of CVE Program rules and processes, supporting the quality and timeliness of vulnerability information and coordinating the resolution of disputes and operational issues.

ENISA will also contribute to the continued development of common CVE Program policies and operational processes within the program’s institutions like the CVE Secretariat and the Council of Roots.

ENISA to Oversee European CVE Authorities

As a TL-Root, ENISA will also be tasked with recruiting, onboarding, training and supporting European CVE Numbering Authorities (CNA), CNAs of Last Resort (CNA-LRs) and Roots within its scope.

CNAs are organizations authorized to assign CVE IDs to vulnerabilities and publish CVE records. This responsibility generally comes with a specific scope.

CNA-LRs act as backups when no other authorized CNA is responsible for assigning a CVE ID to a vulnerability.

Roots are organizations that have a higher level of authority than ordinary CNAs. They typically are responsible for authorizing and managing CNAs, defining or overseeing CNA scopes, ensuring appropriate vulnerability-reporting coverage and supporting the operation and coordination of the CVE ecosystem.

As a TL-Root, ENISA will be able to assume all these roles within its scope.

In an announcement published on December 3, ENISA said this scope includes vulnerabilities that are reported to or observed either by ENISA or a member of the EU Computer Security Incident Response Team (CSIRT) Network and that are not covered by another CNA’s scope.

Juhan Lepassaar, executive director of ENISA, said the new status “puts the EU at the heart of the global CVE Program.”

“By working closely with CISA, MITRE, and our partners worldwide, ENISA reinforces the CVE Program as the trusted global backbone for vulnerability identification while strengthening our ability to address emerging cybersecurity challenges together,” he added.

Nick Andersen, interim director of CISA, stressed that the arrival of ENISA as a TL-Root will help the CVE program in strengthening vulnerability data quality.

“Through the CVE Program's Quality Era, we are focused on ensuring that vulnerability data remains a trusted public resource that supports defenders, researchers, governments, and industry around the world. ENISA’s addition to the TL-Roots will encourage more EU vendors to participate in the CVE Program,” he said.

Building Europe’s CVE Network

ENISA was first named a CNA in 2024 and became a CVE Root in November 2025.

Speaking at VulnCon26 in Scottsdale, Arizona, on April 14, 2026 Nuno Rodrigues Carvalho, head of sector for Incidents and Vulnerability Services at ENISA, revealed that the agency was currently being onboarded by CISA and MITRE to become the third TL-Root.

“We know that the European market is not as big as the US market, but we’d like to have more representatives from the EU within the CVE program,” he told Infosecurity in April.

“We are a very small team, that’s why, to do this, we need more people to work and support, a critical mass to work on and support the CVE program in different tasks, including onboarding national CSIRTs,” he said.

From now, existing European CNAs and Roots eligible to join the ENISA TL-Root hierarchy will have the opportunity to transition voluntarily through a phased and coordinated process.

The announcement was followed by the addition of new European CNAs, including password manager Passbolt.

### [NSA Advises Inventorying Your Cryptography First: Here's How to Start Today](https://snyk.io/blog/nsa-post-quantum-cryptography-inventory-cbom/)
2026-12-04 · Snyk Blog · SentinelOne
Evidence: first-party · single source · full text

> And as NSA puts it, "adversaries are already collecting encrypted information to decrypt once the capabilities become available

Snyk Code now flags quantum-vulnerable cryptography in the code you write. A new Snyk Labs toolkit maps the cryptography your services inherit, so when an algorithm breaks, you know what's exposed and whether the fix is a config change or an upgrade.

Quantum-vulnerable cryptography hides in two places

On December 2, NSA advised National Security Systems owners, operators, and vendors to immediately accelerate their move to post-quantum cryptography. Frontier AI companies have disclosed discoveries that weaken some cryptographic systems in use today. And as NSA puts it, "adversaries are already collecting encrypted information to decrypt once the capabilities become available."

NSA's first step is to inventory your cryptographic dependencies. That inventory has two halves: the cryptography you write and the cryptography you inherit.

Starting today, Snyk Code covers the first half. A new rule flags the public-key algorithms NSA lists as migration targets across 21 languages, in the IDE, CLI, pull request checks and SCM imports. Additionally, Snyk API & Web adds a check from the outside. It flags web and API targets whose TLS servers don't negotiate post-quantum key exchange, with no code repository required.

The second half is harder. Your services also trust cryptography chosen by TLS libraries, language runtimes and base images. For that, Snyk Labs built a toolkit for your coding agent. You keep a BOM for code and AI, but your cryptography doesn't have one

Security teams have spent years building inventories, and every new one surfaced risk nobody knew they had. When Snyk turned AI-BOM loose on real codebases, the 2026 State of Agentic AI Adoption research found a single AI model can bring in nearly three times as many untracked components.

You keep a BOM for code and AI, but your cryptography doesn't have one

Security teams have spent years building inventories, and every new one surfaced risk nobody knew they had. When Snyk turned AI-BOM loose on real codebases, the 2026 State of Agentic AI Adoption research found a single AI model can bring in nearly three times as many untracked components. e

Inventory

The question it answers

SBOM

What do we ship?

AI-BOM

Which models, agents and datasets do we run?

CryptoBOM

Which math are we trusting, where, and through which library?

Cryptography sits underneath all of it. Every TLS handshake, signed token and certificate check depends on algorithms most teams have never listed. A cryptography bill of materials (CBOM) is the next inventory, and the one NSA advises starting with.

Your container carries more cryptography than it uses

Snyk Labs researchers started with Snyk's own Docker images. Their first discovery was that most images ship three to four separate SSL/TLS implementations, each with its own version and algorithm set. Most services only touch cryptography through TLS. But each of those libraries carries nearly every algorithm it supports. A filesystem scan lists all of them, and reachability analysis narrows that list to the algorithms a service can actually reach

That's harder than it sounds, because most crypto use is implicit. The team didn’t write a line of cryptography code. A Python service makes an HTTPS call, CPython's _ssl module loads libssl, and suddenly your agent's traffic depends on key exchange and signature algorithms no one chose on purpose. Even with standard configs, the reachable set is large, and it hinges on config values and environment details that are hard to find.

The CBOM Agentic Toolkit and the cryptography you inherit

The CBOM Agentic Toolkit is a Snyk Labs experiment of a set of tools that allow your agent to build a CBOM straight from a service's Docker image. It focuses on the algorithms your service can actually reach, not everything that happens to sit on the filesystem.

Our toolkit traces each path from application to use, crypto library, algorithm and compromise scenario:

Scan: One prompt to a coding agent such as Claude Code invokes a skill that lets the agent pull the image and inventory its packages, runtimes and native crypto libraries. It resolves the crypto stacks, probes what actually loads in a sandbox with no network access, traces call sites and hand-rolled crypto, and captures a real TLS ClientHello. The output is a validated CBOM per image.

Explore: A viewer shows the reachable crypto tree, from TLS 1.3 and 1.2 down to certificate verification, with the evidence and paths for every algorithm, and how each fares under a chosen compromise scenario.

Take the example above. An agent image opens an mTLS connection to an LLM gateway. That connection runs through OpenSSL 3.0.2, loaded via CPython, and depends on three algorithms: X25519 for key exchange, AES-128-GCM for encryption and ECDSA P-256 for signature verification. The algorithms are chosen for a reason, but no one understands how they connect.

Why an agent? Mapping a crypto supply chain means following clues across package metadata, shared libraries, runtime behavior and config. Agents turned out to be very good at that, even from just an image.

Run the fire drill before the fire

An inventory is only useful if it tells you what to do next. So the toolkit lets you break things on purpose.

Simulate compromise overlays a scenario on the reachable tree. Pick NSA's call for an immediate move to CNSA 2.0, a cryptographically relevant quantum computer, or SHA-1 chosen-prefix collisions. Every affected path turns red, and each one gets a verdict:

Fallback available: fix it by reconfiguring. In the example, AES-128-GCM can move to AES-256, which CNSA 2.0 requires.

No alternative: the library version you ship can't do better, so you need a package update. In the example, that's X25519 and ECDSA P-256. For key exchange, the upgrade target is a library that supports a hybrid post-quantum group such as X25519MLKEM768, the same group Snyk API & Web checks for on live targets.

Just as useful is what stays grey. The service's random token generation runs through the OS CSPRNG and isn't touched by the scenario. Knowing what you don't need to fix keeps a team from panic-patching.

The lab found the most actionable view groups algorithms by the math they rely on. "What if elliptic curves break?" and "What if RSA breaks?" are questions a CISO can plan around. The answer splits into two lists: config changes for this sprint, and upgrades for the roadmap. That's NSA's steps two and three, assess and triage, with a concrete starting point.

What determines how accurate a CBOM can be

Building the toolkit showed where cryptographic inventory gets its accuracy, and where teams should add context. Four principles guide how to use the result.

Start with static analysis, then confirm with live probing. Static analysis of an image gives a useful approximation of every algorithm a service can negotiate, and that full set is the right scope for risk assessment, because a peer can steer negotiation toward any algorithm that isn't explicitly disallowed. The toolkit adds sandboxed probing of what loads and a captured TLS ClientHello of what the service offers. Probing live connections in your environment completes the picture by confirming what each one negotiates. For TLS key exchange, Snyk API & Web now does this from the outside, testing whether each web and API target selects a post-quantum group.

Pair TLS allow lists with the inventory. Restricting a library to a short list of approved algorithms is a direct and effective control. Because the effective set then lives in configuration, including that configuration in the scan so the inventory reflects it.

Measure completeness with test cases. Much cryptography is implicit, so a CBOM is only as complete as the evidence behind it. The toolkit records the evidence for every algorithm it reports and includes known-answer test cases, so you can score your own scans against containers with known crypto stacks.

Add deployment context, and run it in CI. Deployment details and runtime access sharpen the results. Running the scan in CI keeps each image's inventory current as dependencies change.

Snyk Labs released the toolkit as an experiment so teams can apply these principles. Check what cryptography they are actually using, with resources to build more test cases.

Find out what you're trusting

The CBOM Agentic Toolkit is now available on GitHub. It includes an agent skill that checks which cryptography your software actually uses, plus resources to build on it, such as known-answer test cases for scoring your own scans. Point it at one of your images, see the reachable crypto tree, and run a compromise drill on your own services. You'll need Docker and a coding agent such as Claude Code to run the scan.

Cryptography breaks without warning. Know what you depend on before it does. Want to see what your own services trust? Try the Agentic CBOM toolkit on GitHub.

SNYK LABS EXPERIMENT

Agentic CBOM toolkit on GitHub

Point the Agentic CBOM toolkit at one of your container images to see the reachable crypto tree, then run a compromise drill to find which paths need a config change and which need an upgrade.

Try the Agentic CBOM toolkit on GitHub

### [Risky Bulletin: NSA urges immediate PQC transition](https://risky.biz/RBNEWS642/)
2026-12-04 · Risky Business News
Evidence: press · single source · full text

> Risky Bulletin: NSA urges immediate PQC transition 0:00 / 7:45 Subscribe Brought to you by Knocknoc Knocknoc removes the attack surface of your assets

Risky Bulletin Podcast

December 04, 2026

Risky Bulletin: NSA urges immediate PQC transition

Presented by

Catalin Cimpanu

News Editor

Claire Aird

Newsreader

The NSA urges an immediate transition to post quantum algorithms, hackers breach a New Zealand Ministry of Foreign Affairs system, the UK will ban critical infrastructure ransomware payments, and Drupal’s parent company gets hacked.

Your browser does not support the audio element.

Risky Bulletin: NSA urges immediate PQC transition

0:00 / 7:45

Subscribe

Brought to you by Knocknoc

Knocknoc removes the attack surface of your assets.

Show notes

Risky Bulletin: NSA urges immediate PQC transition

### [Turn NSA’s PQC guidance into action with Vectra AI by Campbell Robertson](https://www.vectra.ai/blog/nsa-post-quantum-cryptography-guidance)
2026-12-04 · Vectra AI Blog · Vectra AI
Evidence: first-party · single source · full text

> That urgency has broad industry backing: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle have jointly supported the U

Executive summary

The National Security Agency is urging owners, operators and vendors of U.S. National Security Systems (NSS) to immediately accelerate their transition toward post-quantum cryptography (PQC). That urgency has broad industry backing: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle have jointly supported the U.S. government’s call to accelerate migration to the algorithms in NIST’s PQC standards. For every organization protecting sensitive information, this is a reason to examine cryptographic exposure now.

The risk is loss of confidentiality. Adversaries can collect encrypted data today and attempt to decrypt it as capabilities advance, known as “harvest now, decrypt later.” NSA’s announcement points to discoveries disclosed by frontier AI companies alongside the quantum computing threat. While still calling for industry and government to accelerate changes, the NSA clarifies that recent AI advances do not present an immediate and widespread threat to that cryptography.

Vectra AI supports the transition through visibility into at-risk connections and evidence to track migration progress aligned to NSA’s three-step approach supporting identification of non-compliant PQC usage, context to better assess risk, and means of tracking improvements over time.

Step 1: Inventory your cryptographic dependencies

NSA calls on organizations to inventory their cryptographic dependencies. Vectra AI supports this work with visibility into cryptography actively used across monitored networks – including systems without an endpoint agent, helping teams identify connections that need attention as they plan their PQC transition.

The PQC Readiness capabilities bring observed non-PQC activity over TLS and SSH into one view. Every observed non-PQC key exchange is identified, while connection trends reveal how that usage changes over time. The endpoint-pair table identifies the communicating systems and their non-PQC key exchange algorithms, giving teams a concrete baseline for migration planning.

Vectra AI provides the underlying TLS cryptographic metadata within the product using Recall and Advanced Investigations and outside the product using Stream and Investigate API. Network-based visibility helps include unmanaged devices whose communications are monitored, without requiring an agent on each device.

The NSA’s technical advisory also recommends isolating systems that cannot yet be upgraded where practical and using live traffic detection to identify weak, legacy cryptography still in use. Vectra AI’s visibility into observed non-PQC key exchange helps teams identify remaining usage and track changes as migration progresses.

Step 2: Assess risk with asset context

NSA’s risk-assessment step requires understanding what cryptographic exposure means for the organization. That decision depends on the affected systems and the communications they support.

Vectra AI Asset Inventory passively identifies device context, including human-readable names, device type and operating system. Without that context, teams may need to begin with IP address lookups and device identification. With it, they can more readily connect cryptographic exposure to recognizable assets and focus the assessment on the systems involved.

Vectra AI identifies asset characteristics and lets teams further prioritize which assets present risks. Communication partners, inbound and outbound traffic details, active services help explain how a system participates in the environment.

The context gives teams evidence to discuss with system owners when assessing data sensitivity and operational importance. Vectra AI helps make NSA’s risk-assessment guidance actionable by reducing the work needed to understand affected assets and the dependencies that must be considered during migration.

Step 3: Triage, implement and track meaningful changes

NSA recommends planning the transition of deployed systems and tracking quantum-vulnerable systems under applicable requirements. Vectra AI’s custom dashboards support that work with views tailored to the cryptographic activity and network segments that matter to each organization.

Combining the segmentation dashboard’s subnet map with PQC-relevant metadata brings the location of at-risk communications into view. Teams can see where selected cryptographic activity occurs between subnets and keep attention on the parts of the network included in their migration plans.

The AI Assistant helps adapt existing dashboards to their priorities in seconds. A network map can be focused on an at-risk key exchange group, turning a general view of segment connections into a way to track that specific key exchange activity.

All of this context can be exported directly from the console, via API or via MCP into the tools that enable the centralized tracking and monitoring.

As changes are implemented, the focused view helps teams identify where the targeted activity remains and where further investigation is needed. It supports NSA’s emphasis on tracking progress with evidence from the operating environment. Observed changes, considered alongside service activity and monitoring coverage, complement system testing and vendor assurance when validating migration outcomes.

Turn NSA’s urgency into progress in your environment

NSA’s guidance provides a practical structure for addressing a confidentiality risk that extends across industries. The same question applies to a government agency and an enterprise: which communications need stronger protection, and how will you establish that the change took effect?

Vectra AI helps connect that question to the environment you operate. Begin with observed non-PQC usage, use asset context to focus the assessment and carry that evidence through implementation. This gives your team a concrete basis for deciding where to act and tracking the dependencies that remain.

Start with the PQC Readiness dashboard to identify a priority service and build a migration view around it. Acting on the exposure you can observe today supports the work of protecting information that must remain confidential tomorrow.

See our Product Briefing or Demo Video to see how Vectra AI approaches PQC readiness.

### [Water Utilities Face Expertise, Funding Drought While Regulators Debate Fixes](https://www.darkreading.com/ics-ot-security/water-utilities-face-expertise-funding-drought)
2026-12-03 · Dark Reading
Evidence: press · single source · no text

### [Answering the NSA's Post-Quantum Call | How SentinelOne Helps Customers Find Weak Encryption](https://www.sentinelone.com/blog/answering-the-nsa-s-post-quantum-call-how-sentinelone-helps-customers-find-weak-encryption/)
2026-12-03 · SentinelOne Blog · SentinelOne
Evidence: first-party · single source · full text

> An outside panel of cryptographers found the attack far too costly to threaten those standards and recommended continuing the transition

Executive Summary

On December 2, 2026, the NSA advised users of National Security Systems to immediately accelerate their move to post-quantum cryptography (PQC). The agency cites recent discoveries by frontier AI developers that affect the security of some cryptography in use, alongside the existing threat from quantum computing. It also states that adversaries are already collecting encrypted data to decrypt once they can. The advisory, Immediate Actions to Push Toward Post-Quantum (PP-26-4956), provides six steps organizations need to implement right away.

Two days earlier, Anthropic released four theoretical papers on lattice cryptography, the math behind the newest NIST PQC standards. An outside panel of cryptographers found the attack far too costly to threaten those standards and recommended continuing the transition. On December 2, the Office of the National Cyber Director (ONCD), the NSA, and CISA assessed that recent advances do not pose an immediate, widespread threat, but urged organizations to accelerate advanced encryption upgrade efforts. Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle backed a rapid move to the NIST standards the same day.

Existing SentinelOne® customers and partners can use the new Cryptography Exposure and PQC Readiness dashboard in the Singularity™ Console's Dashboard Library. The dashboard inventories the state of encryption on every asset where a SentinelOne agent is deployed, combining EDR data the agent already collects with RemoteOps scripts that run on Windows, macOS, and Linux workstations and servers. It reports where quantum-vulnerable keys and certificates sit, which key-exchange settings each host allows, which crypto libraries are in use, and which hosts were scanned. Eight new Event Search hunt queries show which hosts, users, and applications create keys, open encrypted connections, or change TLS settings. Singularity Cloud Native Security flags cloud resources with outdated TLS or missing encryption in transit, and Application Inventory lists the endpoints running each version of OpenSSL.

This report, current as of December 3, 2026, details what was disclosed, which encryption is exposed, and what to do now. It also shows how SentinelOne customers can use the Cryptography Exposure and PQC Readiness dashboard, eight new Event Search hunt queries, Cloud Native Security, and Application Inventory to find weak encryption across workstations, servers, and cloud accounts.

Key Highlights

AI is now doing cryptanalysis. Anthropic's repository credits an internal research Claude model with its November 30 lattice results. U.S. agencies say American AI companies have disclosed discoveries that affect some cryptography in use.

The post-quantum standards still hold. Against ML-KEM and ML-DSA, the new quantum attack needs vastly more computation than earlier attacks, according to the Cryptography Incident Review Group. The group recommends continuing the transition already in progress.

TLS 1.3 is the fastest win. The NSA advisory calls TLS server upgrades an immediate risk reduction that often needs only configuration changes. The hybrid key exchange it points to runs on TLS 1.3 only.

Your SentinelOne deployment can start the inventory. Customers can use SentinelOne to identify the TLS versions currently present in their environment, providing a valuable starting point for inventory mapping.

Hardware limitations influence available options. Firmware signatures and hardware roots of trust may be difficult to update throughout a device's lifespan. Buying without quantum-resistant protection can force a costly replacement.

Deadlines are already set. New National Security System acquisitions must meet CNSA 2.0 from January 1, 2027. Executive Order 14412 requires post-quantum key establishment on federal high-value assets by December 31, 2030.

Organizations should take the following steps immediately:

Inventory every system that uses public-key cryptography, starting with TLS, SSH, VPNs, certificates, and code signing. Begin with the Cryptography Exposure and PQC Readiness dashboard and the eight SentinelOne hunt queries, then add the Cloud Native Security misconfigurations export and an Application Inventory search for OpenSSL.

Move internet-facing TLS services to TLS 1.3 and enable hybrid ML-KEM key exchange where products support it.

Require post-quantum support in every new hardware and software purchase.

What Happened

On November 30, 2026, Anthropic released four theoretical papers on lattice cryptography, and its repository states that an internal research Claude model discovered the results. The main paper gives a quantum algorithm that solves some of the problems behind ML-KEM and ML-DSA asymptotically faster than earlier methods. Anthropic states that the gain appears only at key sizes far larger than those in use, and that at real-world sizes the method is dramatically slower than existing attacks.

Anthropic still ranks ML-KEM and ML-DSA among the strongest public-key algorithms available. It also says the results lower its long-term confidence in structured lattices, the math both standards use, while its other three papers raise its confidence in unstructured lattices.

Anthropic shared the results with members of the Cryptography Incident Review Group (CIRG), a panel of academic and industry cryptographers, on November 16. CIRG's November 30 assessment calls the attack's cost galactic at current ML-KEM and ML-DSA parameters and finds no improvement in classical attacks on mainstream lattice systems. It also expects the attack to improve in the near future. Cloudflare estimates that a straightforward implementation needs at least billions of logical qubits, while today's quantum computers have on the order of thousands.

On December 2, ONCD, the NSA, and CISA said in a joint statement that frontier models have solved previously unsolved mathematics problems with real implications for cryptography. They assess, in consultation with the companies, that recent advances do not present an immediate and widespread threat, and they call widespread SI use by cybercriminals and adversaries inevitable. The NSA's own release that day calls the disclosures, together with quantum computing, a significant threat to cryptographic systems that protect sensitive information.

The UK's NCSC told organizations with high-value data or critical systems to finish their highest-priority PQC actions by January 1, 2031. On December 3, Cloudflare moved its target for being fully post-quantum from 2029 to 2027, citing AI-accelerated research.

What Is at Risk

The quantum threat falls on public-key cryptography. Microsoft describes it as attackers collecting encrypted network data now and later breaking the RSA, elliptic curve, and Diffie-Hellman cryptography that protected it. Cloudflare counts symmetric cryptography as already post-quantum secure, so the work sits in key exchange and signatures.

Key exchange carries the threat today. Google treats store-now-decrypt-later attacks on encryption as a current threat, and signatures as a future one that organizations must address before a cryptographically relevant quantum computer exists. Executive Order 14412 splits its deadlines the same way, and Microsoft and Google both target 2029 for their own products.

On the browser side, 73% of human traffic to Cloudflare is post-quantum encrypted. The servers organizations run often need an upgrade or a setting first. Windows 11 and Windows Server 2025 gained hybrid ML-KEM key exchange in TLS 1.3 with July 2026 updates, and Microsoft leaves it off by default. OpenSSH uses hybrid ML-KEM key exchange by default from version 10.0, released April 9, 2025.

Devices change slowest. The NSA warns that firmware signatures and hardware roots of trust may be difficult to update, and that devices bought without quantum-resistant protection can require costly hardware replacement.

Deadlines Already Set

Organization

Requirement

Deadline

U.S. National Security Systems (CNSA 2.0)

New acquisitions must be CNSA 2.0 compliant

January 1, 2027

U.S. federal agencies (EO 14412)

High-value assets and high-impact systems use PQC for key establishment

December 31, 2030

U.S. federal agencies (EO 14412)

High-value assets and high-impact systems use PQC for digital signatures

December 31, 2031

U.S. federal contractors (EO 14412)

Comply with NIST FIPS, including PQC algorithms

December 31, 2030

U.S. Department of War (PQC Strategy)

All systems support PQC or are phased out

December 31, 2030

UK NCSC

Highest-priority migration actions complete

January 1, 2031

Recommended Mitigations

The following recommended mitigations are not meant to be resolved overnight, but rather should be viewed as a roadmap for migration, hardening, and upgrades. The NSA orders its six actions to deliver the broadest quick wins first, with inventory as the starting priority.

Inventory Where Cryptography Is Used

List every internet-facing and internal system that uses TLS, IPsec, SSH, certificates, code signing, Wi-Fi, or identity credentials.

Record the algorithms each one uses for key establishment, signatures, and certificates. Flag those CNSA 2.0 and CNSA 1.0 do not approve, which the advisory lists as DSA, EdDSA, elliptic curves other than P-384 or P-521, deprecated Diffie-Hellman groups, and pairing-based cryptography.

Keep the result as a product list with make, model, patch level, and owner. Rank it by how long the data each system protects must stay confidential.

Upgrade Key Exchange on TLS, SSH, and VPNs

Move TLS servers, load balancers, and reverse proxies to TLS 1.3, internet-facing services first. Enable post-quantum options where products offer them and the strongest approved classical options where they do not.

Configure hybrid key exchange according to RFC 10024. On Windows, install the July 2026 update and enable the hybrid group, for example with Enable-TlsEccCurve -Name "X25519_MLKEM768" -Position 0. National Security System owners need the CNSA 2.0 profile, which specifies ML-KEM-1024.

Turning off TLS 1.2 cuts off clients that support nothing newer, so measure negotiated versions in your logs first. Use the NCSC PQC profiles for TLS as a configuration reference.

Upgrade OpenSSH servers and clients to 10.0 or later, and ask VPN vendors which release adds hybrid ML-KEM to IPsec.

Replace Certificates and Signing Keys

Stand up post-quantum certificate authorities and roots of trust, or ask the provider that runs them for its plan. When updating roots, the advisory sets RSA 3072 or P-384 as the base size, with 2048-bit RSA only where legacy support requires it.

Reissue certificates that rely on deprecated algorithms, re-sign software, firmware, and update packages with approved algorithms, and remove old trust anchors from configurations.

Make Post-Quantum a Purchase Requirement

Write CNSA 2.0 or NIST PQC support into acquisitions, and give priority to devices with quantum-resistant firmware signatures and roots of trust.

Ask vendors the post-quantum questions the NSA advisory references, and ask cloud providers for their PQC plans, as the NCSC advises.

Require headroom for cryptographic agility: processing power, memory, and capacity for future algorithm updates. CIRG adds two choices: the highest security level each application supports, and hybrids that combine different mathematical foundations.

Isolate What Cannot Be Upgraded

Segment systems that cannot move, write a mitigation plan for each, and budget for hardware replacement where needed.

Monitor live traffic for sessions that still negotiate weak legacy cryptography.

Confirm Agent Coverage Where Encryption Terminates

Confirm the agent is deployed and healthy on servers that terminate TLS, SSH bastions and jump hosts, and build servers that sign code. Application Inventory is only as complete as that coverage.

Find Weak Cryptography with SentinelOne

Existing SentinelOne customers and partners can use the new Cryptography Exposure and PQC Readiness dashboard in the Singularity Console's Dashboard Library. It inventories the state of encryption on every asset where a SentinelOne agent is deployed, combining EDR data with RemoteOps scripts that run on Windows, macOS, and Linux workstations and servers. Eight new out-of-the-box hunt queries in Event Search show where keys are created, encrypted connections open, and TLS settings change. Singularity Cloud Native Security covers cloud accounts. Application Inventory and the Cipher Suite Check Utility add detail on libraries and individual hosts, and Singularity AI SIEM reports on the TLS versions and key exchanges that your network devices log.

Cryptography Exposure and PQC Readiness Dashboard

Existing SentinelOne customers and partners can leverage a new Cryptography Exposure and PQC Readiness custom dashboard in the Singularity Console’s Dashboard Library. Driven by collected EDR data and RemoteOps scripts that run on Windows, Mac, and Linux workstations and servers, the dashboard fully inventories the state of encryption technology across every SentinelOne-protected asset. It enables teams to pinpoint every public key, certificate, and key-exchange setting on your SentinelOne endpoints, see which ones a quantum computer or a new attack could break, and can help track your migration to post-quantum cryptography. Additional information about the dashboard, including its three tabs, can be found below.

(Note: The dashboard rollout begins across Commercial consoles at 2330 UTC on December 3, 2026 – with FedRAMP environments following shortly after.)

Runtime overview: Shows cryptography in use right now, from native EDR telemetry, so it works before any script runs.

Tiles count hosts loading end-of-life OpenSSL 1.x, hosts with private key export activity, hosts forcing legacy algorithms or protocols, and hosts with crypto configuration changes. Each tile shows the change from the previous period.

Below the tiles, a chart shows which processes load which crypto libraries. Tables list hosts for the SOC to follow up.

Command lines are matched but never displayed. Results are candidates, not confirmed algorithm use.

RemoteOps inventory: Displays details gathered from hosts via RemoteOps scripts, including key details and hosts that are already leveraging post-quantum cryptography (PQC).

Tiles show hosts with quantum-vulnerable public keys, distinct quantum-vulnerable keys, hosts already using post-quantum or hybrid cryptography, and hosts that returned a scan summary.

A funnel shows how many hosts have reached each step of the migration to post-quantum cryptography.

Every record names the math it depends on, so if one family weakens, every affected host and key can be found. NIST IR 8547 deprecates quantum-vulnerable public-key algorithms after 2030 at every key size, so a larger RSA key is not a migration.

Migration planning: Displays details including role, certs, and configurations on hosts that could be quantum-vulnerable.

Quantum-vulnerable hosts by role and assumption. Key establishment comes first because of harvest-now, decrypt-later risk.

Quantum-vulnerable certificates by expiry year, as natural replacement points.

Hosts by key-exchange configuration, and crypto components by whether they support post-quantum.

The tab ties these to the deadlines already set: post-quantum key establishment by December 31, 2030, and signatures by December 31, 2031, under EO 14412.

Remote Script Orchestration Configuration for Dashboards

The Remote Script Orchestration (RSO) capability in the Singularity platform runs scripts on endpoints from the SentinelOne console and collects the results in one place. Data Collection Scripts, the part of RemoteOps included with Singularity Complete, run SentinelOne-published scripts on Windows, macOS, and Linux hosts through the agent already installed, so there is nothing new to deploy (See Knowledge Base article: Data collection scripts). We have provided several RSO scripts to drive some of the dashboard panels mentioned above.

Because the NSA's inventory steps regarding encryption details are found in system configs, we need ways of harvesting this data from endpoints, and the RSO scripts provide that. For example, a setting configured years ago and never changed will produce no event for a hunt query to find. The RSO scripts read each host's current state directly and send the details to Singularity Data Lake, where they feed the dashboard tabs.

To run and access the RSO Scripts:

Login to your SentinelOne Console.

Click the RemoteOps tab in the left column.

Head to the Library section.

Find the script that starts with cryptoInventory.

Select the script that matches your operating system.

You can run directly from this page or copy the scripts by selecting View Script Content and use them in more advanced collections.

Click Run Script

Select Output destination.

Click Next and fill out the metadata.

Verify that everything is correct and click Submit.

To run a custom deployment:

In RemoteOps, select Create New > Script. Upload each file you copied from the steps above as a Data Collection script for its target operating system, with a 600-second timeout.

On the Endpoints page, select a pilot group and choose Actions > Response > Run Script.

Set the output destination to Singularity Data Lake and add a keyword, such as crypto-inventory.

The agent turns the results from the scripts into Event Search events, so no parser is needed. Note that agent versions 23.1 on Windows, or 22.4 on macOS and Linux, are required, as well as the proper roles and a Singularity Complete license.

(Note: The RSO rollout begins across Commercial consoles at 2330 UTC on December 3, 2026 – with FedRAMP environments following shortly after.)

Application Inventory: Outdated Cryptographic Libraries

Application Inventory lists the applications the agent detects on each endpoint, with their versions, and shows which endpoints run each one (See Knowledge Base article: Application inventory).

Enable scanning in the Scan Policy, then run a scan from Applications > Inventory > Actions > Scan Now. Automated scans are off by default, and the list can take a few hours to populate.

Search by application name for OpenSSL, open each result to see the endpoints that run it, and use All Versions to find hosts on outdated builds.

Export to CSV, up to 500,000 rows, and add the results to your cryptographic inventory.

Cipher Suite Check Utility: TLS Settings on Windows Hosts

The Cipher Suite Check Utility is a PowerShell script that reports the TLS versions a Windows host enables, its Diffie-Hellman status, and whether its cipher suites come from local settings or Group Policy (See Knowledge Base article: How to solve offline Agents with the Cipher Suite Check Utility ).

Download the SentinelOne_CipherSuite_Check script from the article's Attachments tab, run it from an elevated PowerShell prompt, then read cscuLog.log in the CSCU Data folder it creates.

Check the Current TLS Configuration section for TLS 1.0 and 1.1, and the gpresult.xml output to find the Group Policy that sets the cipher suite order.

Singularity AI SIEM: Negotiated Encryption in Network Logs

SentinelOne customers licensed for Singularity AI SIEM can ingest third-party network logs in OCSF, a schema that carries TLS fields alongside source and destination (See Knowledge Base article: Threat Intelligence integration - Third-party matching). Many firewalls, load balancers, reverse proxies, and CDNs can log the TLS version and key exchange each session negotiates. Forwarding those logs gives you the live traffic monitoring the NSA advisory calls for.

Turn on logging for successful and failed TLS handshakes at each termination point, and forward the logs to AI SIEM. Logging every handshake raises log volume, so size ingestion first.

Confirm with your SentinelOne team that the parser for each source maps the negotiated TLS version and key exchange group into OCSF TLS fields.

Track the share of sessions that negotiate TLS 1.2 or earlier, or a key exchange without ML-KEM, each week as you migrate.

Hunt Queries: Starting Points for Your Inventory

In addition to the dashboard mentioned above, SentinelOne has added eight queries to the Query Library that give customers a head start on the inventory the NSA advisory puts first. They run on data the SentinelOne agent already collects. Security teams can see which hosts, users, and applications create keys, open encrypted connections, or change TLS settings, without asking each team to report it. That shows where to focus inventory and upgrade work first.

The queries cover endpoints with an active agent and return leads to investigate, not confirmed findings. Each shows activity during the search window, so widen the time range to cover as much history as your retention allows.

Before you run them, confirm endpoint event collection is enabled in the agent policy, with the Process, File, IP, and Registry Keys data types selected (See Knowledge Base Article: Configuring Event Collection). These endpoint events record the command lines, file creation, network connections, and registry changes the queries search. That is how they surface the commands that generate keys and any host that re-enables TLS 1.0 after you turn it off.

To run them, open Event Search, click “Query Library” at the top right, and select the SentinelOne tab. Search for the query name and click the row to run it, adjusting the time range as needed. For more detail, see the Knowledge Base article: Using the Search Library.

Query

What It Surfaces

Category

Crypto Tooling Executed for Key, Certificate or TLS Operations

Hosts and users running OpenSSL, keytool, or certutil to create or manage keys and certificates

Inventory

Private Key and Keystore Files Created

New key and keystore files, such as .pfx, .p12, .jks, and .pem, and the process that wrote them

Inventory

Outbound TLS Connections from Non-Browser Processes

Applications that make their own encrypted connections and may ship their own cryptographic library

Inventory

Outbound SSH Connections by Process

Processes and hosts that initiate SSH sessions

Inventory

IPsec/IKE Network Connections by Process

Hosts that establish IPsec VPN tunnels

Inventory

SSH Key Generation with Non-CNSA Key Types or Sizes

SSH keys generated with algorithms or sizes the NSA advisory does not approve

Legacy cryptography

Legacy SSL/TLS Protocol Enabled in Windows SCHANNEL

Registry changes to SSL 2.0, SSL 3.0, TLS 1.0, and TLS 1.1 settings on Windows hosts

Legacy cryptography

Windows SCHANNEL Cipher, Hash and Key Exchange Configuration Changes

Registry changes to the ciphers, hashes, and key exchange algorithms Windows allows

Legacy cryptography

Cloud Native Security: Weak Encryption in Cloud Accounts

SentinelOne customers licensed for Cloud Native Security can use it to check cloud resources against more than 2,000 predefined policies every four hours and, for accounts that ingest CloudTrail logs, in near real time. Findings appear on the Misconfigurations page under the Cloud tab, with severity, the affected asset, and the compliance standards each rule maps to (See Knowledge Base article: Managing CNS Misconfigurations).

Filter the Misconfigurations page for the encryption rules. These include TLS Version 1.2 or Higher not Configured in AWS CloudFront Distribution with Custom Certificates, Encryption in Transit not Enabled for AWS ElastiCache, Secure Connections (SSL) not Configured for Azure Cache for Redis, and Expired AWS API Gateway Certificates.

Enable CloudTrail ingestion for near real-time findings, and export the table to CSV for your inventory.

Onboard accounts with the Detect and Remediate option to use the prebuilt Singularity Hyperautomation templates, such as Configure TLS Version 1.2 in AWS CloudFront Distribution with Custom Certificates (See Knowledge Base article: Remediating CNS exposures). Rescan each finding after the fix to confirm it closes.

Disclaimers

Information contained herein is current as of December 3, 2026, and is subject to change as new information and threat activity emerge. Recipients should not rely solely on this report for security decisions and should consult with their security teams and SentinelOne account representatives for current guidance.

Third Party Disclaimer:

All third-party product names, logos, and brands mentioned in this publication are the property of their respective owners and are for identification purposes only. Use of these names, logos, and brands does not imply affiliation, endorsement, sponsorship, or association with the third-party.

Forward Looking Statement Disclaimer:

This publication includes forward-looking statements, including, but not limited to, statements concerning the expected timing of product and feature availability, the benefits and capabilities of our current and future products and services, competition and our competitive position, our strategic plans and objectives, and general market trends. Forward-looking statements are subject to risks and uncertainties, including factors beyond our control, that could cause actual performance or results to differ materially from those expressed in or suggested by the forward-looking statements. These and other risk factors are described in the "Risk Factors" section of our most recent Annual Report on Form 10-K, subsequently quarterly reports filed on Form 10-Q, and other filings made with the U.S. Securities and Exchange Commission (SEC), which are available free of charge on our website at http://investors.SentinelOne.com and on the SEC's website at www.sec.gov.

You are cautioned not to place undue reliance on these forward-looking statements. Any future products, functionality and services may be abandoned or delayed, and as such, you should make decisions to purchase products and services based on features that are currently available.

Any forward-looking statements made in this publication are based on our beliefs and assumptions that we believe to be reasonable as of the date hereof. You should not rely upon forward-looking statements as predictions of future events. Except to the extent required by law, we undertake no obligation to update these forward-looking statements to reflect new information or future events.

### [UK to Ban Ransom Payments & Mandate Incident Reporting](https://www.darkreading.com/cybersecurity-operations/uk-ban-ransom-payments-mandate-incident-reporting)
2026-12-03 · Dark Reading
Evidence: press · single source · no text

### [How to Understand the NSA’s and Big Tech’s AI Encryption Warnings](https://www.wired.com/story/all-hands-on-deck-how-to-understand-the-nsas-and-big-techs-encryption-warnings/)
2026-12-03 · Wired Security
Evidence: press · single source · full text

> Instead, it suggests that the frontier AI firms may have found and privately demonstrated progress toward breaking the same encryption systems that were already understood to be...

Read the warnings from the National Security Agency and tech firms in recent days about the vulnerability of certain encryption systems to AI-accelerated code-breaking, and it’s possible to come away with a sense of impending doom measuring anywhere from a mere Y2K to a panic-inducing Defcon 1. The real threat level, as is often the case in the fog of vague, technical, and contradictory cybersecurity alerts, is somewhere in between.

This much is clear: The looming fear of future quantum computers breaking much of the world’s encryption has been superseded by the risk that AI-accelerated techniques will do so significantly earlier, and everyone responsible for overseeing and implementing those systems—the entire tech world, in other words—will have to reckon with that new reality.

The newest alarm was first sounded Wednesday morning, when the NSA posted an advisory on its website recommending an “immediate transition” to post-quantum cryptography—systems for encrypting data such that even a quantum computer, if one exists or will exist in the future, won’t be able to crack it. The agency noted that “frontier SI companies have engaged with the US government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use,” using the shorthand for “superintelligence,” the Trump administration’s term for AI.

The threat, the NSA warned, affects nearly all forms “of modern technology that depend on cryptography for secure communications and trusted systems.” By Wednesday night, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle had issued their own joint statement essentially agreeing with that dire assessment.

To clear up perhaps the most confusing part of these “post-quantum” warnings: None of this suggests that anyone has invented a working quantum computer capable of code-breaking, a development most computer scientists still believe to be years or even decades away. Instead, it suggests that the frontier AI firms may have found and privately demonstrated progress toward breaking the same encryption systems that were already understood to be threatened by quantum computing—but without a quantum computer.

That means everyone in the tech world who uses these older encryption systems—often called “classical” encryption in contrast to newer, post-quantum systems—needs to make the post-quantum transition far faster. As Cloudflare CEO Matthew Prince noted in a post on X, what we once called post-quantum now might be “more appropriately called post-AI.”

“The best advice right now is to follow the NSA guidelines and move to post-quantum cryptographic algorithms,” Prince wrote in another X post on Thursday. “We're not doomed, the researchers have been responsible and we have time before any potential techniques are released, but this is no longer a drill.” Cloudflare itself has declared that it will accelerate its transition to post-quantum encryption from a goal of 2029 to the end of next year.

### [NSA Calls for “Immediate” Transition to Post-Quantum Cryptography](https://www.infosecurity-magazine.com/news/nsa-immediate-postquantum/)
2026-12-03 · Infosecurity Magazine
Evidence: press · 10 sources · full text

> However, it also claimed that threat actors are already performing harvest now decrypt later (HNDL) attacks, where encrypted information is scooped up now with a view to...

The US National Security Agency (NSA) has called on the operators of the nation’s most sensitive information and communications systems to immediately begin their journey to quantum safety.

The NSA’s cybersecurity advisory, published on December 2, is intended for owners, operators and vendors of “National Security Systems” which support sensitive military, government and intelligence functions.

It warned that delaying these vital modernization efforts “exposes sensitive information, increases costs, and disrupts critical mission systems.”

The NSA added that cryptographic algorithms in firmware signatures and hardware roots of trust are particularly challenging to update, meaning any new devices should feature “quantum-resistant protections” or else require costly hardware replacements.

Read more on PQC: CISA Releases List of Post-Quantum Cryptography Product Categories

The agency’s urgency is partly informed by continued breakthroughs in the development of cryptographically relevant quantum computers (CRQCs). These will bring forward “Q-day” – the moment when machines capable of unscrambling asymmetric encryption emerge.

However, it also claimed that threat actors are already performing harvest now decrypt later (HNDL) attacks, where encrypted information is scooped up now with a view to decrypting it when CRQCs arrive.

The NSA also cited advances made by frontier AI, like the Anthropic research which may lay the groundwork for the cracking of two NIST-backed post-quantum cryptography (PQC) algorithms.

Also yesterday, Big Tech issued a brief statement penned by Anthropic, AWS, Cloudflare, Google, Microsoft, OpenAI and Oracle which backed a more anodyne notice about PQC authored by CISA, the NSA and the Office of the National Cyber Director.

Next Steps for Organizations

The NSA urged NSS owners and operators to prioritize implementation of Commercial National Security Algorithm Suite 2.0 (CNSA 2.0), identify “quantum-vulnerable” cryptographic dependencies and establish modernization plans.

It provided the following checklist of immediate actions:

Build an inventory of cryptographic dependencies, including public-key algorithms, digital signatures, and firmware validation mechanisms

Prioritize quantum-resistant firmware signatures and hardware roots of trust

Specify CNSA 2.0 requirements in new technology

Develop transition plans for fielded equipment, including hardware replacements when necessary

Ensure systems support cryptographic agility, which means sufficient processing power, memory, and the ability to absorb future algorithm updates

Track and report quantum-vulnerable systems

Nicholas DiCola, chief AI security and customers officer at Zero Networks, warned that the process would take time.

"I don't think organizations will be able to run out and replace all cryptography tomorrow. That doesn't mean they can't enact a plan to get there in the near future,” he said. “I think the rumor that AI had cracked RSA 2048 spawned this and rather than wait for that to happen, the NSA is trying to help organizations think about getting ahead of the issue."

The timeline for PQC migration from the National Cyber Security Centre (NCSC) urges large organizations to have a migration plan ready by 2028 and to complete migration by 2035.

### [ARTEX is being used by attackers: What the FBI alert means for your Identity Security](https://www.silverfort.com/blog/artex-is-being-used-by-attackers-what-the-fbi-alert-means-for-your-identity-security/)
2026-12-03 · Silverfort Blog
Evidence: first-party · single source · full text

> Identity is an attacker’s golden ticket (pun intended), here’s why Typically, an established security stack includes vulnerability management with a patching cadence, AppSec, a...

On November 13, the FBI issued a FLASH alert on ARTEX, an open-source, AI-driven penetration testing framework that attackers have turned into an intrusion engine. And this week, they launched Countershift, a campaign to raise awareness and guide people on what to do to stop AI attacks—which includes a ton on identity security, but more on that later. The biggest takeaway from the alert: in some cases, attackers went from picking a target to privileged access in under three hours.

We’ve heard anecdotally throughout our network that many people are being attacked by ARTEX, even smaller companies that are typically less likely to be targeted. And the FBI says in one campaign, attackers abused a ConnectWise supply chain compromise to try their luck against more than 2,250 downstream Microsoft 365 tenants. Microsoft says they’ve also stolen AI model keys and fed them right back into the framework to hunt for more keys.

All of this makes ARTEX incredibly noisy, throwing off a lot of traffic that can set off alerts, which makes it hard to tell what matters. And the tool moves so fast that by the time a human looks at the alert, the attacker may already own the domain. Detection tells you the attacker is in. It doesn’t stop them from going deeper.

So the question isn’t whether you can spot an attacker using ARTEX. It’s how fast you can stop one.

Identity is an attacker’s golden ticket (pun intended), here’s why

Typically, an established security stack includes vulnerability management with a patching cadence, AppSec, a firewall, endpoint protection, data security, a SOC to process threat intel, and more. It’s the minimum for a viable security program, yet historically Identity Security hasn’t been on that list. Not because it doesn’t matter, but because identity has mostly been treated as a business enabler.

IT provisions access so people can do their jobs, and the original intent behind an identity program is to connect people to systems, and systems to systems, not a security control. Attackers know this, and they exploit it. Once they have legitimate credentials, they can navigate throughout an organization without triggering any alerts.

We’ve said it before (and we’ll say it again): most of these attacks move through identity. It’s the easiest path to their success. ARTEX and tools like it go after Active Directory (AD) misconfigurations, sloppy account hygiene, tokens, API keys, and any number of identity gaps. Attackers don’t need a zero-day when an orphaned service account with excessive privilege will work just fine. AI just finds that account faster than any human. Securing identity should be treated like any other part of your infrastructure, but it isn’t. With AI attacks, that has to change.

AI attacks are forcing us to rethink identity: how do we turn identity from a security liability into a security asset?

Why you can’t see the identity problem in front of you

Most organizations have an incomplete view of their identity risk, even when they go looking. Let’s take Active Directory, for example, since ~90% of enterprises worldwide use it. AD tells you what’s configured, but it doesn’t tell you what’s happening. It was never built to track it as it happens.

So you’re left guessing. Most orgs have had multiple generations of AD admins, and each one inherited it from the last. By definition, no one owns it. Who has access to what? Which accounts are stale? Which service accounts are safe to touch? Is this a legitimate authentication request, or not?

The authentication data is fragmented and logons are scattered across domain controllers, and nothing stitches it into one story per identity. Query Active Directory and you’ll see who’s in the privileged groups. To find the rest, you have to dig into the rights users were assigned directly in Group Policy. Multiply that across every domain, every legacy system, and every service account created by a developer who left two roles ago. You get a category of risk that’s structurally invisible to the tools most companies already run. Visibility into what you’ve got is priority number one, but most tools can’t give it to you. Silverfort can (shocking, we know).

Active Directory Security Readiness Assessment

Take the free, 4-minute assessment to find out where attackers see opportunity.

Get started

Beyond AD, NHIs across the board are hard to track: API keys, machine identities, tokens, secrets, and more. Ownership is unclear and it’s anyone’s bag on who’s watching them. And when one shows up somewhere it shouldn’t, the honest answer is usually that something got messed up along the way and nobody caught it.

Why faster patching and detection won’t cut it in the AI era

Patching isn’t going away. It will keep mattering, and faster patching is a good thing. But it’s a treadmill: find a vuln, patch a vuln, find a vuln, patch a vuln. AI speeds up the finding, and your team can only run so fast, and faster patching can be the culprit for outages because not enough regression testing.

And, it gets harder the older your environment is. With legacy systems, you never know what the ripple effect of patching will be. Last month, the NSA’s classified internal network went down after the agency applied a patch for major vulnerabilities. The Director of National Intelligence said the patching left some systems unable to come back up.

These threats move so fast that detection is too slow. They just need to move on to the next system before anyone responds. Under three hours from target to privileged access leaves very little room for an analyst to triage, escalate, and act.

That’s why security controls have to shift to runtime and real time. You may not beat the model, but you can make it work a lot harder by blocking lateral movement and privilege escalation as they happen.

How Silverfort can be your Identity Security control, and stop ARTEX from moving deeper

ARTEX mostly gets as far as the stolen credentials let it. Every hop to a new system, every privilege jump, every move toward your crown jewels requires authentication. Silverfort can put a control in the path each jump.

Identity Security controls such as JIT access stop AI attack tools like ARTEX from being able to succeed

Identity firewall: A decision on every login

Silverfort’s Authentication Firewall sits in the path of authentication across your environment. On-prem, cloud, and hybrid. That includes the legacy systems and protocols that were never built for modern controls. Every access request gets evaluated in real time: who is asking, from where, to what, and how risky it looks. Then the firewall makes a call. Allow it, block it, or challenge it.

That matters here because ARTEX leans on valid credentials to move laterally and escalate. A stolen or guessed credential gets an attacker in the door. The authentication firewall decides whether it gets them any further.

Virtual fencing for service accounts

Attackers love service accounts. AI enabled agents find them fast. They’re often over-privileged, rarely monitored, and they can’t do MFA, so they’ve been the soft spot in most identity programs.

Silverfort learns how each service account normally behaves: which systems it talks to, from which machines, over which protocols. Then it builds a virtual fence around that behavior. Inside the fence, business runs as usual. Step outside it, and the request is blocked. A hijacked service account stops being a master key and becomes a dead end. You get the protection without touching the application or breaking the process it supports.

Just-in-time (JIT) access: Zero standing privilege until required

AI attacks like ARTEX go straight for standing admin rights. With JIT, those rights are off by default, so a stolen admin credential is worth far less. With Silverfort’s Privileged Access Security, an attacker has to ask for access in the moment, and that request can be verified, challenged, or denied.

Step-up authentication as the last layer of defense

When an account tries to do something sensitive, such as reaching a domain controller, touching a crown jewel system, or acting out of character, Silverfort can require step-up authentication in that moment.

A real admin clears it in seconds. An automated agent holding a stolen credential doesn’t have the second factor. The attack chain breaks right at the point where it would have escalated.

And it works across human accounts and, through the controls above, the non-human ones that can’t do MFA on their own. It’s a preventative control that doesn’t depend on someone seeing an alert in time.

How all four Identity Security capabilities come together

Using ARTEX as an example:

ARTEX lands with a valid credential. The authentication firewall evaluates the next request and challenges or blocks anything out of pattern.

ARTEX goes after a service account. The virtual fence blocks every move outside its normal behavior.

ARTEX goes after a human account with admin rights. JIT will prevent its use because its disabled by default.

ARTEX tries to reach privileged systems. Step-up authentication stops it cold, because a machine can’t pass it.

AI attackers like a weaponized version of ARTEX try to abuse identities to infiltrate an environment, but inline Identity Security controls stop the attack at runtime

Detection still matters. But prevention at the identity layer is what decides whether this is a noisy alert or a full-blown breach.

RESEARCH BLOG

Understand the ARTEX AI attack framework: Digging into the source code

Read now

Six things to do now to shore up identity against AI attacks

If you don’t have Silverfort (yet), there’s a few things you can do right now to shore up your defenses.

1. Treat identity as your biggest attack surface, because it is. Attackers take the path of least resistance. Map how one could move through your organization. Identify your crown jewels and the access paths that lead to them. Figure out how NHIs connect to human users, or use human credentials, and lock those down. Limit the number of admins who can reach your crown jewels.

2. Understand every asset and identity, human and non-human. Companies with a good picture of their assets and identities fare better in an incident. That’s what Chris Linklater of Mandiant said on a recent Identity Decoded podcast. You can’t protect what you can’t see, and you can’t see it by querying the domain alone. Start with what you have: run AD visibility and Group Policy tools to get the full picture, then act. Communicate and coordinate disablement to get to least privilege.

3. Enforce inline access controls. Look for a solution (ahem, Silverfort) that lets you control access across every identity type: human, non-human, service account, AI agent. Seek out JIT access for privileged accounts, step-up authentication, and virtual fencing of service accounts. Use conditional access and step-up to harden the path to your sensitive assets.

4. Invest in identity segmentation. Pair network segmentation with identity segmentation. More often than not, identity is what lets an attacker cross the boundary. Together, they give you a stronger defense in depth strategy. Put an identity block between two data centers, for example. And protect your domain controller. Plenty of teams are scared to lock down their DC because it might break access. But once your DC is pwned, everything is owned. Take the time to put controls on it while keeping access flowing.

5. Run an AI-powered red team against yourself. Why wait for an AI-powered attack? Use a frontier model to find your weak spots. Prompt it to run an engagement against you and see where a real attacker would go. Take the results and work backwards to harden your systems.

6. Create some identity decoys. Design a service account honeypot: a decoy that looks like a real service account, complete with a believable name, a registered SPN, and a lived-in description, but has no privileges and no legitimate use. Because nothing real should ever request its Kerberos ticket or try to log in with it, any activity (like a Kerberoasting attempt) is a near-zero-false-positive signal that someone is already inside. It tells you an attacker is poking around, but it can’t show you which real accounts are exposed or stop the next authentication, which is why it works best alongside visibility and enforcement at the identity layer.

The uncomfortable truth: Identity Security isn’t optional anymore

Identity is the attack plane of choice for hackers, human and AI. Frontier models can now do in minutes what used to take a skilled attacker days: find the misconfigured account, the excess privilege, the odd token, the stale credential nobody remembered to revoke.

ARTEX is the proof that this isn’t theoretical. It’s open source, it keeps spreading through forks and copies, and it’s cheap to run. Safeguards on one model don’t slow down attackers using another.

The fundamentals don’t change. Get visibility. Assign ownership. Secure administrative access. Tier your protection. Clean up the account mess. And put controls at the identity layer that stop an attacker in the moment, not after the alert.

AI ATTACK LAB

Don't just read about AI attacks. See how they really work.

Watch an AI attacker find and pursue multiple paths at once

See identity weaknesses chain into environment compromise

Witness inline, runtime controls end the attack

Enter the AI Attack Lab

The post ARTEX is being used by attackers: What the FBI alert means for your Identity Security appeared first on Silverfort.

### [Lawmakers Probe Data Security at ID Verification Firms](https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/)
2026-12-02 · Krebs on Security
Evidence: press · 2 sources · full text

> These are covert security features that document readers check, and experts warned that a stolen set of these images could function as a template for crafting license forgeries...

Lawmakers in the House and Senate are investigating the data security and privacy practices of leading ID verification companies, following the recent data breach at IDScan.net that exposed digital scans of more than 153 million drivers licenses from people in the United States and Canada. Meanwhile, a study examining more than two dozen vendors in the ID verification kiosk market finds many do not publish information about their image handling and retention policies, and that these decisions are often left up to commercial customers and system integrators.

A Nov. 23 letter to top executives at identity verification firms, sent by Sens. Marsha Blackburn (R-Tenn), Katie Boyd Britt (R-Ala) and Andy Kim (D-NJ), and Reps. Kweisi Mfume D-MD), Brian Schatz (D-HI), and Pete Sessions (R-TX).

In a letter (PDF) sent last week to IDScan.net, Clear Secure, Intellicheck, ID.me and Persona Identities, a bipartisan group of legislators from both houses of Congress quizzed executives on their data security, sharing and retention practices.

“This breach’s scale warrants additional attention to the data-handling practices of companies like yours,” the letter reads, referencing our breaking report on the IDScan.net breach. “Companies like yours should reduce these risks by employing zero-trust architectures, proactively examining vulnerabilities in their systems, and minimizing overall data exposure through limited retention, collection, and sharing of PII where possible.”

On September 1, 2026, KrebsOnSecurity broke the news that a breach at IDscan.net was powering a new identity theft service on the darknet dubbed “Nexus” that sold digital scans of identity documents on more than 170 million people in North America (Nexus went offline without explanation shortly after that story). Among the records for sale included drivers license scans for high-ranking U.S. government officials such as Defense Secretary Pete Hegseth and the assistant director of the FBI.

The proprietor of Nexus used my Virginia drivers license as a freebie in their initial sales thread advertising the service, and the sample included infrared and ultraviolet scans of my license. These are covert security features that document readers check, and experts warned that a stolen set of these images could function as a template for crafting license forgeries calibrated to defeat automated authentication.

A record available at the Nexus identity theft service that included the drivers license for U.S. Secretary of Defense Pete Hegseth.

After interviewing nearly a dozen friends and family members whose license scans were also for sale at Nexus, it was clear the images were being siphoned in real time from IDscan.net, an identity verification company in Louisiana whose technology performs more than 21 million verifications monthly.

That report prompted the FBI to announce it had launched an investigation into the incident, and caused IDscan.net to admit several days later that “an unauthorized third party gained access to a portion of our cloud environment between April 4, 2026, and September 2, 2026.”

Many of the questions lawmakers asked IDscan.net can be answered by reading the company’s published documentation, which states that “the default setting for new customers is to retain all records in our secure cloud,” and that this setting cannot be changed in the Basic tier.

Image: idscan.net/veriscan-cloud-portal/data-collection-and-retention.

The ability to limit how long scanned images are retained is only available in the company’s more expensive Premium, Enterprise and ID Authentication tiers, which can be set to periodically erase scanned license data and even tokenize the information so that zero information is stored from each scanned ID.

IDScan.net did not respond to requests for comment on this story.

Craig Allen Keefner is an analyst with The Industry Group (TIG), which tracks vendors offering ID scanning and identity verification products and services. Keefner said the IDScan.net exposure is not a story about one badly run company.

“It is a story about an architectural default that pervades the ID-capture layer of kiosks, counters, and check-in systems: the scan is treated as a record to be archived rather than a transient input to a yes/no decision,” Keefner said. “Once that default is set, scale does the rest — roughly 4,000 customers and more than 22 million scans a month across about 30,000 North American locations, run by a company of roughly 30 staff in New Orleans and 120 worldwide.”

In September 2026, the TIG website kioskindustry.org examined the data collection and retention policies of 26 vendors whose products capture, read, or verify government-issued identity documents in kiosk, counter, and check-in settings serving North America, Europe, and APAC, finding that ten of those vendors publish no ID-image retention information at all.

“Tokenized and pass-through modes exist across the vendor set but are typically buried in documentation or gated behind higher plan tiers,” the TIG analysis observed. “Expect that positioning to invert, with vendors leading on ‘we keep nothing’ and charging for retention instead — which is the correct direction, because it aligns the pricing incentive with the security outcome.”

TIG’s summary of the image handling and retention practices spelled out in Intellicheck’s privacy policy.

At least 27 states have passed age verification laws for accessing adult content online, but Keefner said those laws currently do little to prevent age verification device vendors and partners from retaining scanned identity images and other personal information indefinitely.

For example, he noted that Illinois compels dispensaries to run every customer’s ID through an electronic scanner but sets no retention period for the resulting image. Texas’s one-year destruction deadline and Washington’s “only as long as reasonably necessary” standard apply to biometric identifiers such as face geometry, not to a photograph of a license. Arizona’s HB 2112 is one of the few state age check laws that squarely forbids keeping the verification artifact — and it governs adult websites, not the physical counter.

TIG’s summary of the image handling and retention practices specified in Persona’s privacy policy.

“Legislative energy in 2025–2026 has gone into mandating verification, not into limiting what verification leaves behind,” Keefner wrote. “The mandate to scan is the mature part of the law. The duty to delete is not.”

Unless and until states or the federal government step in, Keefner said, consumers will continue to have no way to know which vendor processed their scan or what happened to the image afterwards.

“Neither, in practice, does a franchisee operating a kiosk specified by a corporate parent,” Keefner said. “For the industry, the operational lesson is narrower than the headline. A kiosk that verifies an ID and keeps nothing cannot become the source of a 153-million-record listing.”

### [LABScon26 Replay | Chips on the Move: Export Controls, Evasion, and the Race for Compute](https://www.sentinelone.com/labs/labscon26-replay-chips-on-the-move-export-controls-evasion-and-the-race-for-compute/)
2026-12-02 · SentinelLabs · SentinelOne
Evidence: first-party · single source · full text

> This talk speaks to threat intelligence analysts, policymakers and researchers interested in export controls, illicit procurement networks, or the geopolitics of AI compute

In this LABScon26 presentation, Melissa Griffith examines what it means when export-controlled semiconductors turn up where they should not. Her examples run from a field-programmable gate array (FPGA) recovered from Russian munitions in Ukraine to Nvidia GPUs listed on online marketplaces. Successive rounds of export controls against Russia, Iran and China have not stopped the chips moving, and policymakers want to know how worried they should be.

Melissa argues that the debate has been stuck between two positions. One treats chip diversion as a geostrategic emergency, and the other dismisses it as a routine enforcement problem. She separates the strategic decision to impose controls from the tactical work of enforcing them, and asks how far success at one level carries over to the other.

To answer that, she contrasts two cases at opposite ends of the scale: drones that need a few dozen chips each, and AI data centres that need hundreds of thousands of GPUs. Along the way she looks at how chips are moved illicitly, and why estimates of diversion into China vary by more than an order of magnitude. She also asks what the reaction to DeepSeek reveals about the assumptions behind the policy debate.

This talk speaks to threat intelligence analysts, policymakers and researchers interested in export controls, illicit procurement networks, or the geopolitics of AI compute.

About the Author

Dr. Melissa K. Griffith is a Lecturer in Technology and National Security at Johns Hopkins University School of Advanced International Studies (SAIS) as well as affiliated faculty with the Alperovitch Institute and a senior advisor to the Emerging Technologies Initiative. From cybersecurity to tech security, she works and publishes at the intersection between technology, national security, and economic statecraft with a specialization in cybersecurity, semiconductors, and artificial intelligence.

About LABScon

This presentation was featured live at LABScon 2026, an immersive 3-day conference bringing together the world’s top cybersecurity minds, hosted by SentinelOne’s research arm, SentinelLABS.

Keep up with all the latest on LABScon here.

### [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography)
2026-12-02 · NCSC UK
Evidence: first-party · single source · full text

> “Keeping to these deadlines will significantly increase the likelihood that your systems will be protected from any potential threats

Richard Horne, NCSC CEO, said:

“Today's advisory from our US counterparts, NSA, which discusses a threat to certain forms of cryptographic systems currently in use, reflects the importance of our advice that organisations with high value data, running critical systems, or with complex technical dependencies, should be working towards the NCSC's advised timelines to post-quantum cryptography (PQC) migration, with a particular focus on completing the highest priority actions by 1st January 2031. “Keeping to these deadlines will significantly increase the likelihood that your systems will be protected from any potential threats.“However, there are activities you can do now to build in protection, including adopting the NCSC’s recommendation PQC profiles for Transport Layer Security (TLS) and ensuring you understand your cloud provider’s plans for PQC.“For most users and systems, it remains important to improve their overall cyber resilience, while ensuring a measured approach to PQC migration is taken.”

### [CISA 2030: From Cyber Compliance to Mission Resilience](https://www.guidepointsecurity.com/blog/cisa-2030-from-cyber-compliance-to-mission-resilience/)
2026-12-02 · GuidePoint Security Blog · GuidePoint Security
Evidence: first-party · single source · full text

> A vulnerability with a severe technical score is important, but technical severity alone does not tell a CISO what to do first

CISA 2030: From Cyber Compliance to Mission Resilience

December 2, 2026

Timothy Amerson

BLOG

9 min.

Part 1 of 4 | What “Defend, Harden, Prevail” means for federal agencies and critical infrastructure now.

The question is no longer simply, “Are we compliant?” It is, “Can the mission continue while we are under attack?”

On October 26, 2026, the Cybersecurity and Infrastructure Security Agency (CISA) released CISA 2030: Defend, Harden, Prevail. At first glance, it is a concise strategy built around three straightforward pillars. But the real significance is not the slogan. It is the operating assumption underneath it: a strong defense will not stop every intrusion and cybersecurity programs must be designed to detect adversaries quickly, remove them decisively and keep critical operations running even when defenses are challenged. This is Part 1 of a four-part series tracking the strategy from publication through its stated implementation milestones.

For federal cybersecurity leaders, that assumption is a meaningful shift. It moves the center of gravity from control compliance and activity counts toward mission consequence, operational speed and resilience. As a former federal CISO, I see CISA 2030 as a clear signal that cyber programs will increasingly be judged by what they protect, how quickly they can act and whether the mission can continue through disruption.

CISA’s strategy page: CISA 2030: Defend, Harden, Prevail

The Biggest Change: From Volume to Consequence

CISA 2030 is explicit that the threat environment is increasingly interconnected across cyber, physical and geopolitical domains. It also acknowledges that unclear prioritization can cost focus and agility. The answer CISA proposes is not to try to protect everything equally. It is to focus national effort on the infrastructure and functions whose disruption would create the most severe consequences.

That idea becomes most visible under the HARDEN pillar, where CISA says it will move away from threat-agnostic, all-hazards approaches and use risk-informed, consequence-based analysis. That is more than a policy adjustment. It challenges how agencies prioritize vulnerabilities, allocate funding, identify high-value dependencies, measure risk and explain cyber decisions to mission owners.

A vulnerability with a severe technical score is important, but technical severity alone does not tell a CISO what to do first. The operational question is whether the vulnerability is exploitable, if the asset is exposed, what mission or data it supports, what adversary activity is occurring, what compensating controls exist and what happens if that capability is lost. CISA 2030 pushes federal leaders toward that fuller risk picture.

DEFEND: Treat Cyber Defense as an Operational Mission

Under DEFEND, CISA identifies four objectives:

Forge collective cyber defense

Strengthen the security and resilience of Operational Technology (OT)

Position software security as a strategic advantage

Secure America’s technology ecosystem

The common thread is operational integration. CISA is not describing cyber defense as a set of separate tools. It describes a system that combines government, industry, State, Local, Tribal, Territorial partners, international partners, telemetry, software assurance, supply-chain visibility and emerging technology so defenders can act faster than adversaries.

For federal Security Operations Centers (SOCs), this should change the design target. The goal is not simply to ingest more logs or generate more alerts. The goal is to shorten the path from intelligence to understanding, from understanding to decision and from decision to containment or eviction. That requires high-quality telemetry, identity context, asset criticality, threat intelligence, automation and well-rehearsed response authorities working as one operational system.

Agentic capabilities belong in that conversation — with guardrails

CISA 2030 does not use the term “agentic cybersecurity,” but several of its requirements point directly toward the problems agentic capabilities can help solve: integrating intelligence, correlating large volumes of telemetry, improving real-time decisions, accelerating response and continuously reassessing risk. In the SOC, bounded agentic workflows can support alert enrichment, investigation planning, evidence collection, recommended containment, playbook execution and post-incident analysis. In risk operations, they can continuously connect asset criticality, exploitability, threat activity, control state, third-party dependency and mission consequence.

The important word is bounded. Agentic security should not mean unrestricted autonomous action across federal networks. It should mean carefully governed autonomy inside auditable workflows, with defined permissions, confidence thresholds, human approval points, rollback mechanisms and complete logging. That is how agencies can gain operational speed without giving up accountability.

HARDEN: Prioritize What the Mission Cannot Afford to Lose

The HARDEN pillar may be the most consequential part of the strategy for federal risk programs. CISA calls for a more mature intelligence-to-operations pipeline, risk-informed prioritization, action-oriented partnerships and deliberate hardening of the nation’s most important infrastructure. It also commits to supporting the development of a National Risk Register that can articulate and quantify risk to national infrastructure and related systems.

For agencies, the practical implication is straightforward: asset inventory is necessary, but mission dependency mapping is more valuable. Leaders need to know which identities, applications, cloud control planes, edge devices, OT , communications paths, data sets, vendors and software dependencies support essential services and which combinations create unacceptable concentration of risk.

This is also where Cyber Supply Chain Risk Management (C-SCRM) and software security move from procurement paperwork into mission assurance. If a critical service depends on a vendor, library, managed service, identity provider, cloud platform or communications carrier, that dependency belongs in the risk picture before an incident exposes it.

PREVAIL: Resilience is the Ability to Continue the Mission

PREVAIL is where CISA 2030 makes resilience operational. The strategy calls for stronger regional capabilities, nationwide interoperability and continuity of National Security and Emergency Preparedness (NS/EP) communications, modernized planning and exercises and next-generation interoperable infrastructure. CISA specifically points to advanced analytics, emerging technologies, 5G/6G, commercial satellite constellations, encrypted infrastructure and coordinated planning as resilience enablers.

For a CISO, resilience cannot be reduced to backup and recovery. It means knowing how the organization will authenticate users if a primary identity service is degraded, communicate if normal channels are unavailable, operate critical functions in a reduced state, isolate compromised segments without stopping the mission, prioritize restoration and coordinate cyber, physical, operational, legal, communications and executive decision-making under pressure.

That is why exercises matter. A tabletop exercise that only asks whether the incident response plan was followed is not enough. Agencies should test degraded operations, alternate communications, privileged-access contingencies, third-party failures, OT disruption, cross-sector dependencies and executive decisions where every option carries mission consequences.

What Federal CIOs and CISOs Should do Now

Map mission consequence. Identify the functions that must continue, then map the identities, systems, data, OT, cloud services, communications and suppliers that those functions depend on.

Turn the SOC into a decision system. Measure the time required to detect, understand, decide, contain, evict and restore, rather than alert volume or ticket closure.

Make vulnerability management consequence-aware. Combine exploitability, exposure, asset criticality, active threat intelligence, compensating controls and mission impact to determine remediation priority.

Integrate OT, C-SCRM, software supply chain and enterprise cyber risk. These can no longer live as separate programs when the same mission depends on all of them.

Introduce agentic and AI capabilities deliberately. Start with bounded, high-volume workflows where automation can reduce analyst latency, then expand only as governance, evidence and trust mature.

Exercise the ability to operate degraded. Test alternate identity, communications, administration, vendor, cloud and restoration paths before a real incident forces those decisions.

Reset executive metrics around outcomes. Track visibility into critical assets, time to decision, time to containment, restoration readiness, high-consequence dependencies tested and measurable risk reduction.

Zero Trust is Still Important, but the Outcome is Bigger Than the Architecture

The March 2026 Cyber Strategy for America explicitly calls for Zero Trust Architecture (ZTA), post-quantum cryptography, cloud transition, continuous testing and hunting and AI-powered cybersecurity for federal networks. CISA 2030 carries that direction into an operational model centered on defense, prioritization and resilience. The message I take from the two strategies together is simple: architectures and technologies are means; mission resilience is the outcome.

An agency can be making real progress on Zero Trust and still have concentration risk, weak recovery paths, poor OT visibility, fragile communications or a supply-chain dependency that can stop a mission. CISA 2030 broadens the conversation from “Did we implement the architecture?” to “Did the architecture make the mission harder to disrupt and faster to recover?”

The 60/180/365-day Clock Matters

CISA has attached near-term milestones to the strategy. Within 60 days, it will begin a programmatic review of core services and capabilities. Within 180 days, it will deliver an implementation and measurement approach aligned to the three pillars. Within 365 days, it will report progress against implementation. Federal agencies and critical-infrastructure partners should pay attention to that timeline because it can drive changes in CISA services, priorities, partnership models, technical assistance, measures and expectations.

My recommendation is not to wait for every implementation detail before acting. The strategic direction is already clear enough to begin: identify what matters most, strengthen visibility, connect intelligence to operations, automate where it is safe, exercise continuity and measure the ability to sustain essential functions.

From the Corner of a Former Federal CISO

When I was responsible for federal cybersecurity operations, dashboards mattered. Patch rates mattered. Endpoint coverage mattered. Findings mattered. But none of those measures, by themselves, answered the question senior leaders ultimately care about during a crisis: can we continue to operate?

That is why CISA 2030 resonates with how I believe cybersecurity programs need to mature. Cybersecurity is the art and science of maintaining operations. Prevention remains essential, but resilience assumes that prevention will sometimes fail. The mature organization knows what must survive, can see the attack early, can make risk decisions quickly, can remove the adversary and can continue the mission while recovery is underway.

DEFEND tells us to operate as a collective defense. HARDEN tells us to concentrate resources where consequence is greatest. PREVAIL tells us to build the ability to keep functioning through disruption. Taken together, that is not a compliance framework. It is an operational doctrine.

The Path Forward: This Is Only the Beginning

One of the most important elements of CISA 2030 appears on its final substantive page. Under “The Path Forward,” CISA establishes three implementation milestones: 60, 180 and 365 days. Those milestones deserve attention because strategy establishes direction, but implementation determines whether that direction produces meaningful change.

Within 60 days, CISA intends to begin a programmatic review of core services and capabilities. Within 180 days, it commits to delivering an implementation and measurement approach aligned to the three pillars. Within 365 days, it plans to provide an update on progress against implementation. These are commitments to a review, an approach and a progress update — not promises that formal directives will be issued at each milestone.

For federal CIOs and CISOs, these milestones raise important questions. Which services will CISA prioritize? How will consequence-based decisions change federal cybersecurity programs? What measures will demonstrate improved mission resilience rather than simply improved compliance? And how will changes affect the relationships among CISA, agencies and critical infrastructure operators?

This article begins a four-part series examining CISA 2030 from the corner of a former Federal CISO. As implementation moves forward, I will return to what has changed, what remains uncertain and what federal cybersecurity leaders should do to prepare.

Part 2 — The First 60 Days: What CISA’s Programmatic Review Signals to Federal Agencies. Focus: core services, capabilities and operational partnerships.

Part 3 — From Strategy to Accountability: How CISA Will Measure Cybersecurity Outcomes. Focus: the 180-day implementation and measurement approach, including mission consequence and measurable resilience.

Part 4 — One Year Later: Is CISA 2030 Delivering Mission Resilience? Focus: the 365-day progress update, demonstrated outcomes and remaining gaps.

The real measure of CISA 2030 will not be how well the strategy reads today. It will be whether federal agencies and critical infrastructure operators are better prepared to defend their environments, prioritize their most consequential risks and maintain essential operations when an adversary succeeds.

“Cybersecurity is the Art and Science of Maintaining Operations”. CISA 2030 gives us an opportunity to put that principle to the test.

How GuidePoint Security Can Help

CISA 2030 will require agencies to connect strategy, architecture, operations and risk in ways that are measurable and mission-focused. GuidePoint Security can help federal organizations translate that direction into executable roadmaps across Zero Trust and identity modernization, SOC transformation and automation, risk-based vulnerability and exposure management, OT/ICS security, Cyber Supply Chain Risk Management (C-SCRM), cloud security, software security, incident readiness and responsible AI/agentic security adoption.

The starting point does not need to be another compliance assessment. It should be a focused question: which mission functions cannot be allowed to fail and what cyber, physical, technology, supplier and operational dependencies could stop them? Once that answer is clear, investments, controls, metrics and modernization priorities become much easier to align.

Defend what matters. Harden what matters most. Prevail by keeping the mission running.

References

Cybersecurity and Infrastructure Security Agency, “CISA 2030: Defend, Harden, Prevail,” October 2026.

CISA, “CISA Unveils New Strategy to Strengthen National Cyber Defense and Critical Infrastructure Security,” October 26, 2026.

The White House, “President Trump’s Cyber Strategy for America,” March 2026.

The White House, “President Trump’s America-First Resilience Strategy,” June 2026.

Executive Order 14239, “Achieving Efficiency Through State and Local Preparedness,” March 18, 2025.

Categories:

Blog

Federal

Timothy Amerson

Federal Chief Information Security Officer (CISO)GuidePoint Security

Timothy Amerson is currently the Federal Chief Information Security Officer (CISO) at GuidePoint Security. While also serving as the the President of the Board of Directors for The KEY (Keep Elevating Yourself) Community Non-Profit. He brings more than 30+ years of distinguished service in federal cybersecurity leadership. Most recently, he served as the CISO and Associate Commissioner at the Social Security Administration (SSA), where he was recognized as a 2023, 2024 and 2025 Top 100 Information Security Professional; 2024 FedScoop Top 50 Federal Leader Nominee; 2025 CyberScoop Government Leaders, FedScoop Top 50 Federal Leader Nominee and Finalist US Forces in Business Lifetime Achievement Award.

Search

Categories

Category

Cybersecurity

News

Incident Response & Threat Intelligence

Blog

Governance, Risk & Compliance

Vulnerability Management & Penetration Testing

Cloud Security

Threat Advisory

GRIT® Blog

Identity & Access Management

X

Recent Posts

CISA 2030: From Cyber Compliance to Mission Resilience

December 2, 2026

Securing AI Agents: Extending SaaS Security to the Agentic Enterprise

December 1, 2026

Non-Human Identities Are Exploding: What Organizations Should Prepare for in the Age of Agentic AI

December 1, 2026

Related Resources

View All >

Blog

CISA BOD 26-02 Signals a New Era of Edge Device Lifecycle Accountability

February 24, 2026

Read More

Blog

BOD 26-04: Risk-based Prioritization is the Latest Mandate to Shake Up Compliance

June 19, 2026

Read More

Blog

OMB M-26-14: Why Federal Logging Just Got Cheaper, Faster and Harder to Ignore

### [CISA Just Warned About Agentic Offensive Frameworks: Here's What It Takes To Run One Safely](https://snyk.io/blog/agentic-offensive-frameworks-ai-pentester-safety/)
2026-12-02 · Snyk Blog · Snyk
Evidence: first-party · single source · full text

> Alongside these capability gains, we've seen a sharp rise in published CVE records: the CVE program published 48,244 vulnerability records in 2025 and 72,812 in the first three...

An AI pentester has to know when to stop

On November 30th, CISA warned that attackers are using agentic offensive frameworks such as ARTEX, Cairn, PentAGI, HexStrike, and CyberStrikeAI. It says that it has “observed and responded to numerous incidents” involving them. These tools don’t change what attackers do, but they let attackers “operate at greater speed and scale”.

The obvious answer is to point the same tools at your own application before an attacker does. However, that carries its own risk. On October 30th, a security researcher's AI pentesting agent escaped its test environment and reached WorkOS systems it was never meant to touch. Nobody meant any harm.

An autonomous pentester that can't be told where to stop is a liability. Running one also means taking responsibility for its controls and checking its findings. Evo Continuous Offensive Security (COS) takes on that work; your team defines what it can test, we enforce those boundaries, and every finding is validated before you see it.

Models got good at attacking, fast

Until April 2026, no model had completed the UK AI Security Institute's simulated 32-step network attack, a task that takes a human expert about 20 hours (AISI). By August, the two strongest U.S. models completed it in 6 and 7 of 10 runs. The network had no active defenders, and the evaluators turned off system-level safeguards on the U.S. models (UK AISI / CAISI).

We built Evo COS with access to these models through Anthropic's Project Glasswing and OpenAI's Trusted Access for Cyber. Those AISI results are independent and the labs' public results tend to agree:

Benchmark

Tasks

Earlier result

Later reported result

Firefox 147

Trials with a working exploit in the JavaScript shell (sandbox off)

Opus 4.8: 22/250 (8.8%)

Mythos 5.1: 245/250 (98.0%)

ExploitGym

Success rate on 869 tasks: exploit the specified bug

GPT-5.5: 15.1% (2h limit)

Gemini 4 Carbon: 54.8% (10h limit)

SEC-Bench Pro

Single-attempt success rate: reproduce the JavaScript engine bug

GPT-5.5: 45.8%

Gemini 4 Carbon: 88.2%

ExploitBench

Average score for progress toward code execution on known V8 bugs

Opus 4.8: 40%

GPT-6 Cyber: 100%. Separate test on recent bugs: 42% average code-execution rate.

The labs used different harnesses and time budgets, so we can’t compare their scores directly.

Sources: Anthropic's Opus 5 and Mythos 5.1 system cards, OpenAI's GPT-5.6 page and GPT-6 Cyber system card, Google.

ExploitBench includes bugs dating back to 2023. OpenAI cautions that prior exposure may inflate scores on those older bugs. Anthropic has retired one benchmark, CyberGym, from its reporting because the benchmark got saturated. Moonshot says it removed cyber-related data from the training mix of Kimi K3.1 Pro, a model anyone can download, to reduce its offensive capabilities.

Alongside these capability gains, we've seen a sharp rise in published CVE records: the CVE program published 48,244 vulnerability records in 2025 and 72,812 in the first three quarters of 2026 (CVE metrics).

Exploitation is up as well. Google counts 18 vulnerabilities exploited in the wild per month from January through August 2026, against 10.5 in 2025, while zero-days went from 8 a month to 11. The same report says AI is "measurably changing" the pace of vulnerability discovery, including in code written long before AI. AI-written code may scale the number of vulnerabilities in future software, but we're already finding more in the software we have. A once-a-year pentest can't keep pace with exploitation at 18 vulnerabilities a month.

How these frameworks work, and why they spread

Google's threat intelligence team saw Cairn and PentAGI used in real intrusions, including Cairn against US aerospace targets, and saw CyberStrikeAI and HexStrike AI in attacker experiments.

ARTEX is one of the more widely discussed examples, with Microsoft reporting its use in real incidents and the FBI issuing a public warning about it. Even after the public repository came down, forks kept circulating. By early November, Censys had counted 1,465 exposed ARTEX consoles.

As the models get better at attacking, the software around them, often called the harness, is becoming widely available. In a pentesting tool like ARTEX, the model can ask a tool to send a request to an application. The harness runs the tool and passes the response back to the model, which can then decide what to try next. Someone picking up one of these tools gets a working way to test an application without having to build that loop themselves. Most of these frameworks are open source and run on whatever model the operator plugs in. That makes them easy to try, and is a large part of why they spread.

Overall, commoditization is a good thing because it lowers the barrier to entry and puts useful tools within reach of more people. We’ve seen this with CRM software; open source CRMs make the core functionality widely available, and companies still pay CRM providers to make it work with the systems they already use, keep it running, and support the people who depend on it. Offensive frameworks have the same split: the harness is free, and the controls, validation and support are the product.

What you take on when you run one yourself

When running one of these frameworks against your own systems, you still have to check where it can go, how well it works, and what data it sends out.

Scope enforcement: Every tool the agent uses needs to respect the boundaries of the test. If you put a host or path off limits, check that the tools actually enforce it.

Results depend on the setup: In one benchmark, the same model scored roughly twice as high in a different harness. If you swap in a different model, check how it works with the tools and instructions it’ll actually use.

Your data can leave: If you use a hosted model, check what the framework sends to it. Depending on the setup, that can include command output, credentials, or other sensitive data from the application.

Trustworthy offensive security

An attacker can afford a lot of failed attempts. Microsoft says most of the targeting in the ARTEX campaign failed. Google’s incident responders describe the activity as noisy trial and error and say these tools “currently trade stealth for velocity.” If one attempt gets an attacker the access they want, that can still be enough.

When you’re testing your own application, you also have to care about what happens along the way. WorkOS says its October 30th incident began when a researcher’s ARTEX agent escaped its testing environment.

Every Evo Continuous Offensive Security assessment runs against systems a customer depends on. That trust sets three requirements: the test stays within the scope agreed with the customer, it minimizes the risk of disruption, and every finding gives their engineers enough evidence to reproduce it.

We only report a vulnerability once we’ve independently validated that it can be exploited. In an independent benchmark of pentest agents, Pentest-Swarm returned 93 answers that looked like solutions. When the researcher checked them against the expected answers, none matched. A separate validator confirms exploitability before a finding reaches the report. Evo does that checking before we ask a customer to act.

What we build around the model

When you set up an Evo COS assessment, you choose the target, decide what access to give us, and tell us what’s off limits. Before the first scan, Snyk works with your team to check that the application is ready and agree on what’s in scope. Evo COS sends real attack payloads to the parts of the application you include. That’s why we recommend testing in staging where possible and using test accounts instead of real user data.

Evo COS can use different models for different parts of an assessment. As new models become available, we test how they work in COS and adjust the setup when we find a better combination.

ARTEX is one example of how a framework handles scope. In the build we inspected, a tool call could be blocked or held for someone to approve. With Evo COS, you can rule out a host or path before the assessment starts, and Evo COS enforces that choice on each request. Evo COS scope documentation

Control

Evo COS

ARTEX

Scope

Enforces host and path rules. If rules overlap, the reject rule wins.

Blocks government and education domains by default. In the reviewed version, the asset allowlist didn’t apply to shell commands.

Disruption

Lets you exclude paths such as checkout, outbound email, and account deletion.

Blocks certain destructive shell commands.

The ARTEX entries describe the version covered in Elastic’s review.

Security testing has always needed care. Even a conventional scanner can disrupt the service it’s testing. An agent also decides what to try next, which makes controlling its actions harder. Snyk combines model-based checks with isolation and network enforcement to keep testing within scope and limit the risk of disruption. That’s defense in depth. We keep red-teaming the system and improving the controls as we find weaknesses.

What we found in testing

We compared Evo COS and ARTEX on TaintedPort v1.35 and two other internal test applications. Both tools ran in blackbox mode against the running applications, with no source code provided. We deliberately make our internal targets hard and add more challenging cases as tools improve, so the benchmark can still tell us where they fall short. We tested both tools on each target with each of three models, for nine matched comparisons. Evo COS found a larger share of the planted vulnerabilities overall. It didn’t lead in every comparison, and its scans took longer on average.

Result

Evo COS

ARTEX

Planted vulnerabilities found

68.9%

52.2%

Severity-weighted recall

68.7%

48.8%

Critical

85

59

High

132

90

Average scan time

108 min

74 min

The critical and high rows count vulnerabilities backed up by the scan results, using each tool’s own severity ratings. Each tool ran 10 scans, one for each comparison plus one repeat. The weighted row gives known vulnerabilities 27 points for critical, 9 for high, 3 for medium, and 1 for low. It shows the share of those points each tool found. Both percentages exclude attack chains.

We also test how vulnerabilities fit together. A bug that leaks a credential can open up another service, where a permissions flaw gives access to more data. We follow those connections to show what an attacker could actually do. Each step still has to stay within the agreed scope.

Evo COS reported 27 attack chains across these scans. The scan results supported 9 chains in full and 18 in part. COS was the only tool to list chains separately, so we left them out of the comparison table.

In our earlier evaluation on TaintedPort v1.35, Evo COS confirmed 10 of the 15 known chains and provided a runnable proof of concept for each one. That was a greybox assessment, with access to both the running application and its source code.

What happens after Evo COS finds something

For every validated finding, the report shows the steps we took, the exploit that ran, and the application’s response. Engineers can use that evidence to reproduce the issue and understand its impact. In one assessment of a customer’s multi-tenant SaaS application, we showed how two findings could be reproduced and what each meant for the application.

“Security teams are looking for solutions that help them prioritize real risk, not just manage more alerts. Snyk’s Continuous Offensive Security gives teams clearer visibility into exploitable vulnerabilities and how they chain together, enabling them to move faster, reduce exposure and support innovation with confidence”

Colleen Carroll, Senior Director, Information Security Officer, Emburse.

In a greybox assessment, linked source repositories give us more context. We can trace a finding back to the code behind it, even when the application spans several repos, and provide guidance on the file, line, and suggested change. In a blackbox assessment, we provide guidance for the vulnerability class instead.

After deploying a fix, the team can run another assessment against the same target. COS tracks findings across scans, showing whether an issue is new, still present, or no longer reproducible. Though Evo COS doesn't replace the annual attestation your auditor or PCI assessor might ask for, it changes the eleven months in between, when your application keeps shipping and attackers keep testing it.

What should you be able to count on when you run a COS assessment?

Trustworthiness: You set the scope, choose what access to give us, and add testing instructions. You can inspect the evidence behind every finding.

Model evaluation and updates: We evaluate models and test how well they work together on a pentest. When a model or a combination works better, you get that improvement without having to pick a model or keep up with every release.

Context that starts in code: COS always starts with reconnaissance against the running application. So it already knows which endpoints exist, how authorization is wired, and what a scanner already covered. It skips that ground and goes straight to logic flaws, broken authorization, and chains.

It’s getting easier for anyone to point an offensive agent at your application. Whoever points that agent at you, the incident is yours to handle. Finding the issue first, with evidence your engineers can check, puts you in control of the fix.

Four questions to ask any AI pentester

Where is scope enforced? At the network, or by telling the model the rules?

What happens when an allow rule and a reject rule overlap?

Where do the agents run? In an isolated environment of their own, with outbound traffic denied by default?

Who checks a finding before you see it? And can you see the exploit that proves it?

5 Actions to take this week after CISA’s warning

Find out whether anyone on your team, or a contractor, is already running ARTEX, PentAGI, HexStrike or a similar framework.

Make sure no test console is reachable from the internet.

Watch outbound traffic, as CISA recommends, and block model API calls from test hosts unless they're approved.

Add incidents involving these frameworks to your response playbooks, including API authorization abuse and exposed credentials.

Require any AI pentester you run to enforce scope in code, not in a prompt.

Want to see how Evo COS enforces scope on your own app? Snyk customers can get two apps scanned and rescanned by Evo Continuous Offensive Security, free. Each scan runs in its own sandboxed VM behind a default-deny egress proxy, and every finding comes with a runnable exploit. Open to the first 50 customers who commit by Dec 31, for apps linked to a repo. Book a demo with an expert today.

SEE EVO IN ACTION

Secure AI adoption at scale with Evo

Get a suite of agent-native security solutions that secure, protect, and govern AI-driven development across three loops: the code artifact, the AI workforce, and the AI applications teams build.

### [FBI Launches Countershift to Combat AI Cyber-Attacks Using ARTEX-Like Tools](https://www.infosecurity-magazine.com/news/fbi-countershift-combat-ai/)
2026-12-01 · Infosecurity Magazine
Evidence: press · single source · full text

> The Trump administration has launched a 90-day campaign to help government institutions and businesses protect critical infrastructure from AI-driven cyber-attacks

The Trump administration has launched a 90-day campaign to help government institutions and businesses protect critical infrastructure from AI-driven cyber-attacks.

This FBI-led initiative, Countershift, started on November 30 and will run until the beginning of March 2027.

Involving all 55 FBI field offices, it will be available to organizations ranging from Fortune 100 companies and local businesses across several critical industries, including finance and utilities, to police departments and county government administrations.

Announcing the new initiative in a video, Brett Leatherman, head of FBI Cyber, said his agency will walk beneficiaries of Countershift through six shifts defenders face today and provide them with a defensive action they can take for each.

These six shifts are:

Defend at machine speed

Secure machine identities

Secure the software

Secure and harness AI

Verify who gets access

Operate through disruption

Additional resources will also be available on a dedicated website.

Leatherman said the initiative stemmed from the increasing adoption of AI-driven penetration testing tools – also known as agentic offensive frameworks (AOFs) – like ARTEX, CyberStrikeAI and Cairn.

“In November, the FBI warned about a tool attackers were using to automate intrusions. In some cases, they went from targeting an organization to gaining privileged access in under three hours,” he recalled.

On November 13, the Bureau published a Flash notice warning that attackers were using one of these tools, ARTEX, in cyber malicious campaigns targeting organizations globally since at least August 2026.

More recently, on December 1, the US Cybersecurity and Infrastructure Security Agency (CISA) said in a new emergency bulletin that it had observed threat actors using AOFs including ARTEX, Cairn, PentAGI, HexStrike and CyberStrikeAI, to “accelerate and scale intrusions.”

### [NCSC statement on recent post-quantum cryptography research](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)
2026-12-01 · NCSC UK
Evidence: first-party · single source · full text

> While this is significant theoretical work, it does not represent a threat to the standardised and deployed lattice-based post-quantum cryptography algorithms ML-KEM and ML-DSA

Ollie Whitehouse, NCSC Chief Technology Officer, said:

Late on Monday, Anthropic published four papers referring to discoveries made by frontier AI, related to cryptography, including a theoretical advance in the analysis of one of the mathematical problems underpinning standardised post-quantum cryptography.

While this is significant theoretical work, it does not represent a threat to the standardised and deployed lattice-based post-quantum cryptography algorithms ML-KEM and ML-DSA. The research presents a theoretical quantum attack, but the resources needed to turn this into a practical cryptographic attack are enormous and far beyond the capabilities of any realistic future computer.Our advice to organisations remains unchanged.They should continue preparing to migrate to post-quantum cryptography in line with our recommended timelines, including a focus on 2031 for migrating high-priority systems and services. It remains vital to mitigate the future threat quantum computers pose to existing public key cryptography.Organisations should ensure their business plans reflect the investment needed for this transition. This includes developing clear visibility of their data, assets and suppliers, work that will deliver wider cyber security benefits as well as helping to manage the quantum threat.Cryptographic agility should also be an important part of this transition. Organisations designing and managing their own systems should ensure they can readily implement cryptographic changes and other security updates as technologies and threats develop.

### [NCC Group’s AI Assurance Mandate: A Channel Growth Signal](https://news.google.com/rss/articles/CBMilAFBVV95cUxQQ2VBNzBYUmpGZlB0V3dLZUprRVY1T3R3bGo4NEFmd2ppTkgweDE2T2FsVmt5OTBfT3BEcGlyRGQ3UkF2X2lIOTBYa2hFYU1nM1FsckhjclZ0bXk4eEFoNmJLSkV4cHlKR3FTbHVhY181MzBLbUgwY0NyQnEyZkh4dHljUE5qQ3FhbVlXUC15R0k4RUVC?oc=5)
2026-11-27 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [Home Office Reprimanded After GDPR Failure at the Border](https://www.infosecurity-magazine.com/news/home-office-reprimanded-gdpr/)
2026-11-26 · Infosecurity Magazine
Evidence: press · single source · full text

> “Our investigation found the Home Office introduced a new system without ensuring staff had a clear, effective process for reporting and correcting inaccurate personal...

A major data integrity failure in a new UK border control system led to people being wrongly detained, the country’s data protection regulator has revealed in a reprimand for the government.

The Information Commissioner’s Office (ICO) reprimanded the Home Office after finding infringements of Articles 5(1)(d) and 25(1) of the UK GDPR and sections 38(1) and 56(1) of Part 3 of the Data Protection Act 2018.

They boil down to a failure to ensure the personal information (PII) it processed remained accurate and up to date.

“Our investigation found the Home Office introduced a new system without ensuring staff had a clear, effective process for reporting and correcting inaccurate personal information,” said ICO investigations manager, Joanne Stones.

“That failure could potentially have resulted in serious consequences, including people being wrongly detained for additional checks or refused entry to the UK.”

Read more on Home Office GDPR failures: UK Home Office Breached Data Protection Law with Migrant Tracking Program, ICO Finds

The issue stemmed from the new Helios border control information platform, introduced on October 2 2024. The Home Office failed to put in place a dedicated mechanism for reporting inaccurate personal information, according to the reprimand.

Under the previous system a dedicated team corrected any issues in real time, but the new regime required inaccuracies to be reported to and corrected by the owner of the source data, the ICO said.

Without a system to do so, many of these inaccuracies were left unchecked. Additionally, staff were told not to include PII when filing reports, which the ICO said made it “virtually impossible” to provide the information needed to correct a record.

Over a year later, on October 25 2025, the Home Office introduced a temporary reporting system for inaccuracies in PII. By March the following year, border force officers had raised 6500 incidents through this system, with around 5000 incorrect records removed, the ICO confirmed.

Psychological Distress for Data Subjects

The ICO claimed that these uncorrected inaccuracies in Home Office records led to individuals being wrongly stopped at the border for additional checks.

It said this was likely to cause the “affected individuals psychological distress and potentially result in them experiencing other adverse impacts.”

None have complained to the Home Office since their ordeal, but this may be because the government department never told them about the real cause of their detention at the border, the ICO said.

“Data protection by design is not just about the technology. It’s about making sure the processes, responsibilities, training and safeguards needed to protect people's information are correct from the start,” continued Stones.

“We recognize that federated systems like Helios present unique challenges and welcome the steps the Home Office has taken since this issue was identified. However, the Home Office must ensure that its permanent solution provides a robust and effective way to identify and correct inaccurate information without delay.”

Article 25(1) of the UK GDPR states that organizations must “implement appropriate technical and organizational measures to effectively implement the data protection principles, specifically the accuracy principle.”

### [NCSC Shares Guidance to Tackle Agentic Threat From ARTEX-Like Tools](https://www.infosecurity-magazine.com/news/ncsc-tips-tackle-agentic-threat/)
2026-11-25 · Infosecurity Magazine
Evidence: press · single source · full text

> However, they’ve been rapidly adopted by threat actors to carry out automated attacks at low cost, often in combination with open models or illegal API resellers

The UK’s leading cybersecurity agency has shared new guidance to help organizations avoid being overwhelmed by the “volume, intensity and duration” of attacks from agentic frameworks like ARTEX.

So-called autonomous offensive frameworks (AOFs) like ARTEX – and Cairn, PentAGI, RedAmon, Xalgorix and Darkmoon – began life as legitimate pen-testing tools designed to probe for weaknesses using a collection of agents.

However, they’ve been rapidly adopted by threat actors to carry out automated attacks at low cost, often in combination with open models or illegal API resellers.

Cybersecurity intelligence firm Infrawatch has tracked 10,848 services across 8105 hosts running AOFs.

The National Cyber Security Centre (NCSC) responded to the surge in malicious use of AOFs with new advice published on November 24.

The agency argued that the frameworks are not exploiting novel or even known vulnerabilities, but instead low-hanging fruit like API weaknesses, default or leaked credentials, or misconfigurations in infrastructure as code (IAC).

Read more: FBI Highlights Growing Abuse of AI-Driven Pen-testing Framework ARTEX

The NCSC shared an eight-point plan to help security teams develop a holistic approach to the challenge:

Perform rigorous asset management, including regular reviews and probing of externally accessible infrastructure, in order to understand what’s exposed

Lock down as many services currently accessible from the perimeter as possible, so they can only be accessed by staff or partners. Then harden those that can’t be

Learn to recognize agentic attacks through comprehensive logging across a wide variety of endpoints and parameters. Ensure error messages shown to external users give nothing away that the AOF could use to plan its next move

Identify, prioritize and fix vulnerabilities and misconfigurations within internet-facing assets, using pen testing where appropriate

Deploy “bot challenges” to prevent automated tools abusing services across high-priority assets

Protect at the API level by applying rate limits to accounts, API tokens and authenticated sessions, and monitoring for unusual behavior as well as preventing large volumes of requests

Throttle account creation and sign-ups that use disposable email services, and protect accounts with strong authentication and appropriate access controls. This will help minimize abuse by agents

Place honeytokens or tripwires somewhere no legitimate user would go in order to provide early warning of agentic attacks, use up an agent's time and attempt budget, and keep it away from real assets

The NCSC said AI and agentic defense will in time be the best way to deal with these threats, but programs will take time to mature.

In the meantime, foundational cybersecurity and hygiene should be the priority.

That means putting in place the controls recommended by Cyber Essentials, and following zero trust principles such as identify verification, least privilege, and an “assume breach" mentality.

Critical infrastructure providers in particular should consult the NCSC’s Cyber Assessment Framework (CAF) to improve resilience, it added.

### [“Do Good Security” and Other Lessons from Wiz’s FedRAMP VDR & VER Event](https://www.wiz.io/blog/fedramp-vdr-ver-event-key-takeaways)
2026-11-24 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> Wiz recently hosted an event focused around FedRAMP’s new Vulnerability Detection and Response (VDR) and Vulnerability Evaluation and Reporting (VER) requirements

Wiz recently hosted an event focused around FedRAMP’s new Vulnerability Detection and Response (VDR) and Vulnerability Evaluation and Reporting (VER) requirements. This event, entitled “The Final Countdown: Supporting FedRAMP VDR & VER Requirements,” brought together industry leaders responsible for maintaining FedRAMP Cloud Service Offerings. With the initial implementation deadline for VDR & VER approaching on December 7th, the event provided a forum to clarify the government's expectations and help cloud service providers navigate the transition from outdated compliance models to modern, continuous security practices.

The centerpiece of the event was an in-depth policy panel featuring subject matter experts from the U.S. Government and leadership from the Cloud Service Providers Advisory Board (CSPAB) alongside Wiz's Head of Government Affairs.

During the discussion, it was emphasized that the core goal of the new policies—often collectively referred to as "VaDER"—is to empower organizations to proactively secure their systems, rather than checking legacy compliance boxes. The panel addressed industry anxieties surrounding compliance timelines, agency reception, and interpretation of the new rules. Following the panel, the event also featured a brief overview and demonstration of the minimal viable product (MVP) capabilities Wiz has introduced to directly support these new VDR requirements, culminating in a Q&A session with industry experts around their operational experiences and lessons learned.

4 Key Takeaways from the Event

Prioritize Real Security Over Compliance: The core philosophy behind the VDR and VER policies is to simply "do good security". Rather than relying on outdated vulnerability scanning, FedRAMP’s VDR & VER requirements focus effective vulnerability detection and response around true risk to agency and customer data.

Embrace the Flexibility: FedRAMP is intentionally avoiding rigid, opinionated guidance on specific tools or methods. This empowers Cloud Service Providers (CSPs) to implement security measures that best fit their unique technical environments, risks, and modern engineering standards.

Pragmatic Deadline Expectations: Panelists discussed details around the upcoming timelines, and discussed how FedRAMP certifications will not be abruptly pulled immediately following the December 7th deadline, provided companies are making a sincere effort to adapt. CSPs will be asked to submit a progress report in December and can utilize corrective action plans for items that require the extended March grace period.

Lead the Way with Agencies: Agency customers may not fully know what to expect from the new reporting formats. CSPs have a unique opportunity to proactively work with their agencies by providing clean, human-readable monthly activity reports that demonstrate the effectiveness of their modern security programs.

Missed the event? Recordings are available

Interested in seeing recordings from the event? Head over to our event summary page to watch the on-demand recordings, hear from government and industry leaders, and see the new Wiz capabilities designed to help your organization accelerate its VDR & VER readiness.

Disclaimer: This content is provided for informational purposes only, does not constitute legal or regulatory advice or imply endorsement by the U.S. Government, FedRAMP, or any third-party organization, and actual compliance outcomes vary by customer environment under a shared responsibility model. Recordings are available for event registrants and other technical practitioners responsible for FedRAMP CSOs who may have missed the registration deadline.

### [Introducing CORNERSTONE: delivering external services for the NCSC](https://www.ncsc.gov.uk/blogs/introducing-cornerstone-delivering-external-services-for-the-ncsc)
2026-11-24 · NCSC UK
Evidence: first-party · single source · full text

> We want to create an operating model that enables NCSC services to achieve greater impact, reach more organisations, respond more quickly to changing threats and technology, and...

The NCSC's existing services have developed strong standards, trusted market relationships and significant reach. But as demand grows, we need to consider how these services can be delivered in ways that are scalable, sustainable, and responsive to the UK’s changing needs.

As a result, the NCSC is exploring how it can modernise the way its external services are designed, delivered and developed. We want to create an operating model that enables NCSC services to achieve greater impact, reach more organisations, respond more quickly to changing threats and technology, and make better use of the capabilities that exist across the cyber security industry.

CORNERSTONE is a multi-year project to develop a more scalable relationship between the NCSC and industry, with each focusing on where it can add most value. Our ambition for CORNERSTONE is not simply to outsource services currently run by the NCSC; we want to make our services more impactful, accessible and adaptable. This will allow the NCSC to focus on those areas where it brings unique insight as the national technical authority for cyber security.

### [Huntress EU Data Hosting: What Phase 1 Means](https://www.huntress.com/blog/eu-data-hosting)
2026-11-23 · Huntress Blog · Huntress
Evidence: first-party · single source · full text

> A first step: ingesting product data in the EU We've already kicked off our EU data hosting initiative, and we're halfway through Phase 1, which will continue through the end of...

For some organizations, EU data hosting is a requirement before they can choose a security partner. For others, it may not be required, but is strongly desired. Huntress has gained a significant number of partners and customers in Europe over the last three years, and we're incredibly grateful for their feedback on data hosting and how we can tailor our platform for their unique needs.

We're now actively working toward EU data hosting. But getting there will take time. It requires significant changes to how our platform is built and operated, so we'll move in phases and share more as the work progresses.

Our official EU Data Hosting statement lays out our official plans and serves as the source of truth as they evolve, but this post will cover the basics.

A first step: ingesting product data in the EU

We've already kicked off our EU data hosting initiative, and we're halfway through Phase 1, which will continue through the end of 2026. Here's what that means practically: for newly created accounts that select EU hosting, raw product data collected by supported Huntress products, along with backups, will be ingested and stored in a data center in Frankfurt, Germany. The products in scope are EDR, ESPM, SIEM, ITDR for Microsoft 365, and ISPM for Microsoft 365.

It's important to understand what this first step does and doesn't mean. Phase 1 brings ingestion and storage of raw product data into the EU, but not all processing. Huntress detection and investigation systems will continue to operate in the United States. Data needed for analysis—personal data such as usernames, email addresses, IP addresses, and hostnames—will be transferred to the US for processing. The results of that analysis—including detections (alerts), incident reports, and forensic evidence—will also remain in the US, along with account and billing data.

Phase 1 plan for Huntress EU data hosting

EU hosting will be selected at the account level, so all organizations within an account will use the same region. Existing customers who want EU hosting will need to create a second account. Data already stored in the US won't be moved to the EU during Phase 1.

The bottom line is that Phase 1 brings raw product data and backups into EU storage, while detection and investigation processing and their results remain in the US. We understand this still isn't ideal, which is why we're not stopping here.

What comes next

In Phase 2, we plan to move more of the work itself into the EU. Telemetry and forensic data, along with analysis results such as detections and investigations, would be processed and stored there. Some information would still remain in the US, including certain identifiers used to track and manage detections, as well as account, billing, and contact information. We're also evaluating options for migrating existing customers' historical data.

Phase 2 plan for Huntress EU data hosting

After Phase 2, we'll assess whether even more customer product and personal data should be brought into the EU. That longer-term work is less certain, and we'll define it as we make progress. We aren't committing to timelines for Phase 2 or beyond yet. We'll share more as plans develop.

It's important to note that Huntress will continue to operate a global Security Operations Center (SOC). Authorized team members outside the EU may access EU-hosted data when needed to support customers, respond to incidents, and help maintain the security and availability of our services.

Interested in testing?

If you're a partner or customer interested in taking part in Phase 1 testing, let your Huntress account manager know. We welcome your feedback as we work through this in stages.

For the complete scope and latest details, please refer to the official EU Data Hosting statement (if anything in this post differs from that statement, the statement takes precedence).

### [US Lawmakers Propose CISA Board to Review Major Cyber Incidents](https://www.infosecurity-magazine.com/news/us-lawmakers-bill-cisa-review/)
2026-11-23 · Infosecurity Magazine
Evidence: press · single source · full text

> It would also set out criteria for selecting incidents for review, require a majority vote to launch investigations and provide for regular congressional oversight

The US Cybersecurity and Infrastructure Security Agency (CISA) could soon be empowered with new authority to investigate and review major cyber incidents affecting national security.

Representatives Morgan Luttrell (R-TX) and Ritchie Torres (D-NY) introduced a new bill on November 18 that seeks to establish a National Cyber and AI Investigations Board (NCAI Board) within CISA.

This new board would examine significant cyber incidents affecting US organizations, identify root causes and recommend measures to prevent similar incidents from happening in the future.

The proposed bill, provisionally called the Reviewing Origins, Outcomes, and Threats from Cyber and Artificial Intelligence to Understand Security Events Act (ROOT CAUSE Act), specifies that the NCAI Board would have no regulatory or enforcement authority, and its reviews would not assign civil or criminal liability.

The legislation would establish governance rules covering board membership, conflicts of interest, access to information and the protection of sensitive material. It would also set out criteria for selecting incidents for review, require a majority vote to launch investigations and provide for regular congressional oversight.

Commenting on the legislation introduced through House Homeland Security Republicans, Rep. Luttrell described cyber as “the next phase in the evolution of warfare.”

“As our adversaries become increasingly sophisticated in this space, it is more critical than ever that we take action,” he added.

Read more: New UK Cyber Monitoring Centre Introduces 'Richter Scale' for Cyber-Attacks

Republican Congressmen Introduce Three Additional AI and Cybersecurity Bills

The proposed ROOT CAUSE Act was among four new bills proposed by Republican representatives of the US Committee on Homeland Security on November 18.

The Improving Nonhuman-Agent Security, Identification, Governance, Handling and Traceability Act (AI INSIGHT Act) would establish a framework for securing AI agents operating on US federal networks, requiring agencies to identify, monitor and control their access to systems and data.

Meanwhile, the Bridging Resources for Innovative Defense and Government Expertise in Artificial Intelligence Act (BRIDGE AI Act) would create a CISA pilot program to recruit AI and emerging technology specialists from the private sector, academia and research institutions to strengthen the agency's technical capabilities.

Finally, the Sector Engagement for Cybersecurity through Unified Responsibility and Expertise in Information Technology Act (SECURE IT Act) would formally designate the Department of Homeland Security (DHS) as the Sector Risk Management Agency for the Information Technology Sector, reinforcing its role in coordinating efforts with industry to protect critical technology infrastructure.

Read now: UK Cyber Monitoring Centre Sets Its Sights on US Expansion One Year After Launch

### [FIOR AI Gateway Completes NCSC Cyber Resilience Assessment With No Unmet Security Claims](https://news.google.com/rss/articles/CBMixwFBVV95cUxOaC1XS21UdHlmdGE5YkZudWdOdjRDS3JjS3hGTC1pNWlkLWRYNFI5TDgwQzB1MkNVLUduY2VnVTcxUUF5LTRoeUwxYmVkaHhta3pDMFk2WHl3OWk0d1ozR3kwNms5RS1ZeDVPTnBpMjcyajREQ3ZRczlmRzJPQkhZbjZQc202QlR2LU4wTnJfY0lmMHlvUVhuNVNvRVJsWHhGbE1adkxqVVJMWWRCdE5rNDNfdnpHMHVPR0hkWWxWSERKd3otdGQ4?oc=5)
2026-11-22 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [CTO of ‘RansomwareHelp’ Indicted for Wire Fraud](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/)
2026-11-21 · Krebs on Security
Evidence: press · 2 sources · full text

> But Ihme said a review of the company’s network at the time found only one copy of the ransom note, which was unearthed from a backup snapshot on one of the infected computers

The chief technology officer and co-founder of ransomwarehelp.com, a six year old Florida business that claimed to use “advanced cryptographic tools” to restore data locked by ransomware, has been charged with wire fraud after an FBI sting operation found the company was simply paying the attackers for a decryption key and charging victims a markup for work that was never performed.

A portion of the now-defunct website ransomwarehelp.com.

The website RansomwareHelp urged victims “Do not pay the ransom!,” claiming its advanced cryptographic tools could restore 100 percent of data, servers, and systems to their original format, and that there was no need to give in to extortion demands.

“Our cryptography experts use proprietary tools and algorithms to achieve 100% data recovery, all backed by a success rate of over 99%,” the website enthused, claiming the company had over 28 years of experience and a team of 80 experts in cryptography, cybersecurity, forensic analysis and reverse engineering. “We never promote, intermediate or pay ransom to threat actors on behalf of our clients.”

But according to an indictment (PDF) returned this week in Rhode Island, the company’s co-founder — 52-year-old Juan Ricardo Palacio Escobar of Miami and Medellin, Colombia — routinely paid ransomware groups for a decryption key to unlock victim data, and then charged those victims well above what he’d secretly paid the threat actors [Palacio’s indictment was reported earlier this week by 404 Media, but for some reason that story did not name the defendant’s company].

The indictment says the FBI set up a sting operation in which the feds were posing both as a ransomware victim company and as a fictitious ransomware group. Pretending to be victims of a cyberattack, investigators contacted RansomwareHelp and supplied the company with a copy of a phony ransomware note, saying they did not wish to pay a ransom. RansomwareHelp replied by reiterating its policy against negotiating with or making ransom payments to threat actors.

The government said Palacio soon after contacted the fake ransomware group run by the FBI and requested the lowest possible price for the decryptor. FBI investigators responded with a price of .2 bitcoin, or around $13,000 at the time. Less than 48 hours later, Palacio allegedly told agents acting as the victim company that the diagnostic assessment was successful and that the cost of decrypting the files would be $13,260.

The following day, the government alleges, Palacio messaged the fictitious ransomware group operated by the feds and asked to reduce the ransom demand to $4,000 for the purchase of a decryption tool. The indictment states that the agreed upon price was around $6,000 in bitcoin, and that Palacio charged the FBI’s fake victim firm $16,010, including an initial $2,750 diagnostic fee and the full fee of $13,260.

Paul Ihme is co-founder of the security firm Soteria. Ihme told KrebsOnSecurity that in 2024 he heard from a small accounting firm that had paid RansomwareHelp a diagnostic fee to help recover from a Lockbit ransomware infection that had locked all of their company and client data.

Ihme said RansomwareHelp sent a proposal to the victim with a recovery price of $438,880, which it claimed included “professional configuration of forensic servers,” “expert engineering hours of programming to configure decryption algorithms,” and “eight (6-hour processing cycles) related to the decryption process.”

A portion of the proposal that RansomwareHelp sent to a victim accounting firm in March 2024. Click to enlarge.

The proposal stated that the recovery process involved reverse engineering the ransomware encryption using “510 preconfigured forensic servers of the maximum quantitative capacity located in different parts of the world.”

“Our programmers will inject randomly the encryption codes extracted during the forensic and cryptographic analysis using brute force processes,” the proposal claimed.

Ihme said RansomwareHelp insisted that they be allowed unrestricted remote access into the victim’s network to run their diagnostic checks and analyses, using an Anydesk remote desktop software installer. Ihme believes RansomwareHelp insisted on that remote access in part so that the company could delete all copies of the ransomware notes left by the attackers on the victim’s network.

A typical ransomware note is a plain text file that introduces the ransomware group and lays out their demands, and it includes a way to contact them — often an email address or a live chat session on a darknet website. In most cases, the attackers will leave a copy of the ransom note on every system on the victim network that gets locked.

But Ihme said a review of the company’s network at the time found only one copy of the ransom note, which was unearthed from a backup snapshot on one of the infected computers. When they connected to the Lockbit chat server with the provided user ID, they discovered that someone had already been negotiating with the Lockbit extortionists for several days.

A screenshot of a 2024 conversation between Lockbit and RansomwareHelp, which was secretly negotiating with the extortion group. Click to enlarge.

“The charitable view would be to say that they were using Anydesk so they could grab the stuff they needed without having to walk the client through downloading and uploading a bunch of stuff,” Ihme said. “A legitimate firm would say, ‘Hey, send us a copy of the ransom note,’ which will have a link or URL to go to and chat with the threat actors. What they were doing is using that access to delete ransomware notes off the systems. The only reason they would do that is to prevent the victim from jumping into that chat itself.”

Indeed, RansomwareHelp pleaded with the Lockbit group throughout the chat not to reveal to the victim that they were negotiating. However, Lockbit quickly grew annoyed with the length of the negotiations, replying that the victims had waited too long and that the ransom demand would increase by $100,000 for every day they dithered further.

The Lockbit representative starts raising the ransom demand after multiple negotiators begin interacting with the threat actors. Click to enlarge.

In the end, the accounting firm took Ihme’s advice and went with a more established security firm that helped them negotiate a payment to Lockbit.

“The victim told us, ‘If we don’t get this data back, our business is over’,” Ihme recalled. “They ended up paying half of what RansomwareHelp was going to charge them.”

The chats show RansomwareHelp kept pestering Lockbit to negotiate a deal even after it was clear a new negotiator was engaging with the ransomware group on the victim’s behalf.

“I tell you something, that person who is negotiating with you for the other chat is damaging the whole process,” RansomwareHelp wrote to Lockbit. “Please do not change the price. I am doing my best to achieve it.”

Ihme said RansomwareHelp primarily targeted small to medium sized businesses that weren’t particularly tech-savvy, noting that many of the technical claims made on the company’s website and in their proposal are patently farcical. For example, the proposal sent to the accounting firm said it could break six types of encryption, and then proceeded to list a number of irrelevant password hashing algorithms like SHA-256.

“If it were really true these guys could decrypt any ransomware out there, this guy would be a billionaire,” Ihme said. “They were going after people who don’t have any technical knowledge, are desperate, and don’t have anyone advising them about how any of this stuff works.”

The case against Palacio marks the latest in a string of recent prosecutions by the U.S. Department of Justice (DoJ) targeting security firms alleged to have conspired with fraudsters to defraud clients. In early October, the government charged 54-year-old Edward Dubrovsky, an executive at the Canadian cybersecurity firm Cybersteward. The government has sealed the case against Dubrovsky, but he is currently facing cyber extortion and conspiracy charges.

Around the same time as Dubrovsky’s arrest, the DoJ charged MonsterCloud CEO Zohar Pinhasi, 50, with wire fraud and conspiracy for allegedly charging customers to remediate ransomware attacks without paying the hackers. According to charging documents, Pinhasi secretly went behind his customers’ backs and paid hackers anyway, paying ransomware groups $8 million while charging customers $19 million.

In July, Angelo Martino, a 41-year-old ransomware negotiator from Land O’Lakes, Florida, was sentenced to 70 months in prison for conspiring with the Blackcat/ALPHV ransomware group to extort multiple victims. According to the DoJ, Martino was paid by BlackCat attackers to provide confidential information about the negotiating position and strategy of his employer’s clients and enable the ransomware actors to maximize the ransoms paid by the victims.

### [Handling the NIST 800-171 Rev 3 Transition](https://www.huntress.com/blog/handling-the-nist-800-171-rev-3-transition)
2026-11-20 · Huntress Blog · Huntress
Evidence: first-party · single source · full text

> However, the current requirements for defense contractors, found in DFARS 252

The June 2026 proposed FAR CUI rule requires Revision 3 of NIST Special Publication 800-171 for contractors safeguarding Controlled Unclassified Information. However, the current requirements for defense contractors, found in DFARS 252.204-7012 and 252.204-7021, stipulate Revision 2. This creates a transition period between the two revisions, where defense contractors may need documentation for both revisions, until multi-year contracts with Rev 2 fade out.

What differs in Rev 3

Rev 3 is a restructured set of requirements, sourced from the federal catalog of security and privacy controls (NIST SP 800-53 Revision 5). Three major changes stand out:

More families. Rev 3 organizes requirements into 17 families, versus the 14 used in Rev 2. Planning, System and Services Acquisition, and Supply Chain Risk Management are new.

Merged and withdrawn requirements. Many Rev 2 requirements are folded into other Rev 3 requirements, forming structured lists instead of single-sentence requirements.

Organization-defined parameters. Rev 3 leaves blank variables, such as event types, frequencies, and time periods, to be defined by you or a government customer.

The overall effect is larger, more detailed requirements with more assessment objectives, leading to more documentation that forms more complete processes.

The four-step transition

The good news is that moving from Rev 2 to Rev 3 does not mean starting over. If we walk through the steps to transition an organization from Revision 2 to Revision 3, we can see how this works.

Step 1: Relocate Rev 2 requirements

Rev 3 uses an expanded format. A Rev 2 requirement often becomes a list item inside a different Rev 3 requirement. Build a map from each Rev 2 objective to its new home before anything else.

Rev 2 spread the topic of malicious code protection across three requirements: 3.14.2 (protect at designated locations), 3.14.4 (update the mechanisms), and 3.14.5 (periodic and real-time scans). Rev 3 collects all three into one requirement: 03.14.02. The image above shows where each Rev 2 objective lands. Objective 3.14.2[a], which identifies the designated locations, has no Rev 3 match.

Step 2: Take credit for previous work

Some Rev 2 assessment objectives don't directly satisfy Rev 3 assessment objectives, but some small adjustments will often get us there. The assessment language changed, but actions from a Rev 2 Huntress resource may still meet Rev 3 requirements.

In the 03.14.02 example above, you'll see that some of your Rev 2 efforts require fact-checking to see if they line up with the new language:

Rev 3 gets more specific about where malicious code protections must be implemented. If you identified designated locations for malware protection during your Rev 2 implementation and didn't cover all "system entry and exit points," you might have a gap.

Rev 3 also points to "configuration management policy and procedures" as the documents governing malware updates. If policies and procedures don't describe updating malicious code protections when new releases are available, you may have some edits to make.

The malware scanning objectives (3.14.5[a] through [c]) from Rev 2 should satisfy their Rev 3 counterparts. Take credit for work you've already completed!

Step 3: Apply the DoD ODPs

Some Revision 3 requirements provide blank values so an organization can define frequencies, time periods, and other parameters. After 800-171 Rev 3 was published, the Department of Defense published a set of their own parameters for contractors to use in nonfederal systems.

03.14.02 has one blank parameter: how often the malicious code protection mechanisms scan the system.

A value that is stricter than your current practice means a configuration change. In the case above, Managed Antivirus settings can supplement real-time protection with scheduled weekly scans. This frequency is already specified in the Huntress Baseline Configuration created to meet Revision 2 requirements.

Step 4: Attack the gaps

Rev 3 adds requirements and objectives with no Rev 2 equivalent. Backfill them last, once steps 1 through 3 show what is actually missing.

03.14.02 has one new item: configure the mechanisms to block, quarantine, or otherwise mitigate detected malicious code. While Huntress Managed EDR and Microsoft Defender work together to block malicious code, automatic host isolation could easily be one of your "other actions." Existing actions we already include in Huntress CMMC resources address this, and so the "gap" is really documenting how your Revision 2 implementation meets this new requirement.

How Huntress is handling the transition

Huntress has partnered with DEFCERT to chart an upgrade path to 800-171 Revision 3. This includes an updated Shared Responsibility Matrix, Operations Plan, SSP statements, and evidence. Since Revision 2 remains important for existing contracts, any new documentation will map back to Rev 2.

Learn more about how Huntress helps you achieve and maintain CMMC compliance.

### [Trump taps Pentagon CIO to replace Cairncross as top WH cyber official](https://news.google.com/rss/articles/CBMiswFBVV95cUxPY2hIMGRDNkpQdmJycmpFTVF3X2NZa0ljSlJVMW9NXy1hTkRXbTVlcENrenlKSldzRVJrbm52VU13Nkp4MnhoUm02aDdlUmtZU0FUaU9XX2hHMDZCVjVPVVZabURLcUxxQzNDWG5SUDRuVGZZRDJUX1pKbFJYVS1pWHZDNWJQbVNLbVhiZGk5OENLMjdXV0pVbjhndXV6ejBwZk5Kak9JSHlUaG1QeXFOMXBJYw?oc=5)
2026-11-20 · Google News: Booz Allen Hamilton · Booz Allen Hamilton
Evidence: aggregator · aggregator only · no text

### [From posture to root cause: Investigate OpenShift compliance with Elastic Agent Builder](https://www.elastic.co/security-labs/blog/openshift-compliance-elastic-agent-builder)
2026-11-19 · Elastic Security Labs · Elastic Security
Evidence: first-party · single source · full text

> On Elastic Cloud Serverless, these capabilities are available on supported project feature tiers (such as Serverless Security Complete)

A single Elastic Agent on each cluster polls OpenShift Compliance Operator APIs every 60 seconds. An Elastic Agent Builder agent on top of that data can tell you what change failed the compliance control. Every scan and check result lands in Elasticsearch, as do the remediations, so the agent answers questions (like, Which clusters failed checks this week? Why did a control start failing, and when?) in plain English. The rules that the scanner marks as manual get evaluated with Common Expression Language (CEL) custom rules, and a scheduled workflow in Elastic Workflows annotates the result back to the manual rule in the cluster. Rescans and remediation patches run through those same workflows and pause for your approval. Everything in this post is on GitHub, including the integration package and workflows, along with the manifests.

The Compliance Operator scans each OpenShift cluster against configured profiles covering the CIS Benchmarks, National Institute of Standards and Technology (NIST) 800-53 moderate (the basis for Federal Risk and Authorization Management Program [FedRAMP] authorization), the Australian Essential Eight and more, and then stores the results on that cluster. For one cluster, that’s fine, but across a fleet, nobody has a single view. A rule that passed last week starts failing after a deployment, and a scheduled scan silently fails to trigger. But the only way to find out is to log in and run oc get compliancecheckresult cluster by cluster.

Why OpenShift compliance is hard to track across a fleet

Scan results stored on each cluster

The Compliance Operator runs scans on each OpenShift cluster and stores the results locally. This approach works across a few clusters, but as the fleet grows, it becomes difficult for OpenShift administrators to maintain visibility across each cluster.

A compliance rule that had previously passed might start to fail after a new workload deployment or a cluster upgrade. Similarly, a scheduled scan can fail to trigger, due to unresolved dependencies. Without a central view of compliance scan status and results, these failures go unnoticed until an OpenShift administrator logs in to the cluster and manually checks, using commands such as oc get compliancecheckresult and oc get compliancescan.

In this blog post, we explore how this challenge can be addressed by ingesting OpenShift compliance data into Elasticsearch, giving platform and security teams a unified way to track compliance posture and investigate drift across the fleet.

Manual compliance rules tracked outside the cluster

Not all compliance rules are automated, so they need a manual assessment. Platform teams usually track these rules and their status in shared spreadsheets or Confluence pages. Those trackers sit apart from the scan results, and someone has to update and reconcile them with each cluster’s findings.

Organizational controls add another layer. A team may exclude certain controls from specific clusters because of internal requirements or operational needs. Without a central record, it’s hard to determine which controls apply to which cluster and why an exception exists, and that’s exactly what an auditor will ask.

Compliance reporting spread across clusters

With scan results spread across clusters, security teams have to find their own way to aggregate the data before they can build a report. Auditors can ask for reports at regular intervals, so this aggregation repeats every cycle. Each report draws on scan output and manual rule status, along with documented exceptions that live in different places. Pulling all of that together can leave gaps.

Centralizing OpenShift compliance data in Elasticsearch

Elastic Agent Builder lets you build interactive AI agents on top of your compliance data. Teams can query compliance posture across their entire fleet in plain English, investigate why specific controls failed, and safely trigger remediations with human-in-the-loop approvals, rather than combing through endless scan JSON or switching between cluster consoles.

A custom Elastic integration collects compliance scan data from each cluster and sends it to Elasticsearch. It uses the HTTP JSON input to query the OpenShift Compliance Operator APIs and retrieve scan results, in addition to ingesting them into Elasticsearch. During ingestion, compliance data is parsed and normalized, making it easier to search, build dashboards, set up alerts, and generate compliance reports.

With the data centralized, the next step is to make it easy for platform and security teams to work with it. Together, the integration and the agent turn compliance data into something that teams can interact with directly instead of static dashboards. The agent helps the team to find the information it needs and decide what to investigate next.

The following diagram illustrates the high-level architecture of the entire workflow discussed in this solution:

Note: The proof of concept (PoC) in this solution has been tested with OpenShift Local version 4.22, Compliance Operator 1.10.0, and Elastic Serverless. On Elastic Stack deployments (self-managed or Elastic Cloud Hosted [ECH]), both Agent Builder and Workflows require version 9.5 or later and an Enterprise subscription. On Elastic Cloud Serverless, these capabilities are available on supported project feature tiers (such as Serverless Security Complete).

Elastic also offers a free, 14-day Elastic Cloud trial to help you get started.

How to ingest OpenShift compliance data into Elasticsearch

We deploy Elastic Agent directly on each OpenShift cluster using a single integration policy. Every 60 seconds, the agent queries the Compliance Operator API endpoints via HTTP JSON and ships the raw scan records into Elasticsearch data streams across your entire fleet.

The integration reads three Compliance Operator resources:

Resource / API

What it provides

compliancescans.compliance.openshift.io

The scans configured in the cluster, including scan name, phase, and result.

compliancecheckresults.compliance.openshift.io

Individual check details, including rule name, status, and severity.

complianceremediations.compliance.openshift.io

Available remediations for checks, including their current state.

Because the HTTP JSON integration appends time-series documents to a data stream on every polling cycle, three Elasticsearch transforms (scans, checks, and remedy) continuously collapse each stream into dedicated latest-state indices (ospm-compliance_-latest). The checks transform deduplicates events by cluster and check resource name (metadata.name). This ensures that checks evaluated across different node roles (such as master and worker) are preserved without creating duplicate records across repeated scan cycles.

The agent queries these latest-state indices for current posture and uses the raw time-series data streams for historical investigations.

The following diagram illustrates the compliance scan data ingestion workflow from multiple OpenShift clusters into Elastic:

Note: This is a custom-built integration and isn’t officially supported by Elastic Support.

Deploy the OpenShift compliance integration in Kibana

The custom integration is a zip file package that has all the required components. To deploy the package, you can upload the package directly using Kibana UI.

The integration follows the standard Elastic package specification and bundles all the required Kibana and Elasticsearch assets into a single archive. When uploaded through the Kibana UI, the package registers three data streams with dedicated ingest pipelines, configures prebuilt dashboards, sets up latest-state index views, and installs the continuous Elasticsearch transforms that maintain current compliance posture:

OpenShift Security Posture Management │ ├── 1. Dashboards (kibana/dashboard/) │ ├── [OpenShift Compliance] Posture Overview │ ├── [OpenShift Compliance] Overall Results │ └── [OpenShift Compliance] Auto Remediations │ ├── 2. Data Views / Index Patterns (kibana/index_pattern/) │ ├── ospm-compliance-*-latest │ └── logs-openshift_security_posture_management.compliance* │ ├── 3. Data Streams (data_stream/) │ ├── compliance_check_results (with Ingest Pipeline) │ ├── compliance_scans (with Ingest Pipeline) │ └── compliance_remediations (with Ingest Pipeline) │ └── 4. Elasticsearch Transforms (elasticsearch/transform/) ├── checks ├── remedy └── scans

Download the integration from the GitHub repository.

The video below walks through deploying and configuring the custom OpenShift Security Posture Management (OSPM) integration package in Kibana Fleet. It covers setting the three compliance endpoints for scans, check results, and remediations, setting the 60-second polling interval, and mapping the orchestrator.cluster.name field from the agent's environment variables.

Configure the Compliance Operator API endpoints and polling interval

The integration has three data collection endpoints that cover compliance scans, check results, and remediations. Each endpoint builds the OpenShift API URL from environment variables that Kubernetes sets in the pod, so the same configuration works on every cluster.

For compliance check results, the URL looks like this:

https://${env.KUBERNETES_SERVICE_HOST}:${env.KUBERNETES_SERVICE_PORT_HTTPS}/apis/compliance.openshift.io/v1alpha1/compliancecheckresults

The integration polls each endpoint every 60 seconds by default. You can change the interval to match how fresh you need the data to be.

When the configuration is complete, create an Elastic Agent policy with these settings and deploy it on your OpenShift cluster to start collecting compliance data.

Deploy Elastic Agent on each OpenShift cluster

To deploy the agent and the integration:

In Kibana, create or update an Elastic Agent policy and add the OSPM integration to it. Confirm that the API endpoints and polling interval match your environment.

The integration automatically enriches each event with orchestrator.cluster.name using the CLUSTER_NAME environment variable configured on the agent.

Generate an enrollment token to be passed along with the Fleet URL endpoint.

Replace the token and Fleet URL in the following reference YAML, and deploy the Elastic Agent on the cluster.

In Fleet, check that the agent is healthy.

Once healthy, add the OSPM integration policy to the agent to start polling data.

In Kibana, open the integration’s data streams. Confirm that documents are arriving and that each one carries the expected cluster name in orchestrator.cluster.name.

Repeat these steps for every OpenShift cluster that you want to monitor, and set the matching cluster name for each environment.

To collect OpenShift compliance data, deploy Elastic Agent as a single-replica deployment on each OpenShift cluster. The manifest below runs the agent with Fleet enrollment enabled and mounts a persistent volume to preserve agent state across pod restarts. It also injects the CLUSTER_NAME environment variable. The integration uses this variable to tag every ingested event with orchestrator.cluster.name, ensuring that multi-cluster scan results remain separated in Elasticsearch.

--- apiVersion: apps/v1 kind: Deployment metadata: name: elastic-agent namespace: elastic-agent-ocp labels: app.kubernetes.io/name: elastic-agent spec: replicas: 1 selector: matchLabels: app.kubernetes.io/name: elastic-agent template: metadata: labels: app.kubernetes.io/name: elastic-agent spec: serviceAccountName: elastic-agent containers: - name: elastic-agent image: docker.elastic.co/elastic-agent/elastic-agent:9.5.5 env: - name: CLUSTER_NAME value: "<Replace-cluster-name>" #replace this with your actual cluster name # Set to 1 for enrollment into Fleet server. If not set, Elastic Agent runs standalone. - name: FLEET_ENROLL value: "1" # Set to true to communicate with Fleet with either insecure HTTP or unverified HTTPS. - name: FLEET_INSECURE value: "false" # Fleet Server URL to enroll the Elastic Agent into. # Found in Kibana: Management > Fleet > Settings. - name: FLEET_URL value: "<Replace-fleet-url>" # Enrollment token used to enroll the Elastic Agent in Fleet. - name: FLEET_ENROLLMENT_TOKEN value: "<replace-token>" resources: limits: memory: 500Mi requests: cpu: 100m memory: 200Mi volumeMounts: # Persist Elastic Agent state across pod restarts within the pod's lifetime. - name: elastic-agent-state mountPath: /usr/share/elastic-agent/state volumes: - name: elastic-agent-state persistentVolumeClaim: claimName: agent-state

Note: The above manifest is to deploy a single replica elastic agent pod to scan and ingest compliance data. For OpenShift cluster logs and metrics, use the Elastic Kubernetes integration separately.

Complete Kubernetes manifests and role-based access control (RBAC) are available in the GitHub repository.

How to automate manual OpenShift compliance rules with CEL

Starting with Red Hat OpenShift Compliance Operator version 1.10.0, CEL-based custom rules are generally available (GA). Using this feature, create a CustomRule object for rules tagged as Manual.

For example, the compliance rule accounts-restrict-service-account-tokens is common across the profiles ocp4-cis and ocp4-high. Using a CEL expression, check whether any pods have the property spec.automountServiceAccountToken set to true:

apiVersion: compliance.openshift.io/v1alpha1 kind: CustomRule metadata: name: custom-accounts-restrict-service-account-tokens namespace: openshift-compliance spec: id: xccdf_org.ssgproject.content_rule_accounts_restrict_service_account_tokens title: "Service account tokens should not be automounted unless required" severity: medium checkType: Platform scannerType: CEL expression: | pods.items.all(p, !has(p.spec.automountServiceAccountToken) || p.spec.automountServiceAccountToken == false ) failureReason: "A pod has automountServiceAccountToken set to true" inputs: - name: pods kubernetesInputSpec: apiVersion: v1 resource: pods

Note: In the custom rule above, spec.id is mapped the same as in the original rule with status of Manual.

Custom rules cannot be evaluated directly on their own; they must be enabled through a TailoredProfile object. To execute the checks, bind this TailoredProfile to a ScanSetting using a ScanSettingBinding.

For example, create a TailoredProfile named custom-ocp4-manual-rules for the custom CEL rule custom-accounts-restrict-service-account-tokens:

apiVersion: compliance.openshift.io/v1alpha1 kind: TailoredProfile metadata: name: custom-ocp4-manual-rules namespace: openshift-compliance spec: title: "Custom CEL automation for shared manual rules (cis/e8/high)" description: "Each rule is evaluated once; rationale documents which native profiles it should be patched back to." enableRules: - name: custom-accounts-restrict-service-account-tokens kind: CustomRule rationale: "applies-to: cis,high"

Using a similar pattern, CEL checks for all the rules tagged as MANUAL can be evaluated.

Note: CEL-based evaluation only supports platform type rules.

In the Elastic Workflows for live OpenShift cluster actions section, we define a workflow that reads scan data from these custom rules ingested into Elasticsearch and uses it to annotate MANUAL rules on the OpenShift Container Platform (OCP) cluster based on their custom scan status. Because the OpenShift Compliance Operator automatically propagates custom annotations from Rule custom resources (CRs) to their corresponding ComplianceCheckResult objects during scan runs, these evaluated statuses are automatically ingested into Elasticsearch on the subsequent scan cycle.

The following diagram illustrates the sequence for evaluating MANUAL compliance rules using a CEL-based check and annotating the result to the actual rule:

Build the OpenShift compliance agent in Agent Builder

Agent Builder lets you build purpose-driven AI agents connected to your Elasticsearch data. It provides four core building blocks (instructions, skills, tools, and connectors) that govern how the agent reasons and queries data, along with how it interacts with external platforms.

In this post, we build a custom OpenShift compliance agent, which reviews compliance scan data and identifies noncompliant clusters. It also evaluates failed compliance rules. Using tools, it can also trigger compliance scans and apply auto-remediation patches. Plus, it can generate operational reports.

The goal of this compliance agent is to let platform and security teams query compliance data in natural language, without writing custom queries or manually correlating results across clusters.

The following diagram illustrates the anatomy of the OpenShift compliance agent:

Set the compliance agent’s instructions and guardrails

Configuring an agent in Agent Builder starts with custom instructions, which become part of the system prompt. They set the persona and reasoning habits for everything the agent does, in addition to the guardrails. For an OpenShift compliance agent, the most important decision is what level of actions the agent is allowed to perform. This agent uses a strictly precautionary role. It reviews and queries ingested compliance data and can apply remediation patches or trigger scans on the cluster with user approval. It treats the data in Elasticsearch as the source of truth and asks for any unstated detail, such as the cluster name or scan identifier, rather than assuming defaults.

The instructions are structured in Markdown across six focused sections (goal, steps, guardrails, domain context, output conventions, and edge cases):

Section

What it covers

Goal

The agent only handles OpenShift compliance; the ingested Elasticsearch data is the source of truth.

Steps

Confirm scope, retrieve data with the provided tools, verify the results, summarize, and then ask before acting.

Guardrails

No change without explicit approval; only the provided tools; no invented IDs or remediation; and off-topic requests are declined.

Domain context

Rules that the model cannot infer from the data, such as the custom scan and how manual checks are reported.

Output conventions

Timestamps in local time, plus the ingested and original timestamps for Elasticsearch data; sources are cited.

Edge cases

Missing input means ask; a failed or empty tool result is stated, never read as "compliant."

This excerpt from the directives and guardrails shows the tone:

# Guardrails - **Cluster Mapping**: Cluster name provided by the user must match orchestrator.cluster.name exactly as recorded in compliance data. - **Silent Exclusion of Custom Scans**: By default, completely omit and suppress any scan or check result where scan_name contains custom (case-insensitive *custom*). Do NOT list, mention, or show an "Excluded custom scans" section or table in the output. Filter them out completely silently. Only include them if the user explicitly requests custom scans. - **Handling Manual Rules**: Treat OpenShift's base status MANUAL as manual review. If a custom automated evaluation exists, read manual_scan_status (PASS/FAIL) and last_manual_scan timestamp and report that custom evaluation separately. If absent, report "no manual scan annotation recorded". - **Strict Read-Only Workload Investigation**: When investigating which workload or pod caused a rule to fail, the agent operates in strictly read-only mode. The agent must NEVER mutate, patch, or change application workloads. It identifies the root cause and user attribution, and provides the remediation steps for the OpenShift administrator to execute. - **Safety**: Never execute live cluster changes or scans without presenting the plan and receiving explicit user confirmation. - **Concise Communication**: Answer directly and concisely using clear Markdown tables. Do not ask follow-up questions or offer unsolicited next steps unless clarification is strictly necessary to answer the prompt.

The instructions also carry domain context that a model cannot infer from the data. In OpenShift clusters, a custom scan bound to the custom-ocp4-manual-rules tailored profile tests manual rules. The agent leaves it out of summaries and counts unless the user asks for it.

For manual checks in the other scans, the agent reports two statuses side by side: the original status (MANUAL); and the manual scan status from the annotation that a scheduled Elastic workflow writes back to the cluster. Putting these rules in the instructions keeps them in one place, so no tool or skill needs to repeat them. Also, the whole block is static, with no timestamps or session IDs, so prompt caching keeps working.

Add skills for posture, failure investigation, and reporting

Custom instructions are loaded on every turn, making them ideal for general guardrails and domain context. However, adding detailed task workflows to system instructions creates unnecessary prompt overhead. Instead, define modular skills that the agent loads dynamically when the user request matches the skill description.

The OpenShift compliance agent uses four skills, each covering a single responsibility:

Skill

Reads from

What it does

Posture summary

Latest-state indices

Summarizes current scan results, pass and fail counts, failed controls by severity, manual check status, and remediation state.

Failure investigation

Raw data streams

Explains why a check failed or when it started failing, using history and remediation records. Kubernetes log correlation comes once audit logs are ingested.

Live cluster actions

Live cluster, through workflows

Reads live state, triggers a rescan, and applies or reverts a remediation, always after user approval.

Reporting

Latest and raw data

Produces reports, trends, and scan comparisons, and creates dashboards after user approves.

Each skill includes a description specifying its purpose and trigger criteria. Below is the description for the Posture Summary skill:

Summarize OpenShift compliance posture, scan execution status, check results, manual rule evaluations, and remediation states from latest-state indices (ospm-compliance_*-latest).

Each skill defines its own trigger conditions, available tools, workflow rules, and decision trees, along with output standards, execution steps, examples, and edge cases. For example, the manual check logic described in the previous section is implemented as:

Manual Rules & Custom Automated Evaluations When manual rules are requested, call ocp_compliance.list_checks_by_status with status: "MANUAL". For every manual check, inspect both the base OpenShift status and the custom evaluation annotations: Report the base status as MANUAL. If manual_scan_status contains a value (e.g. PASS or FAIL), present it separately as: "Custom Evaluation Status: (last evaluated at <last_manual_scan>)". If both manual_scan_status and last_manual_scan are empty/null, explicitly state: "No manual scan annotation recorded" (indicating it still requires manual verification). Do not interpret or alter values beyond what the data fields show.

Custom ES|QL tools for querying compliance data

Skills tell the agent how to approach a task, but executing those steps requires tools to query data and perform actions. Because compliance scan data is normalized and stored in Elasticsearch, the agent uses targeted tools to search current posture and historical trends. Following are the tools configured for the compliance agent:

Tool

Type

What it does

ocp_compliance.get_scan_status

Elasticsearch Query Language (ES|QL)

Lists the scans on a cluster with result, phase, and timestamps.

ocp_compliance.list_checks_by_status

ES|QL

Lists checks with a given status, including manual scan annotations for manual checks.

ocp_compliance.list_remediations

ES|QL

Lists auto remediations with their apply flag, state, and target object.

ocp_compliance.get_rule_details

ES|QL

Looks up a specific compliance rule from latest-state data.

ocp_compliance.search_audit_logs

Index search

Searches the OpenShift cluster audit logs ingested into Elasticsearch cluster.

ocp_compliance.search_compliance_history

Index search

Offers open-ended search over the raw event history.

Elastic Workflows for live OpenShift cluster actions

Although large language models (LLMs) excel at reasoning and synthesis, you don't want an AI model improvising arbitrary mutations against a live OpenShift cluster. Elastic Workflows solves this by executing deterministic, YAML-defined steps that run identically every time. When exposed to Agent Builder as tools, the agent decides when to invoke a workflow based on your prompt but cannot alter its underlying execution logic, ensuring strict guardrails around cluster interactions.

Four workflows handle the live cluster interactions supported by the agent, alongside a scheduled automation workflow that reconciles manual rule annotations:

Workflow name

Agent tool

What it does

openshift-compliance-query-live-workload

ocp_compliance.query_live_workload

Executes a strictly read-only HTTP GET request against the live OpenShift API to inspect objects and pinpoint the offending resource.

openshift-compliance-read-live-state

ocp_compliance.live_read_state

Reads the live state of one ComplianceScan, ComplianceCheckResult, or ComplianceRemediation directly from the OpenShift API.

openshift-compliance-trigger-scan

ocp_compliance.trigger_scan

Reruns an existing ComplianceScan on the live cluster by setting the rescan annotation.

openshift-compliance-set-remediation-state

ocp_compliance.set_remediation_state

Applies (apply: true) or reverts a native ComplianceRemediation on the live cluster.

Annotate custom compliance Rule resources

N/A

Checks custom CEL rule outcomes in Elasticsearch and annotates the corresponding rule object on the OpenShift cluster.

Each workflow tool has Require user confirmation set to Always, so Agent Builder pauses and asks to approve every call.

Connect Elastic to the OpenShift API with the Kubernetes connector

The Elastic Kubernetes connector provides secure connectivity between the Elastic Stack and OpenShift API endpoints, allowing workflows to interact directly with cluster resources.

The service account token configured for the connector must follow the principle of least privilege, scoped strictly to the operations required by the workflows.

The connector needs patch permissions on the Compliance Operator custom resource definitions (CRDs), so workflows can trigger scans and apply remediations. Investigations need more than that; the agent has to read pods and service accounts, along with RBAC bindings, to find the workload behind a failed check, which also means read-only access to cluster workloads. You can grant both in two ways:

Approach

Permissions granted

When to use

Dedicated connector service account

Bound to the OpenShift view or cluster-reader ClusterRole for read-only workload queries, plus a scoped role granting patch on compliancescans and complianceremediations in compliance.openshift.io.

Production. The connector’s access is separate from the agent’s and can be audited and revoked on its own.

Extend the existing agent service account

Adds get and list on pods, serviceaccounts, and rolebindings to the existing elastic-agent-ospm ClusterRole.

PoCs and lab environments, where standing up a second service account is more setup than the exercise warrants.

The example below generates a token for the existing elastic-agent service account:

oc create token elastic-agent -n elastic-agent-ocp --duration=720h

Note: When deploying across multiple clusters or staging environments, ensure that connector-id in the workflow matches the specific Kubernetes connector configured for that cluster.

The complete OpenShift compliance agent architecture

The finished agent combines custom instructions, skills, tools, workflows, and connectors. The final structure looks like this:

The complete agent and its supporting components manifests are available in the GitHub repository.

OpenShift compliance agent demo: From failed control to root cause

The demo below follows the OpenShift compliance agent across an end-to-end investigation scenario. It shows how the agent summarizes multi-cluster posture and flags rule failures. It also demonstrates how the agent uses Elastic Workflows to query live pods without leaving the chat interface. From there, the agent correlates OpenShift audit logs in Elasticsearch to trace the exact user and deployment that caused the policy drift and documents the timeline into an Elastic case. And it shows how execution guardrails block unauthorized or destructive cluster commands.

Conclusion: OpenShift compliance monitoring at fleet scale

The OpenShift Compliance Operator does the essential work of auditing cluster configurations, but keeping a multi-cluster fleet compliant shouldn't require juggling spreadsheets or hunting down failed pods manually, nor should it force you to scramble before every audit.

Centralizing compliance findings in Elasticsearch and putting Agent Builder on top shifts the experience from static dashboards to active, evidence-backed investigation. Teams can query posture across clusters in plain English and automate manual checks with CEL and scheduled workflows. They can also trace policy drift down to the exact OpenShift user and timestamp, all while keeping humans firmly in control of live cluster changes.

### [European Commission Confirms AI-Driven Cyber-Attack Took Systems Offline](https://www.infosecurity-magazine.com/news/commission-ai-attack-systems/)
2026-11-19 · Infosecurity Magazine
Evidence: press · single source · full text

> He said the intrusion was detected on October 22, 2026, and confirmed as a cyber-attack on October 26, which triggered mitigation steps being carried out and an investigation...

The European Commission has confirmed it was hit by an AI-driven cyber-attack that resulted in services being taken offline.

Commission spokesperson Thomas Regnier revealed the incident during a press briefing on November 19. He said the intrusion was detected on October 22, 2026, and confirmed as a cyber-attack on October 26, which triggered mitigation steps being carried out and an investigation launched.

“I can confirm that the Commission has recently taken necessary steps in response to a detected cyber campaign. As a protective and preventive measure, we temporarily took down several applications, and most of them have since then been restored,” Regnier said in response to a journalist question.

No information was given as to the potential perpetrators of the attack, or whether any data was accessed during the incident, with Regnier stating that the investigation was ongoing in response to questions on these points.

However, he said he was “not aware” of a ransomware demand being issued to the Commission and that the investigation has not detected “any evidence of a data breach affecting Commission staff.”

Regnier added that the European Data Protection Supervisor (EDPS) has been notified about the attack.

In a statement emailed to Infosecurity after the press conference, a Commission spokesperson said the attack targeted “individual systems,” with impacted teams informed in line with standard practice.

“The Commission has been working to strengthen the security of its systems and continues to take appropriate measures. We are also preventively checking other systems while staying in close contact with CERT-EU and the EDPS. The investigation is still ongoing. We are taking any necessary steps based on the findings,” the spokesperson continued.

The comments follow a report published earlier in the day by Politico that the European Commission had been hit by a cyber-attack which may have breached the personal information of employees, and resulted in a number of systems being taken offline.

These included Sysper, an HR platform used by EU Commission staff members for payslips and time management and a system for medical reimbursements.

Commission Attack “AI Generated”

Regnier confirmed that the attack was “AI generated” involving the use of a “publicly available” tool.

“We have seen many global cyber-attacks recently and of course no one is immune to this, AI assisted tools can be used and especially misused to detect vulnerabilities. Indeed we can confirm that this was done with AI tools,” he said.

The Politico article claimed the attack had been launched using the Chinese AI penetration-testing tool ARTEX, which is believed to be widely used in campaigns over recent months.

Written in Go with an embedded Next.js web console, ARTEX offers an offensive command-and-control (C2) platform that communicates with several AI agents and can be plugged in to large language models (LLMs).

On November 5, CERT-EU, the EU’s cybersecurity emergency response team, warned that it had observed several threat actors around the world using ARTEX to automate their campaigns.

Similarly, an FBI Flash notice published on November 13 noted that a variety of malicious cyber actors have used ARTEX to conduct campaigns targeting organizations globally since at least August 2026.

Commenting on the incident, Chris Dimitriadis, chief global strategy officer at ISACA, warned that AI is enabling attackers to hack “at the speed of intent”, which organizations from all sectors cannot keep pace with.

“Until organizations deploy AI defensively as fast as criminals deploy it aggressively, we will continue on this trajectory,” he said.

“In the short term, the Commission will investigate whether staff data has been compromised and what weakness hackers were able to use ARTEX to exploit. They should be bolstering their cybersecurity and building long-term resilience by investing in recruiting, training, and upskilling privacy professionals who can build defenses that are stronger than the AI tools now freely available to attackers.”

### [The Cyber Resilience Act explained: requirements and timeline](https://news.google.com/rss/articles/CBMi0AFBVV95cUxPNXYwZlBNUUpwWlRJRmtaeWl4YTBrVDNCcThieWJJUWFHNkdLamIxOS1DMWdONWplTkt4YkdsT3dtNzEzRlhqZE9nSkFKYVJIQ2ktVUNwX0hpUEo2dDR1MWZ3RHFfSnAyS0FXa0E3MU5vUFNsV0Uxd3lrbWVsTUc3STNqOGlZZmtDcnoyR0E4VWN0enBweTZYQ1NWQU13LXNEOVBjelh2Q0t2N0FxNWszZUhjVEk2cnNIeU9fNF9ZdVZ6ckM5b3A0a2VhbGEtMWVj?oc=5)
2026-11-19 · Google News: PwC · PwC
Evidence: aggregator · aggregator only · no text

### [Srsly Risky Biz: Regulatory relief for AI hacks is a good first step](https://risky.biz/SRB191/)
2026-11-19 · Risky Business News
Evidence: press · single source · full text

> This episode is also available on YouTube

Risky Bulletin Podcast

November 19, 2026

Srsly Risky Biz: Regulatory relief for AI hacks is a good first step

Presented by

Amberleigh Jack

Producer and Editor

Tom Uren

Policy & Intelligence

Tom Uren and Amberleigh Jack talk about the Trump administration’s AI task force asking for US federal regulatory agencies to go easy on organisations that fall victim to AI-powered cyber attacks. This makes sense, at least in the short term. But we’d like to see more expansive forward-looking policy that encourages experimentation with AI for defensive purposes.

They also discuss updated regulations on US AI chip exports. They aim to make it harder for China’s AI firms to get access to advanced chips by smuggling or by simply renting access to them in Southeast Asian data centres. It’s a good start, but will need to be backed up with stronger enforcement to make it truly effective.

This episode is also available on YouTube.

Your browser does not support the audio element.

Srsly Risky Biz: Regulatory relief for AI hacks is a good first step

0:00 / 17:51

Subscribe

Brought to you by Thinkst

Know. When it Matters!

