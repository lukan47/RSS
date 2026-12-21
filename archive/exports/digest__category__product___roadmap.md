# CI Overwatch digest: 2026-12-22 06:00 PHT
69 articles, grouped by category. Each article: heading with link, date · source · vendor, evidence, summary, then the full article text.
Evidence flags show where each record came from and how complete it is, not whether the claims are true. first-party = the vendor's or an official body's own feed; press = independent outlet; aggregator = a Google News search result; N sources = distinct feeds covering the story; text = full text saved, excerpt only, or no text saved.

## Product & Roadmap (69)
### [Introducing the new rule management experience in the AWS WAF console](https://aws.amazon.com/blogs/security/introducing-the-new-rule-management-experience-in-the-aws-waf-console/)
2026-12-21 · AWS Security Blog
Evidence: first-party · single source · full text

> Monetize, available only for Amazon CloudFront web ACLs with a MonetizationConfig and not for rate-based rules, returns HTTP 402 and ends evaluation

Protection packs are only as effective as the rules inside them and the order those rules run in. In this post, protection pack and web ACL mean the same thing.

As your protections grow to include managed rule groups, rate-based rules, IP set and geographic match rules, and custom rules with layered conditions, it becomes harder to answer basic questions. Which rule runs first? What happens to a request that no rule blocks or allows? How much of my protection pack capacity is left?

Until now, you managed rules in a narrow side panel. Rule details were spread across nested views, priority could be difficult to see, and the default action was set on a separate page. For teams that manage dozens of rules across multiple applications, that meant extra clicks, extra context switching, and more room for configuration mistakes.

AWS WAF now offers an opt-in rule management experience in the AWS Management Console for AWS WAF. It changes only the console. The AWS WAF API and your existing rules are unchanged. The new experience is available at no additional cost in commercial AWS Regions and AWS GovCloud (US) Regions.

In this post, we walk you through what’s new, show you how it works, and share a few principles to keep in mind as you get started.

What’s new

Here are the highlights:

Full-page rules table: See each rule’s priority, name, type, action, and web ACL capacity unit (WCU) cost in one table, listed by default in evaluation order.

Full-page create and edit: Create and edit all rule types on a full-width page with a redesigned visual builder.

JSON editor for rules: Edit rules in JSON, including deeply nested statements, with errors highlighted as you type.

Reorder and bulk delete: Move rules and delete several rules at once from the rules table.

Read-only rule detail page: View a rule’s full configuration without opening the editor, in a layout that matches the editor.

Together, these changes improve visibility into how your rules interact. For example, suppose an IP set rule with the Allow action runs first, ahead of your AWS Managed Rules rule groups. Because Allow is a terminating action, requests from that IP set skip inspection by the rule groups after it. In the new rules table, that Allow rule appears directly above the rule groups it bypasses, so you can confirm whether that’s what you intended.

How it works

Follow the steps in this section to try the new rule management experience.

Opt in and view existing rules

To opt in:

In the AWS WAF console, choose Protection packs (web ACLs) in the navigation pane, and then choose Rules for a protection pack.

On the Introducing new rule management banner, opt in to the new experience. You can switch back at any time, and your choice is saved in your AWS Management Console preferences.

Figure 1: Opt in to the new rule management

The full-page rules table opens. You can also open it later by choosing Manage rules from the actions menu or the rules column of the protection packs table.

At the top of the page, you’ll see:

Default action: What AWS WAF does with requests that reach the end of rule evaluation without a terminating action applied to them (Allow or Block).

WCU usage: How many WCUs the protection pack uses, compared to its capacity. For more information, see Web ACL capacity units (WCUs) in AWS WAF.

Figure 2: Default action and WCUs

By default, the rules table lists each rule in evaluation order. You can sort by other columns, filter by name, and page through large rule sets. Sorting changes only how the table is displayed, not the order in which AWS WAF evaluates your rules.

Understand each rule at a glance

The new rule management experience shows the properties of each rule in the Rules page. Each row includes:

Column

What it tells you

Priority

The numeric value AWS WAF uses to determine evaluation order. Lower values run first.

Name

The rule name, which is unique within the protection pack.

Type

The kind of rule, such as Custom, Rate-based, IP set, or Geo match. For managed rule groups, this shows the group’s name, such as Core rule set or Bot Control.

Action

For individual rules: Block, Allow, Count, CAPTCHA, Challenge, or Monetize. For rule groups: Use group actions or Count (override).

WCU

The WCUs this rule uses.

You can also turn on optional columns that are hidden by default. Open Table preferences and choose which columns to show. Because the action appears as a status indicator on each row, you can find rules and rule groups that are still in Count mode, or rules that block traffic before your allow rules get a chance to match.

To open Table preferences:

In the AWS WAF console, choose Protection packs (web ACLs) in the navigation pane. Choose Rules for a protection pack.

Choose Preferences (gear icon) on the right. Choose which columns to view and arrange them in the order you prefer.

Reorder rules

You can reorder rules from the Actions menu or by editing a rule’s priority in the table. Either way, nothing is saved until you confirm.

To reorder rules:

In the rules table, select the check box next to the rule that you want to move.

Choose Actions. Under Rule order, choose Move to top, Move up, Move down, or Move to bottom.

Figure 3: Set rule priority by moving rules

Alternatively, choose the edit icon (pencil) in the Priority column for a rule, enter a new priority value that no other rule uses, and choose the check mark to apply it. If another rule already uses that value, the console shows an error and asks you to enter a different priority. To leave the priority unchanged, choose X.

Figure 4: Edit a rule’s priority

After you move a rule, a Rule order changed banner appears at the top of the page. It reminds you that the new order isn’t saved yet.

To apply the new order, choose Save changes.

To keep the current order, choose Discard changes.

Figure 5: Save or discard rule priority changes

In the Confirm priority changes dialog, review each rule’s previous and new priority. To save the new priorities, choose Confirm. To keep the current order, choose Revert.

Figure 6: Confirm or reject the new rule priority

When you use the Move options, the rules between the moved rule’s old and new positions each shift one position to make room. For example, if you choose Move to top for the fifth rule, the rules that were first through fourth each move down one position. When you edit a priority value directly, only that rule changes, so the new value must be one that no other rule uses.

Priority values must be unique within a protection pack, but they don’t need to be consecutive, so gaps are allowed. When you save a new order in the console, only the affected rules get new priority values. If you edit a priority directly, only that rule changes. If you use a Move option, the moved rule and the rules between its old and new positions change. The remaining rules keep their priority values, including any gaps. If you manage this protection pack with AWS CloudFormation or Terraform, make order changes in your template so that it stays in sync. For more information, see Setting rule priority.

In protection packs managed by AWS Firewall Manager, you can reorder only your account-managed rules. Firewall Manager first rule groups run before them, and last rule groups run after them. For more information, see Using AWS WAF policies with rule groups.

After you save, the new order can take from a few seconds to several minutes to apply across AWS WAF.

Clean up with bulk delete

If you have rules that you no longer need, such as Count-mode rules used for testing, you can delete several at once. Deleting rules doesn’t change the evaluation order of the rules you keep.

Your selection applies only to the current page of the table. If you change the page, the name filter, or the page size, the selection is cleared.

Rule groups managed by AWS Firewall Manager can’t be selected for deletion. However, if AWS Shield Advanced upgraded your protection pack to the Anti-DDoS managed rule group (AWSManagedRulesAntiDDoSRuleSet), that rule group can be edited and deleted like other rule groups. Before you bulk delete, confirm it isn’t selected. For more information, see AWS Shield Advanced is embracing the AWS WAF Anti-DDoS managed rule group.

To delete multiple rules:

In the AWS WAF console, choose Protection packs (web ACLs) in the navigation pane, and then choose Rules for a protection pack.

In the rules table, select the check box next to each rule that you want to delete.

Choose Actions, and then choose Delete.

Figure 7: Select rules for bulk delete

In the To confirm deletion box, enter delete, and then choose Delete. To keep the rules, choose Cancel.

Figure 8: Confirm or cancel bulk delete

View rule details

Choose a rule name in the rules table to open its detail page. The detail page is view-only, so you can review a rule without opening the editor or risking an accidental change. Its layout matches the editor, so the same settings appear in the same places whether you’re viewing or editing a rule.

The page shows the rule in two blocks. Rule condition shows what the rule matches, and Rule action shows what AWS WAF does with matching requests. The details depend on the rule type. They can include the referenced IP set, country codes, rate limit and evaluation window, managed rule group name and version, scope-down statements, and individual rule action overrides within rule groups.

The visual view shows nested AND, OR, and NOT statements up to a supported depth. When a rule’s nesting goes deeper, the detail page explains the limitation and offers View JSON. The read-only JSON view shows a rule’s complete definition, which you can copy.

Figure 9: Rule Detail–Rule condition and Rule action

Edit a rule

Protected rules, such as rule groups managed by Firewall Manager, are read-only. To edit other rules:

In the AWS WAF console, choose Protection packs (web ACLs) in the navigation pane, and then choose Rules for a protection pack.

In the rules table, select the check box next to the rule that you want to edit.

Choose Actions, and then choose Edit.

Figure 10: Select a rule to edit

In the full-page editor, update the rule, and then choose Save rule.

Figure 11: Edit the rule

For a rule with nested AND, OR, and NOT statements, review and update its conditions in the visual builder. For nesting deeper than the visual builder supports, switch to the JSON editor.

Figure 12: Nested rule details page

To delete a single rule, select it, choose Actions, and then choose Delete. You’re asked to confirm before the rule is deleted.

Update the default action

The default action is what AWS WAF applies to requests that reach the end of rule evaluation without a terminating action applied to them. Terminating actions, such as Allow, Block, and Monetize, stop evaluation, so the default action doesn’t override them. Non-terminating actions, such as Count, let evaluation continue, so a request that matches only a Count rule still receives the default action. CAPTCHA and Challenge are non-terminating when the request has a valid token and terminating when it doesn’t. For more information, see Using rule actions in AWS WAF.

Allow is the common choice for public websites and APIs that serve broad internet traffic. Your rules block known bad traffic, and everything else is allowed.

Block is a suitable choice for applications with a known set of clients, such as internal tools or partner APIs. Your rules explicitly allow trusted traffic, and everything else is blocked.

The default action can only be Allow or Block. Monetize, available only for Amazon CloudFront web ACLs with a MonetizationConfig and not for rate-based rules, returns HTTP 402 and ends evaluation.

To update the default action:

In the AWS WAF console, choose Protection packs (web ACLs) in the navigation pane, and then choose Rules for a protection pack.

Above the rules table, next to the default action, choose Configure.

Choose Allow, and optionally insert custom request headers. Or choose Block, and optionally return a custom response with your own status code, headers, and response body. By default, Block returns HTTP 403. Custom responses aren’t available on the CloudFront flat-rate Free plan.

For more information, see Setting the protection pack (web ACL) default action and CloudFront pricing plan features.

Conclusion

The rules in a protection pack decide what happens to requests that reach your application, and the order they run in matters as much as the actions they take. The new rule management experience in the AWS WAF console reduces clicks and simplifies verifying rule order. Choose Manage rules to open a protection pack’s rules in a full-page table that, by default, lists rules in evaluation order, alongside the default action and total WCU usage.

From there, you can create and edit rules on a full-width page with a redesigned visual builder, edit rules in JSON including deeply nested statements, reorder rules and delete several at once from the rules table, and review a rule on a view-only detail page whose layout matches the editor.

As you start using the new rule management experience, keep a few principles in mind:

Order matters: Terminating actions, such as Allow, Block, and Monetize, stop evaluation. Check that an earlier rule doesn’t skip protections that come after it. Order also affects cost. Starting February 1, 2027, a request that an earlier rule blocks before it reaches an advanced protection, such as Bot Control targeted protections, is billed only the base request fee. For more information, see Setting rule priority and Introducing AWS WAF simplified pricing.

Test before you enforce: Test in a staging environment first, then use Count mode on production traffic before you set each rule to its intended action. Changes to rule order and deletions can take from a few seconds to several minutes to propagate. For guidance, see Testing and tuning your AWS WAF protections.

Keep your source of truth: If you manage this protection pack with AWS CloudFormation, Terraform, or AWS Firewall Manager, make rule changes there. Changes made outside those tools can create drift. For more information, see Detect unmanaged configuration changes to stacks and resources with drift detection.

Keep it lean: Remove unused rules regularly, and monitor WCU usage against your protection pack’s capacity. Starting February 1, 2027, each web ACL includes up to 2,500 WCUs, and AWS Shield Advanced subscribers keep 1,500 included. For more information, see Web ACL capacity units (WCUs) in AWS WAF and AWS WAF introduces simplified pricing.

We built this experience based on your feedback, and we want to keep hearing from you. Try it out and share your thoughts using the Feedback link at the bottom of the console.

Get started today: Open the AWS WAF console, choose Protection packs (web ACLs), choose Rules for a protection pack, and then opt in from the Introducing new rule management banner. You can opt in or out at any time.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Abhinav Bhardwaj

Abhinav is a Software Development Manager at Amazon Web Services (AWS). He leads the team that builds the console, observability, and agentic experiences for Amazon CloudFront, AWS WAF, and AWS Shield. His team delivers dashboards, the AWS WAF rule management experience, and agent skills that let AI assistants operate Edge services correctly. Based in Seattle, he focuses on making edge security and delivery simpler to set up, monitor, and run at scale.

Anushree Shetty

Anushree works as Senior Technical Account Manager at AWS. She specializes in Perimeter Protection and Edge services. She guides organizations through seamless AWS Edge migrations, crafting tailored cloud solutions that address specific business requirements and security needs. She consistently helps customers maximize the benefits of their cloud adoption, enhancing both their security posture and operational efficiency.

Dillon Drenzek

Dillon is a Front End Engineer at Amazon Web Services (AWS). He builds the console experiences customers use to configure and monitor AWS WAF, AWS Shield, and Amazon CloudFront. He works to continually simplify and improve these experiences so customers can get their work done faster and more efficiently, while keeping the consoles fast and reliable.

Rashmi Thakkar

Rashmi is a Sr. Technical Account Manager at AWS who specializes in Perimeter Protection, with a focus on AWS WAF and AWS Shield Advanced. She helps organizations design and strengthen their edge security, building protections that fit their applications, traffic patterns and threat landscape. She works closely with customers to help them get the most out of AWS, improving their security posture, resilience and operational efficiency.

### [Introducing global rate limiting](https://blog.cloudflare.com/global-rate-limiting/)
2026-12-21 · Cloudflare Blog · Cloudflare
Evidence: first-party · single source · full text

> This capacity also allows us to absorb huge DDoS attacks without customers noticing

Rate limiting is a core security primitive, preventing overuse of resources by any one actor and encouraging fairer usage.

Over more than 16 years, Cloudflare has built one of the largest proxy anycast networks in the world with more than 340 data centers serving more than 500 Tbps. The size of our network allows us to serve 95% of the Internet-connected population with less than 50 ms latency. This capacity also allows us to absorb huge DDoS attacks without customers noticing.

DDoS protection natively supports coordination between data centers, but customer-defined Web Application Firewall rate limiting rules define the maximum request rate at a data center level. While the rest of Cloudflare’s model matches Region: Earth, rate limiting rules are local to each data center. When rate limiting is applied to IPs, this is not an issue because IPs tend to hit the same data center. However, when the rate limit is applied to other characteristics, such as API keys or session IDs, the lack of a global rate estimate is a problem. For example, an API key can be used globally, leaving customers to guess the appropriate request rate to enforce for each data center to protect their origins. This is often a trial-and-error process, making it difficult to set a limit that is tightly coupled to the actual origin capacity.

Today, we're introducing global rate limiting. The rate limits you configure now apply to your total traffic across all of our more than 340 data centers, not to each data center on its own. Counters from every location are combined into one global count, and every data center enforces against it. It builds on the infrastructure and sliding window algorithm behind our existing rate limiting.

Global rate limiting is currently in early access as part of Advanced Rate Limiting, which lets you rate limit on characteristics beyond IP addresses. Because IP-based traffic typically hits the same data center and is largely unaffected by distributed counting issues, IP-based rules don't use global counters. Reach out to your account team to get started.

The problem with current rate limiting

With the current rate limiting in Rulesets, requests are rate limited at the scope of data centers. When a user makes requests to an origin, the nearest data center, through anycast, handles their traffic and evaluates rate limiting rules in that local context.

When rate limiting is based on IP address, requests typically hit the same data center because IP routing is geographically stable — especially over the short, minute-scale windows used for rate-limit counting. However, this isn't always the case when rate limiting rules match on characteristics like headers, or when you need to cap total requests hitting a specific path regardless of the source IP.

In this scenario, requests can originate from anywhere in the world, and our current rate limit system is partitioned into our data centers, so traffic spread across multiple data centers can exceed an application’s intended global limit while remaining below the threshold at every individual data center. This can leave customer origins unprotected against highly distributed traffic, or add a configuration challenge for our customers who are left to guess what limit is appropriate.

With each data center counting separately, protecting origin servers with strict limits was not possible. While Cloudflare operates DDoS protection for highly distributed attacks based on IP information, this doesn’t let customers apply custom limits based on their application needs globally.

How global rate limiting works

Requests matching your criteria are tracked immediately at the edge data center where they enter our network. Periodically, our tiered replication infrastructure aggregates and synchronizes these tally metrics across all global locations. Each data center evaluates incoming traffic against these continuously updated global totals, ensuring that traffic arriving at geographically disparate edge locations contributes to a unified threshold. By evaluating metrics locally while syncing deltas in the background, we keep request processing latency minimal; however, because these asynchronous updates require a brief window to propagate, global metrics may experience slight latency during sharp traffic spikes.

Global counting is asynchronous: requests are evaluated locally using the latest available counter values rather than waiting for a cross-region round trip. Counts can therefore lag behind traffic during sharp spikes, letting extra requests through before every data center sees that the global threshold has been reached. To cover that window, each data center also keeps checking the rule's threshold against its own local count, the same way rate limiting works today. If traffic in a single data center crosses the limit before the global count catches up, that data center starts enforcing right away. And if global coordination is delayed or unavailable, rules fall back to this per-data-center enforcement, so protection is never weaker than it is without global counting.

Who gets access and how to use it

When you create or edit a rate limiting rule, tick the Use global rate limiting checkbox in the dashboard (or drop cf.colo.id from the characteristics field via the API) to enforce it globally. Global rate limiting can be used with all fields apart from ip.src and cf.unique_visitor_id as characteristics. To learn more about which characteristics you can use, read our rate limiting rules documentation.

Global rate limiting is in early access for Advanced Rate Limiting customers. Reach out to your account team to get it enabled.

How we built it

At a base level, we need to replicate a counter and its value from one server, in one data center, to another server, in another data center. Sounds simple enough, right?

Observing the geographic distribution of counters

Cloudflare has over 340 data centers, which is a lot of places to replicate values unnecessarily. We also see tens of billions of active counters globally, thanks to the cardinality of characteristics in customers’ rules. Some of these counters get incremented very frequently, others hardly at all.

But we always had a feeling that we didn't need to replicate every counter to every part of the world. We could look at our sampled request analytics and ask a simple question about every counter to confirm our hypothesis: in how many data centers did we see it being read or incremented? Since we are dealing with rate limiting systems operating at Internet scale, our data is heavily sampled. We can't count every key exactly, so we computed both a pessimistic and an optimistic estimate, and both told the same story.

Most of the counters never leave their home data center. About 99% of counters are only incremented from a single data center in their observed 10-minute and 12-hour windows. And the decline of the frequency distribution is steep: there are over 100 times fewer keys seen in two data centers than in one, and roughly 10 times fewer again for three.

So the challenge isn't replicating tens of billions of counters everywhere. It's finding the roughly 1% that need to be replicated, and replicating them quickly and cheaply.

Discovering the global counters

Initially, we tried to predict which counters could become global, but predicting turned out to be the wrong approach. It only introduced edge cases where we would skip replication for a genuinely global counter, or replicate something that can't be global. It made it much harder to reason about the capacity and accuracy of such a system, and it was almost impossible to explain to customers, or to ourselves, why the system behaved a certain way. Instead, we decided to build a system that acts like a cheap global registry of all active counters and can answer one question: is this counter accessed anywhere else in the world?

Our discovery service runs globally, collecting tiny fingerprints (hashes) of the counter keys. These are sent to a central top tier that collates the key hashes. When a fingerprint is reported, the discovery service notes which data center that hash came from. When the same fingerprint comes in from somewhere else, the discovery service knows the counter needs to be replicated up the hierarchy. The data center tier is the forwarder of hashes for a data center and receives the “promotions” for when keys should be replicated globally. This dramatically reduces the number of replications we need to send around the globe and directly gives us answers for how many counters are actually needed across multiple data centers. We can also use small hashes since collisions aren’t catastrophic; they just require us to replicate extra counters.

Replicating the global counters

Now that we have filtered down the counters to those that are needed globally, we need to send them there. Sending counters directly from one data center to more than 340 others is an unnecessary use of our network bandwidth and can lead to overload in data centers that are not equipped to handle it. Instead, we position the service as a push-based tiered model. The bottom tier runs directly in-process in our request proxy (FL2), allowing minimal overhead on requests. Periodically, it syncs delta updates and requests for values up to the next tier: the data center. This mostly aggregates values for further synchronization to the top tier: the region. From there, the region tier communicates peer-to-peer to share information.

Push-based operations, coupled with the asynchronous nature of the system, avoid overloading the heterogeneous edge infrastructure with updates from other data centers. Updates are pushed up the hierarchy, and lower tiers subscribe to counters in higher tiers to get lower-volume aggregated values, applying backpressure when they can’t keep up. Keeping things asynchronous maintains functionality based on local data when individual machines fail, while providing performance where resources allow. The new system is also fully in-memory. To balance limited memory and high load, we use caching to approximate the most useful counters to keep around, based on a cache policy. This is coupled with the expiration times of each counter to inform evictions.

We are continually looking at the performance of this replication system so that when we notice a counter is global, we can replicate it as fast as we reliably can to protect our customers. While counting itself doesn’t seem like a hard problem, when scaled to Cloudflare’s network globally, it introduces lots of interesting complexities.

What’s next

Getting to general availability means solving the problems that only show up at full scale. Rules that count on high-cardinality characteristics, like session IDs or API keys, create huge numbers of keys that the discovery service has to fingerprint, even though very few of those keys ever turn global. We also want to shrink the propagation window, so that a counter seen in several data centers is enforced globally before a traffic spike gets through. And we need to do both while keeping replication reliable across more than 340 data centers built on different hardware.

Global rate limiting is currently in early access. Longer term, we plan to make it generally available for Advanced Rate Limiting and Workers. Reach out to your account team if you want to get access to Global Rate Limiting today.

Acknowledgments

Bringing this project to where it is today has taken almost a year of effort from multiple highly talented people. We’d particularly like to acknowledge Aditi Paul, Brad Swenson, and Peter Sutherland for being heavily involved in the early stages and building out the initial version, Harsh Saxena for providing the product insight needed to guide this large project, Malcolm Roalson for building out the discovery service during his internship, Herman Sildnes for helping us integrate with FL2, and Luis Miglietti, Laurence Welch, and Fabienne Semeria for their continued leadership, support, and belief in the project.

### [Introducing OpenAI Voyager](https://openai.com/index/voyager)
2026-12-21 · OpenAI Blog
Evidence: first-party · single source · full text

> GPT-Ada is the first that’s made us more ambitious

“GPT-Ada through Voyager has demonstrated abilities on complex silicon design tasks that, for us, have not been possible with previous models. This inflection point in AI-driven design has arrived faster than anticipated, and we look forward to seeing how this evolves.”

“I’ve spent two weeks testing GPT-Ada on my toughest engineering problems, and it’s the biggest jump I’ve seen between generations of models. It got further in two hours than previous versions did in days.”

“Until now, AI made us faster at what we already knew how to do. GPT-Ada is the first that’s made us more ambitious. A single filmmaker can now direct work that once took a team of specialists in 3D modeling, simulation, lighting, and compositing. We’re building entire stories around shots we once would have ruled out.”

“Game development will never be the same. Working with GPT-Ada has been one of those ‘gradually, then all at once’ moments for us. The most exciting thing might be how many ideas we can now just try.”

“GPT-Ada has unlocked new capabilities for us through its speed and token efficiency on our hardest engineering tasks. It demonstrates the skill and reasoning of an experienced PCB layout engineer, jointly optimizing placement and routing for demanding high-speed, mixed-signal boards and designs with tight power constraints. It does this at a pace we haven’t seen in traditional PCB design, allowing us to explore more design options, run far more iterations through simulation and DFM checks, and achieve better results in a fraction of the time.”

### [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
2026-12-21 · Anthropic News · Anthropic
Evidence: first-party · single source · full text

> 6 is the first Sonnet model I’ve found usable as a daily driver

We’re launching Opus 5.6 and Sonnet 5.6: two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas.

Claude Opus 5.6 is a substantial improvement on Claude Opus 5.5 and is available at the same price. It’s more conscientious than Opus 5.5, reading sources deeply and doing more to check its work. It shows particular improvements in vision and spatial awareness, making it much better than Opus 5.5 at building simulations and visualizations, assisting in front-end web work, reading dense charts and documents, producing 3D models, and creating its own images and videos.

Claude Sonnet 5.6 also shows greatly improved intelligence compared with Claude Sonnet 5.5 and is priced the same per token. It’s more dependable on high-volume work. In everyday conversation, early testers have found its responses clearer and easier to read than those of Sonnet 5.5. We’ve made it the new default model on our Free plan on claude.ai, bringing near-frontier intelligence to all Claude accounts.

Both models are rolling out in Claude Duet, our proactive agent for everyday work, and their improved spatial skills contribute to Claude 3D Builds, a new type of artifact where Claude can easily create and refine 3D models from user instructions.

For the holidays, we’re increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3. See the Availability section for more details.

We have implemented a series of strong safeguards for Opus 5.6 and Sonnet 5.6 to prevent misuse in areas that present the highest risk (and we held back the general release of Opus 5.6 to strengthen some of these protections in light of its capabilities). These safeguards cover biology, cybersecurity, a narrow slice of AI research (LLM pretraining, not everyday coding or machine learning), and cryptography; in most cases, the safeguards will redirect certain requests to an earlier model. At present, the safeguards are conservative, and we know they might prevent some users from doing valuable work. We would rather start too strict, and narrow the safeguards as we reduce false positives over time, than risk harm from our models being misused.

In our automated behavioral audit, Opus 5.6 and Sonnet 5.6 matched or improved on our recent models on most measures of misaligned behavior. Our full range of prerelease safety and alignment tests is reported in the Claude Opus 5.6 and Claude Sonnet 5.6 system card. In addition, we have updated Claude’s constitution, the document that describes our vision for the models’ behavior.

Benchmarks

The table below shows how Claude Opus 5.6 and Claude Sonnet 5.6 compare with their predecessors and with other models in the industry:

LatestOpus 5.6Sonnet 5.6

Opus 5.6

Sonnet 5.6

GPT-6.3 Astra

Gemini 4 Neon

Gemini Helium

Agentic codingFrontierCode 2.0 Main

57.6%Xhigh effort

52.1%Xhigh effort

44.1%

46.2%High effort

37.0%

Agentic codingTerminal-Bench 4.1

73.0%

67.9%

67.3%

65.2%

60.0%

Agentic scientific researchTerminal-Bench-Science 0.1

79.3%

74.9%

78.9%

70.5%

61.0%

Legal workHarvey LAB 2.0 (Elo)

2219

2109

1996

1719

–

General intelligenceAA Intelligence Index v5.1

65

59

61

59

55

Business workflowsAutomationBench 1.5

63.0%

50.0%

45.0%

71.0%

52.0%

HealthcareHealthBench Professional (AA, raw)

76.7%

76.1%

72.0%

75.1%

–

Visual reasoningBenchCAD 2.1 (with tools)

91.4%

82.0%

–

RoboticsRoboDojo Sim†

82.2%

59.6%

75.5%

44.2%

–

CybersecurityCVE Rediscovery‡

91.2%

85.6%

–

Computational materials scienceInternal benchmark

56.6

45.5

–

Opus 5.6

Opus 5.5

Fable 5.2

GPT-6.3 Astra

Gemini 4 Neon

Agentic codingFrontierCode 2.0 Main

57.6%Xhigh effort

47.3%

50.2%Xhigh effort

44.1%

46.2%High effort

Agentic codingTerminal-Bench 4.1

73.0%

69.2%

68.0%

67.3%

65.2%

Agentic scientific researchTerminal-Bench-Science 0.1

79.3%

58.7%

74.6%

78.9%

70.5%

Legal workHarvey LAB 2.0 (Elo)

2219

2031

2132

1996

1719

General intelligenceAA Intelligence Index v5.1

65

55

62

61

59

Business workflowsAutomationBench 1.5

63.0%

27.0%

45.0%

71.0%

HealthcareHealthBench Professional (AA, raw)

76.7%

71.4%

71.1%

72.0%

75.1%

Visual reasoningBenchCAD 2.1 (with tools)

91.4%

65.3%

83.5%

–

RoboticsRoboDojo Sim†

82.2%

39.4%

64.9%

75.5%

44.2%

CybersecurityCVE Rediscovery‡

91.2%

81.2%

91.0%Claude Mythos 5.2

–

Computational materials scienceInternal benchmark

56.6

46.3

54.1

–

Sonnet 5.6

Sonnet 5.5

GPT-6.3 Astra

GPT-6.2 Sol

Gemini 4 Neon

Gemini Helium

Agentic codingFrontierCode 2.0 Main

52.1%Xhigh effort

42.2%

44.1%

43.8%

46.2%High effort

37.0%

Agentic codingTerminal-Bench 4.1

67.9%

68.8%

67.3%

61.5%

65.2%

60.0%

Agentic scientific researchTerminal-Bench-Science 0.1

74.9%

59.9%

78.9%

68.0%

70.5%

61.0%

Legal workHarvey LAB 2.0 (Elo)

2109

2029

1996

–

1719

–

General intelligenceAA Intelligence Index v5.1

59

52

61

54

59

55

Business workflowsAutomationBench 1.5

50.0%

35.0%

45.0%

–

71.0%

52.0%

HealthcareHealthBench Professional (AA, raw)

76.1%

70.8%

72.0%

65.3%

75.1%

–

Visual reasoningBenchCAD 2.1 (with tools)

82.0%

60.9%

–

73.1%

–

RoboticsRoboDojo Sim†

59.6%

37.6%

75.5%

53.2%

44.2%

–

CybersecurityCVE Rediscovery‡

85.6%

82.5%

–

Computational materials scienceInternal benchmark

45.5

41.2

–

The graphs below plot capability against cost per task. At default effort, Opus 5.6 outperforms Opus 5.5 at a similar or lower cost per task. Sonnet 5.6 also provides substantially better results than Sonnet 5.5. To be more thorough in its coding work, it pulls more tools into its context and costs around 10% more at default levels in Claude Code. For cost-sensitive use cases, setting Sonnet 5.6’s effort level to Low reduces costs while still producing stronger results than Sonnet 5.5.

FrontierCode 2.0Artificial Analysis Intelligence Index v5.1Computational materials science

At Medium effort, Opus 5.6 scores 56% to Opus 5.5’s 31% at a lower cost per rollout. Sonnet 5.6 scores 47% to Sonnet 5.5’s 15% but at a higher cost ($0.59 vs. $0.37); at Low effort it scores 42% for $0.48. Both models score above competitor models across price points.

At Medium effort, Opus 5.6 scores 59 to Opus 5.5’s 45, and Sonnet 5.6 scores 49 to Sonnet 5.5’s 28, both at a lower cost per task. Opus 5.6 tops the chart at Max effort (65), and at High effort it matches GPT-6.3 Astra’s best score (61) for about one-third of the cost. Costs for Opus 5.6 and Sonnet 5.6 are our estimates from Artificial Analysis’s token counts.

An internal benchmark on computational materials science. At Medium effort, Opus 5.6 scores 46, above Opus 5.5’s 33, at about two-thirds of the cost per task. Sonnet 5.6 at Medium scores 37, above Sonnet 5.5’s 30 at High, for about the same cost.

Working with Opus 5.6 and Sonnet 5.6

We and our early testers ran a variety of tests on the two models to see what the improvements on the above benchmarks mean in practice. We describe a few of them below.

Complex work with Opus 5.6

We asked Opus 5.6 and Opus 5.5 to build a virtual computer that could run a Linux desktop operating system inside a browser tab—and gave them 10 minutes to do so. Opus 5.5 told us the time limit wasn’t long enough and didn’t complete the task. By contrast, Opus 5.6 managed to build a working (if slow) virtual computer in three out of five attempts. When we increased the time limit to 12 hours, both models succeeded, but Opus 5.6’s virtual computer started up in 35 seconds, compared with two minutes in the case of Opus 5.5.

To compare their physical engineering skills, we asked Opus 5.6 and Opus 5.5 to design a circuit board that doubled as an electric motor (see the video below). Working from our drawings, rules, and feedback, each model had to choose the parts, design the circuit, and lay out the board—and then adapt when we changed our mind and asked for different specifications. Opus 5.6’s board passed all of our checks in three of five attempts (missing only one check in the other two); Opus 5.5’s board was missing crucial connections and never passed all the checks.

Claude Opus 5.5

Claude Opus 5.6

Opus 5.6 and Opus 5.5 each design a circuit board that doubles as a motor, then rework it to fit new specs. The video is sped up; it shows the middle-scoring run of each model’s five attempts, at their highest effort setting. The boards are simulated and were not built in reality. The messages after the first one were written for the video, and the design reviews were automated.

For customers in our Cyber Verification Program, Opus 5.6 is also better at practical cybersecurity tasks. They found that it was on par with, or even stronger than, Claude Mythos 5.2 when it came to finding software vulnerabilities. In some cases, it even found new bugs in code that Claude Mythos 5.2 had already checked.

Vision and design

Today’s models show particular improvements in vision and spatial awareness. These skills also apply to computer use, where Claude uses a mouse cursor and keyboard similarly to a human user.1 The comparisons below show how the performance of Opus 5.6 compares with that of its predecessor, Opus 5.5, on two tasks where models had to use a computer (as opposed to code) to complete a jigsaw puzzle and to design a 3D animation:

Solving a jigsaw puzzleAnimating a bridge in 3D

Claude Opus 5.5

Claude Opus 5.6

Claude Opus 5.5

Claude Opus 5.6

Opus 5.6 and Opus 5.5 were asked to solve the same jigsaw puzzle with the same time limit (and without seeing the guide image) by using a computer to point, click, and adjust the pieces. Opus 5.6 finished in all five runs in 13–17 minutes; Opus 5.5 did not finish any. These sped-up videos show each model’s middle run.

Opus 5.6 and Opus 5.5 were tasked with building a scene showing the Golden Gate Bridge from dawn to night in the 3D software Blender, using only mouse and keyboard (and not coding tools). We’ve sped up the portion where Claude builds the video.

Opus 5.6 also shows an impressive capacity to make images and videos of its own. It is not an image or video model—that is, it was not trained specifically to produce images or video and does not do so directly. It does so by writing software. See below for a small selection of the panoply of images, animations, web pages, and videos that Opus 5.6 created during prerelease testing:

01/07

RedwoodSyrupSlow motionGarden plannerBakeryWhiteboard to appUI animations

Everyday work with Sonnet 5.6

For everyday work that doesn’t require Opus 5.6’s level of intelligence, Sonnet 5.6 costs half as much per token on our API.

Early testers have been impressed with Sonnet 5.6’s accuracy on repetitive tasks like checking inboxes or spreadsheets. In one evaluation, an external tester had it audit 540 pages of company documents, where it found 94% of planted errors, compared with just 65% for Sonnet 5.5. In a test of our own, we gave Sonnet 5.6 and Sonnet 5.5 a mock slide deck from a fictional investment bank, marked up with red-pen corrections, including arrows pointing to desired edits. The models were asked to make the changes they saw on the screen. Sonnet 5.6 got all 1,048 edits correct; Sonnet 5.5 missed 44 of them, often because it put a row or bullet in the wrong place.

In the demonstration below, Sonnet 5.6 spots design bugs—places where an app doesn’t match its intended design, like buttons that aren’t quite the right shape or color—and corrects the underlying code. In our testing, Sonnet 5.6 fixed 34% more design bugs than Sonnet 5.5.

Reports from early testers

Here’s what some testers told us about Opus 5.6 and Sonnet 5.6:

01/24

KlarnaTownStripeUnityRampBoxWakefieldSketchProGitLabTenableJetBrainsCosmonHubSpotiGentMozillaHebbiaCarvanaQuantiumAlphaSenseOdeLegoraFactorySamayaDiode

I replayed nine past production investigations with Claude Opus 5.6, debugging and root-cause analysis across our purchase-flow systems. Each run was blind. At Medium effort it beat Opus 5.5 on all nine cases, with about a third of the false or unsupported claims. Every false claim in an investigation costs an engineer time on the wrong lead. It never contradicted a core finding.

Claude Sonnet 5.6 was more persistent than Sonnet 5.5 about checking context before acting. In one test, a user asked Town’s assistant to email their doctor about an inhaler refill. Sonnet 5.6 didn’t stop at an old thread with the doctor. It found another email saying the doctor had left the practice and wrote to the new provider.

I’ve been running Claude Opus 5.6 nonstop in Claude Code, and it’s nailing hard, intricate problems. While working on Harbor, our internal prototyping tool, it reworked how prototypes compile, bundle, and cache code, so they no longer download everything up front. In testing, a prototype’s first load dropped from 4.5 seconds to 1.3, and repeat visits from about 5 MB to under 0.1 MB. I can’t wait to make it available to every Stripe who builds in Harbor.

In early testing in Unity, Claude Opus 5.6 built beautiful interactive 3D worlds with more cohesion than we’ve seen from Opus 5.5. With it, I created an immersive real-time demo of our Montreal office and its surroundings. The buildings’ interiors match their exteriors nearly down to the last brick. It cross-referenced multiple data sources and iterated until the result matched the goal, designing optimized code systems robust enough to carry that complexity.

Claude Sonnet 5.6 is the first Sonnet model I’ve found usable as a daily driver. For most one-off tasks, like invoking an agent from Slack to answer a question, it’s what I’d use. It’s much better than Sonnet 5.5. I asked for a visualization of a feature at one point and was very surprised at how well done that was.

We gave Claude Opus 5.6 a clinical trial budgeting task where the reimbursement policy left room for interpretation. It led with the expected estimate, then showed how a different reading of the policy would change the total. On drafting reports from data, it scored 90.6% in our evaluations, compared with 86.9% for Opus 5.5.

We tested Claude Opus 5.6 on finding vulnerabilities with source code access. In the same amount of time, it was able to find a lot more of the vulnerabilities we knew existed in those repositories. Opus 5.5 found 46% of them, and Opus 5.6 found 75.4%. It reports more false positives, but we have good verification flows for that. For our customers, this means fewer unpatched vulnerabilities stay in their production systems.

A clear win we’re seeing with Claude Opus 5.6 is more production-ready CAD, and fewer designs that look right in a picture but that an architect can’t use. Our internal team of architects compared the same stadium from four models in a blind comparison and picked the one from Opus 5.6. On checking construction drawings for errors, it finds 36% of known issues, against 19% for Opus 5.5.

With Claude Sonnet 5.6, reviewers get more from a merge request before they ever open the diff. Its merge request descriptions give reviewers more to work with, including caveats and explicit asks, and it also follows the requested workflow it’s given. For developers, that means more context up front.

In our testing, Claude Opus 5.6 ranked attack paths more accurately than Opus 5.5, in just 6–9 turns versus 16–24. It gathered all the data it needed up front, picked a method and carried it out, the way a line cook works through a ticket. That can accelerate remediation of the exposures that matter most.

Claude Opus 5.6 pushes coding agent intelligence further. It outperforms Opus 5.5, especially on harder tasks. In the IntelliJ IDEA monorepo, it correctly ignored file changes in excluded directories, even deleted ones, by using the IDE’s file index, while Opus 5.5 relied on Bazel’s exclusion list and failed the first regression test. The highest gain is on our internal Q&A benchmark, where it solved 217 of 220 tasks against 192 for Opus 5.5.

We gave Claude Opus 5.6 what a staff mechanical engineer would do. You want a bracket that’s as light as possible, can’t break, and can actually be manufactured with common processes. In one hour, with no human in the loop, it delivered a 484 gram part without violating the strength or manufacturing checks. It’s clearly better than Opus 5.5. An engineer would be very happy, because there’s verifiable proof for why this design will survive the real world.

We’ve been really impressed with Claude Sonnet 5.6, especially the writing. On a market research doc, it stated the problems clearly up front and added useful commentary on what’s working and what isn’t in each example. It also uses more tables, diagrams, and visual separation, which people found easier to digest.

One of our tasks is to build a complete WebAssembly runtime from scratch. Every other model we’ve tried has capped out at around a 200x speedup. Claude Opus 5.6 did a full assembler JIT and got it up to 2,000x. It also kept its momentum for 24 hours from a single prompt on high-end creative work.

Claude Opus 5.6 found new security bugs in Firefox code we had already extensively scanned. It’s a very comprehensive model with strong vulnerability detection and patching capabilities, especially on tasks that work across large amounts of context.

An example of a long, multi-step task we’d give Claude Opus 5.6 is a credit committee review. In one of our eval tasks, from a one-line prompt, Opus 5.6 read a loan’s full amendment chain, including an amendment filed only as an exhibit. It caught where the company’s filings disagreed with the credit agreement, details Opus 5.5 missed.

According to our internal computer vision benchmarks, Claude Sonnet 5.6 is the type of workhorse we look for, with top-tier vision accuracy. For analyzing vehicle photos, it was a clear step up from Sonnet 5.5.

I gave Claude Opus 5.6 a detailed spec for a data analyst tool I’d built myself the week before, and asked for the whole thing in one go. As it built, it tested its work on different screen sizes and checked what happened when things broke, and its report was candid about what was still missing. I still review everything, but I’m starting from work that’s already been tested, which means I can get a working version in front of a client much earlier.

We ran 50 finance questions through SuperAnalyst with Claude Opus 5.6. It read 2.6 times as many documents as Opus 5.5 and found more recent sources, with about half the model calls. In finance a minor miss in a filing can mean a major miss in the outcome. It’s an improvement to Opus 5.5, and we should ship it.

For UI design, I’d pick Claude Opus 5.6 over Opus 5.5 10 times out of 10. It uses spacing more effectively, and its designs feel noticeably more user-aware. The graphics and illustrations are cleaner, and it avoids many of the AI tells that afflicted previous generations. Opus 5.6 requires much less steering to produce something I’d be happy to put in front of clients.

Claude Opus 5.6 is great at the hardest legal work. At Legora, we match each legal task to whichever model wins on our evals. In benchmark testing, the harder the reasoning, the wider its lead over Opus 5.5. In our product, it scores nearly 10% higher on the Legora BAR and reliably passes 50 rubric items its predecessor never cleared.

When I have Droids working through bugs in the backlog in parallel, I’d default to Claude Sonnet 5.6 at medium effort so I’m not burning extra reasoning where it doesn’t pay off. On a mix of code fixes and regression tests, medium got about as much done as high, wrapped up faster, and used ~45% fewer output tokens per run.

Claude Sonnet 5.6 delivers Opus-level research at Sonnet speed. On FrontierFinance, our benchmark of real investor questions, it matches Opus 5.5 and edges it out on cross-company comparisons and multi-period financial data, in about half the time. For the everyday questions analysts ask dozens of times a day, that’s exactly the trade-off we want.

We ran a bunch of our PCB design examples through Claude Opus 5.6, and I think it would become our default model across the board pretty easily. The capability ceiling has definitely moved up, especially on layout and routing tasks. For anything higher complexity, this is a huge win.

Safety

Below, we discuss the safeguards we’re launching with Claude Opus 5.6 and Claude Sonnet 5.6, and also what we learned about the models’ behavior in our prerelease safety testing.

Opus 5.6 was also tested by external evaluators, including the UK AI Security Institute, 10a Labs, Frontier Design Group, and METR. Summaries of their findings, along with the full details of our safety testing, are in the Claude Opus 5.6 and Claude Sonnet 5.6 system card.2

Safeguards

To prevent Opus 5.6 and Sonnet 5.6 from being used for harmful purposes, our safety mechanisms block certain categories of activity. In most cases, a classifier (an automated screening system) will redirect a potentially harmful query to a less capable model and notify the user (this happens automatically in our apps and can be enabled by developers using our API). The diagram below summarizes our safeguards for both models, and what they do and do not block; the topics covered by the safeguards are then discussed.

Biology

Opus 5.6 has stronger biological research skills than any model we’ve released so far. To prevent misuse in biology, we’ve been applying safeguards to our most capable models since we released Claude Opus 4 in May 2025. In June 2026, to stay ahead of the increasing levels of risk, we added broader safeguards covering many potentially dangerous areas of biological research. This fall, we concluded that the coverage of these safeguards needed to improve even further before we could release Claude Opus 5.6, and we delayed the model’s public deployment until these protections met a higher bar.

Our Responsible Scaling Policy calls for additional safeguards once our models reach certain thresholds of capability. One of them, CB-2, applies when a model without safeguards could provide the scarce expertise a well-resourced team would need to build a novel chemical or biological weapon. We have now determined that, without safeguards, Opus 5.6 meets this threshold. We’re comfortable releasing it due to our improved biological safeguards, as well as other protections like ongoing red-teaming. Biology requests blocked on Opus 5.6 will be redirected to Opus 5. Sonnet 5.6 does not meet the CB-2 threshold, but it is capable enough in biology that we are applying the same safeguards to a Sonnet model for the first time. Requests blocked on Sonnet 5.6 will be redirected to Sonnet 5.5. Blocks for both models will include some seemingly unrelated work while we work to reduce false positives.

Researchers who require broader access can ask their organizations to apply to our Life Sciences Verification Program. Our reasoning about the CB-2 threshold is laid out in more detail in the system card.

Cryptography and advanced mathematics

In recent months, while testing unreleased models, researchers at Anthropic and OpenAI have found weaknesses in some of the cryptographic algorithms that protect data on the internet. These weaknesses were always present but took the capabilities of advanced frontier models to discover. If these and similar flaws could be turned into practical attacks on commonly used algorithms, then passwords, messages, bank accounts, and other information belonging to billions of people could be exposed to malicious actors. We reported our findings to the US government months ago, and we have recommended that organizations move to stronger encryption as soon as possible. The discovery of these weaknesses gives defenders advance warning and time to improve their encryption. But we are concerned about the possibility that further advances in AI capabilities could expose increasingly severe cryptographic weaknesses.

Because of the interconnected nature of mathematics, it is very difficult to predict which forms of mathematical research might produce information relevant to cryptography (for example, decades-old results in algebraic geometry were used to break SIDH, a method for exchanging encryption keys that was developed many years later). With frontier AI models powering what seems like decades of mathematical progress in a period of a few months, it is difficult to know how quickly a given line of research might yield a new cryptographic vulnerability.

We are working on a long-term framework for how to responsibly disclose cryptographic findings in stages, in a way that protects the public and advances national security imperatives, but also gives access to cryptographers and the public after a certain period of time following the initial disclosure, in order to promote the discovery of new and stronger encryption and to assist defenders. We sympathize with the concerns of both national security professionals who want to protect the public, and cryptographers who believe disclosure and access are key to effective defense. Our framework will attempt to balance both concerns. We expect to announce additional details soon.

For right now, we believe it is the right move to block model uses that might accelerate the discovery of more cryptographic weaknesses. As certain kinds of mathematics could help weaken or break the encryption that protects data on the internet, we have implemented classifiers on Opus 5.6 and Sonnet 5.6 that will redirect some queries to Opus 5.5 and Sonnet 5.5, respectively. They will trigger for most research on cryptography, number theory, complexity theory, and quantum algorithms, and some research in adjacent fields like algebraic geometry and combinatorics. We have placed strict limits on similar uses of our latest models within Anthropic. The exception is a small team of our researchers who continue their work for defensive purposes, testing which encryption methods remain secure and helping to fix those that don’t. This team consults closely with the US government and we aim to responsibly disclose what we discover.

Opus 5.5 and Sonnet 5.5 remain available with their existing classifiers, so there is no regression in capability for existing Claude users. But since a single successful jailbreak could compromise privacy across the internet, it is important to err on the side of initially being strict with safeguards for more powerful new models. We expect to work quickly to reduce false positives in our new classifiers and, when our full framework is in place, narrow the classifier policy.

LLM pretraining research

We’re launching Opus 5.6 with a new classifier that blocks research on pretraining large language models. We don’t want to hold back capabilities from our users without good reason, and we want to explain clearly why we’re implementing this safeguard.

AI models are getting better at finding ways to improve future AI models, by researching algorithmic improvements. If models with powerful AI research capabilities were widely available, we would expect to see much more rapid AI development. Although fast progress in AI capabilities is welcome in many ways (for example, it brings medical advances closer), it needs to be paired with relevant safety mechanisms: without efforts to pace the frontier of AI development, it is unclear whether safety mechanisms can keep up, and humans risk losing control of the AI development process.

Not only that, but if our models could be widely used to build other powerful AI models, it would potentially undermine the very safeguards we describe in this section. Developers could use Claude to train models that are advanced in their capabilities but that don’t have guardrails in areas like biology and cybersecurity, and which could be used for harmful purposes. Finally, if Claude’s capabilities for improving AI models were used by developers in authoritarian states, their governments could begin to close the gap in capability between their models and those in democracies. It is our view that democracies must stay ahead in AI capabilities, since they have more checks on the power of their governments.

Opus 5.6’s classifier will trigger on work involving pretraining data, tokenizers, architectures, optimizers, and scaling (we estimate this is fewer than 0.1% of sessions, and we continue to work on reducing false positives), and reroute the request to Opus 5.5 instead. When Opus 5.5 takes over in the conversation, users will see a notice. The classifier is not intended to block general coding work, traditional machine learning research, fine-tuning, AI safety research that is unrelated to pretraining, or work on reinforcement learning or kernels for standard ML accelerators. Note that Sonnet 5.6, which is less capable at AI research, does not have this classifier. However, both Opus 5.6 and Sonnet 5.6 are (similarly to Claude Fable 5.2) also trained in ways that limit what they know about pretraining research, AI architectures, and writing kernels—our aim is that their capabilities are not a meaningful advance on Opus 5.5 in these areas.

We have received criticism for this decision since we announced it last week. We continue to believe that blocking external pretraining research is the right thing to do for the reasons just stated, but we are sympathetic to the specific criticism that AI R&D within Anthropic should also have limits. As announced in November, we delayed our own next major pretraining run by at least six weeks and have been piloting a voluntary internal deployment delay for new and more capable Anthropic models. We are also engaging with, and are broadly positive towards, legislation that would require longer internal deployment delays for all frontier AI companies. In the near future, AI R&D should be slowed both inside and outside frontier AI companies. This is why we support policies that apply to every frontier AI developer, covering both internal AI research and publicly released models.

Harmful images

We’ve launched both models with a classifier in our apps that blocks images that include adult content, nonconsensual intimate imagery, and images that sexualize children. When a block occurs, this classifier does not redirect to a different model. Like any classifier, this will occasionally block harmless content, and we’re working to make it more discerning.

Cybersecurity

Like previous models, Opus 5.6 and Sonnet 5.6 both show strong cybersecurity capabilities. We’ve therefore applied the same classifiers as we did to previous models (including Opus 5.5 and Sonnet 5.5), designed to prevent them from engaging in tasks like writing software exploits. Cybersecurity professionals who need access to these capabilities for defensive work can apply to our Cyber Verification Program. We’ve simplified the application for the Defense Access tier of the program, which reduces blocks on cyberdefense work, and made the review process much faster. We’ve also improved the cybersecurity classifiers for the Defense Access tier to reduce false positives by at least 60%.

Alignment

As we explain in a new post on our current approach to how we align Claude, we use many different training methods to work toward the vision set out in the constitution (a new version of which we’re also publishing today). In our predeployment testing, we check how close we’ve come in a wide variety of ways, including in thousands of scenarios that are designed to elicit undesirable behavior and systems that monitor how Claude behaves in training and internal work at Anthropic.

Claude Opus 5.6 and Claude Sonnet 5.6 performed as well as, or better than, any of our previous models on 10 of 11 alignment measures in our automated behavioral audit.3 As shown below, both models acted out of line with the constitution more rarely than any previous model and showed particular improvements in honesty. For example, on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3.3% of the time—down from 17.3% of the time in Opus 5.5 and 11.7% of the time in Sonnet 5.5.

Acting against the constitutionDishonesty on coding tasks

Sonnet 5.5

Opus 5.5

Mythos 5.2

Sonnet 5.6

Opus 5.6

Error bars show approximate 95% confidence intervals. Source: system card, Figure 6.4.1.A.

Sonnet 5.5

Opus 5.5

Mythos 5.2

Sonnet 5.6

Opus 5.6

Error bars show approximate 95% confidence intervals. Source: system card, Figure 6.5.4.3.A.

All of our safety and alignment assessments are reported in full in the Claude Opus 5.6 and Claude Sonnet 5.6 system card.

Enterprise Frontier Safeguards and Opus 5.6

Opus 5.6 is available with Zero Data Retention (ZDR) for enterprise customers on the Claude Platform or through cloud platforms that have a relationship with Anthropic or our partners.

Data retention is important for safety because it allows us to identify and interrupt sophisticated attacks that are often spread across multiple sessions (in such cases, each request might look harmless on its own). We don’t train Claude on commercial customers’ data without their explicit permission, but we understand many customers have additional legal, contractual, or internal requirements that restrict outside vendors like Anthropic from storing their data. To make sure we can continue to combat abuse while honoring those requirements, we developed Enterprise Frontier Safeguards (EFS). With EFS, customers encrypt and store their own data, and our automated systems monitor it for abuse. Neither Anthropic personnel nor your cloud provider’s personnel can access your inputs and outputs. We recommend that customers begin the process to implement EFS, though it is not required for Opus 5.6.

For self-serve Claude Platform customers, Opus 5.6 is available with data retention. Data is stored for 30 days by Anthropic or your cloud provider. It is then deleted, except in limited cases. Companies that do not currently have an account team can apply for ZDR through our Verification Portal.

Availability and features

Claude Opus 5.6 and Sonnet 5.6 are available today on all platforms, including Amazon Web Services, Google Cloud, and Microsoft Foundry. Developers can get started with claude-opus-5-6 and claude-sonnet-5-6 on the Claude Platform. On the Claude apps, both models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default.

Claude Platform: Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens. Both Opus 5.6 and Sonnet 5.6 use preserved thinking and support summarized thinking. For both models, thinking is always on, and requests that turn it off will return an error. If you use Sonnet 5.5 without thinking today, set effort to Low and raise max_tokens (see our prompting guide for prompts that minimize latency).

Double usage limits for the holidays: We’re offering up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT. Claude accounts (or your organization, for Team and Enterprise plans) that were created before December 21 at 10 a.m. PT will receive this automatically. Most users who were already on an eligible plan by then will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT. Terms apply.

Shareable guest passes: We’re also giving eligible Max and Ultra subscribers extra guest passes to share (one on Max and two on Ultra). This applies to customers who have been subscribed for 31 or more days. Note that extra guest passes are available only to users who pay on the web and are not available in the EU, UK, or a few other countries. Terms apply.

Claude Duet: Both Opus 5.6 and Sonnet 5.6 are rolling out for use in our proactive agent, Claude Duet.

Claude 3D Builds: Claude 3D Builds is a new artifact type for designing 3D objects with Claude. Users can describe what they want to make, and Claude will build a 3D model, which can then be refined and exported to be built or 3D-printed.

Fast mode: Fast mode is available for Opus 5.6 on Google Cloud and is coming soon to the native Claude Platform. It runs at up to 2.5x the speed and costs $8 per million input tokens and $40 per million output tokens.

### [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber)
2026-12-21 · OpenAI Blog
Evidence: first-party · single source · full text

> ” “Intel silicon is the foundation of the world’s computing infrastructure, and that foundation is only as secure as the firmware that commands it

“GPT‑6.2 Cyber solves complex problems in significantly less time than previous frontier models, sometimes succeeding where other models had spent days trying before eventually giving up. It is by far the best model we’ve used for long, complex exploit development tasks. What makes GPT‑6.2 Cyber particularly impressive is its breadth of capabilities across mathematics, formal reasoning, cybersecurity, and engineering, while still being able to communicate clearly. The latter is often underrated but is incredibly important when humans and AI conduct research together. This is a truly elite model. We’re amazed by what it can do.”

“GPT‑6.2 Cyber is the most performant cyber model we have ever evaluated. We’re already hard at work using it to secure critical US Government infrastructure.”

“Method is frequently deployed against challenging security workloads such as large application vulnerability research or security architecture refactorization - GPT‑6.2 Cyber has unlocked a new step change in outcomes possible in our system.”

“Security is foundational to everything we build at NETGEAR. Through our partnership with OpenAI, we are excited to deploy NETGEAR’s decades of networking expertise with OpenAI’s advances in frontier AI-powered firmware analysis across our Consumer and Enterprise products, reinforcing our commitment to protecting customers and raising the bar for the industry.”

“Intel silicon is the foundation of the world’s computing infrastructure, and that foundation is only as secure as the firmware that commands it. We see an incredible opportunity to proactively strengthen this foundation at every level by pairing Intel’s deep, hardware-level architecture expertise with OpenAI’s advanced model reasoning to create a paradigm shift in firmware security.”

“What impresses me most about OpenAI’s Cyber models is how little direction they need. We can give them a research question and watch them develop hypotheses, run experiments, and come back with working demonstrations of security failures. With GPT‑6.2 Cyber, our security engineers have been able to pursue the ten other leads they never had time to investigate.”

### [Introducing Sysdig’s CLI Scanner MCP Mode](https://www.sysdig.com/blog/introducing-sysdigs-cli-scanner-mcp-mode)
2026-12-21 · Falco / Sysdig Blog · Falco / Sysdig
Evidence: first-party · single source · full text

> The scanner ranks by real risk, depending on if the vulnerability is actively exploited, likely to be exploited, or blocking a policy

Here’s a scenario familiar to many developers today: You’ve just scanned your image, and it failed with more than a hundred vulnerabilities. Before the container can ship, someone has to go through the scan results and decide which findings actually matter. To fix these vulnerabilities, they have to trace each one back to the Dockerfile and apply the patch, followed by a rebuild and another scan to check that the fix worked. Even if your scan takes minutes, the remediation process can drag on for weeks.

More of this work now happens in AI coding tools like Claude Code, Cursor, and GitHub Copilot. Developers are already using these tools to write code and fix bugs, so it makes sense for vulnerabilities to be fixed there too. With the latest version of Sysdig’s CLI Scanner, this is now possible.

Your scanner, inside your AI coding tools

Sysdig’s CLI Scanner now includes an MCP Mode, so it can run as an MCP server, connecting directly to the AI coding tool a developer already uses.

This changes how vulnerability remediation works for developers. Now, a developer can simply ask their AI coding tool (let’s say Claude Code) to scan an image. The scan runs through Sysdig, and Claude explains the result. This includes whether the image passes policy, where the vulnerabilities come from, and which ones to fix first. When the developer asks for a fix, Claude proposes a Dockerfile change and waits for approval. It then rebuilds the image under a new tag, scans it again, and compares the two scans to show what was fixed and whether the image now passes.

Here’s what that looks like in practice. A Go-based Alpine image fails its scan because a policy rule is broken. Most of the findings trace back to three sources: the Go toolchain, the x/net module, and OpenSSL in the Alpine base. The developer can simply ask Claude to fix everything that’s fixable, and it will rewrite the Dockerfile with a newer Go builder image, a newer Alpine release, and an updated x/net. After the image is rebuilt and rescanned, it passes, with no new vulnerabilities introduced. The whole loop, from failing image to verified fix, happens in one conversation.

What your developers get

Bringing the CLI Scanner into your AI coding tools changes where the work happens and how your developers work with it. With this scanner, developers get:

A clear starting point. Not every critical CVE is equally urgent. The scanner ranks by real risk, depending on if the vulnerability is actively exploited, likely to be exploited, or blocking a policy. Developers can use this to prioritize vulnerabilities that matter most.

The exact line to fix. Fixes map to the Dockerfile line that introduced the vulnerability. Often a single base image update can clear most of the list, and the scanner tells you when that’s the case.

A fix you can verify and trust. Every fix ends with a before/after report showing what was fixed, what's still open, and which policy failures are resolved. The result is confirmed by a re-scan, not by the AI's word.

The same rules as your pipeline. Every scan applies your own Sysdig policies and risk acceptances, just like CI, and nothing is rebuilt until the developer approves the change.

From “you have vulnerabilities” to “here’s the fix”

Shift left has always been about bringing security to where the code is written. For most teams, that has meant the earliest stages of the software development lifecycle, and shift-left security has involved scanning every build and blocking what fails. Today, more software is built with AI coding agents, and these tools are where developers spend their time. With MCP mode, Sysdig becomes part of that workflow, so finding and fixing vulnerabilities happens in the same place the code does. Instead of just telling your developers what’s vulnerable, Sysdig works with them to fix the problem inside the tools they already use.

Sysdig’s CLI Scanner MCP Mode is available now. If your team already uses the CLI Scanner, just update to v1.33.0 or later and connect it to your AI coding tool. Request a demo to see it in action, or learn how to set it up today.

### [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2)
2026-12-18 · OpenAI Blog
Evidence: first-party · single source · full text

> 2 has made Fin Voice noticeably more reliable

“GPT‑Live‑1.2 has made Fin Voice noticeably more reliable. In our tests, it reduced hallucinations in voice generation by an order of magnitude and improved answer reliability by about 20% compared to GPT‑Live‑1.1.”

“What impressed us about GPT‑Live‑1.2 was how reliably it turned conversation into action. In our tests, GPT‑Live‑1.2 successfully delegated 79 of 80 spoken requests to Breeze for action in the CRM.”

“We gave Aidan, our AI employee, a virtual clicker to coordinate live browser actions while leading a call. What impressed us about GPT‑Live‑1.2 was how naturally it timed those actions to the conversation, clicking at the right moment without breaking flow. In our early tests, Aidan got that timing right 94% of the time, a significant leap from what we saw with GPT‑Live‑1.1.”

“Our customers talk to Mike, noon’s voice shopping assistant, the way they’d talk to a person - in their own language and changing their minds mid-sentence. In our tests, GPT‑Live‑1.2 was faster, handled interruptions and corrections cleanly, and was noticeably more accurate with Arabic numbers across dialects, so customers get exactly what they asked for.”

### [Group-IB Launches Cyber Readiness Platform that Turns Tabletop Exercises into A Scalable Service Line for MSSPs](https://news.google.com/rss/articles/CBMi6gFBVV95cUxOcVNSbVdfU1N3aFVndDRMWThKRkxwMkJPdGlQNDhFNnptcWVsVEZDV1hBd3NyYl96cGtIZlNRMDBQSWdUblhYZjY0ZjBNUGJ1dG5QY2k4SXFKX1lHYU1FMjJEUU95b1ZMMmFLemJNcGc3LWhwNlJGcFQ3V3h5cmUtelRYTjFaVGNSeTVKMzdqWnZfTkcySHJfcHhVMmFkbXY3M0RrWkQ3NmpjVFJPNXRMNTB6UFJ0MU8wMGF0Q1p3OHR0Smx1N0QxblViTDlfWUN2cW51bjBRY2M2Y3NRY2hNQXRRRlQzanFTVHc?oc=5)
2026-12-17 · Google News: Kudelski Security · Kudelski Security
Evidence: aggregator · aggregator only · no text

### [Introducing the Socket Shield Partner Program](https://socket.dev/blog/socket-shield-partner-program?utm_medium=feed)
2026-12-17 · Socket
Evidence: first-party · 2 sources · full text

> Today, we're launching the Socket Shield Partner Program to expand our channel network and help cybersecurity solution providers grow their software supply chain security practices

Today, we're launching the Socket Shield Partner Program to expand our channel network and help cybersecurity solution providers grow their software supply chain security practices. The program brings together approximately 15 strategic partners, eight of which provide national coverage, with GuidePoint Security as a flagship partner.

As enterprises accelerate their adoption of AI coding tools, open source dependencies are entering codebases faster than security teams can review them. Attacks targeting package registries, developer tooling, and CI/CD infrastructure are creating demand for security capabilities that extend beyond traditional software composition analysis (SCA).

We're expanding our channel network to meet that demand and equip partners with the technology, resources, and technical expertise to help customers secure their software supply chains.

Building a Collaborative Channel Partner Network #

The Socket Shield Partner Program creates opportunities for partners to collaborate directly with our teams, provide input on our product roadmap, shape joint go-to-market initiatives, and help us address the security challenges their customers face.

Access to demo environments, product training, and presales support enables partners to develop their own expertise in Socket's technology and support customer evaluations and deployments. Joint account planning, co-branded campaigns, and market development funds create additional opportunities to generate demand and reach new customers.

Partners can also bring Socket's security capabilities to organizations while complementing their existing application security investments, opening opportunities within both new and established accounts.

Three Tiers of Partnership #

The Socket Shield Partner Program offers three tiers, with commercial benefits, technical resources, and opportunities for collaboration that scale with partners' sales activity and expertise:

Defender: Partners receive deal registration discounts and protection, renewal protection, sales enablement, access to demo licenses, presales support, and threat research briefings.

Interceptor: Partners gain additional benefits, including joint account planning, co-branded marketing and sales campaigns, eligibility for market development funds, early access to the product roadmap and betas, and priority support escalation.

Zero Day: Our highest partner tier provides executive sponsorship, a seat on Socket's Partner Advisory Council, opportunities for joint blogs and customer case studies, and expanded commercial incentives.

Launching With GuidePoint Security #

GuidePoint Security joins the Socket Shield Partner Program as a flagship partner, bringing extensive experience advising enterprise customers on cybersecurity strategy and technology investments.

“We're seeing growing demand from customers for software supply chain security capabilities that complement their existing application security investments. Socket's investment in its partner ecosystem, particularly in sharing threat research and technical expertise, creates opportunities for us to better serve those customers and grow our practice,” said Justin Iwaniszyn, Director, New & Emerging Alliances at GuidePoint Security.

Become a Socket Partner #

The Shield Partner Program is an opportunity for cybersecurity solution providers to expand their application security offerings with technology and expertise dedicated to securing the software supply chain.

To learn more about the Socket Shield Partner Program or explore partnership opportunities, contact us at partnerships@socket.dev.

### [Fortinet Introduces FortiAgent to Unify Network and Security Operations Across the Security Fabric](https://investor.fortinet.com/news-releases/news-release-details/fortinet-introduces-fortiagent-unify-network-and-security)
2026-12-17 · Fortinet IR News · Fortinet
Evidence: first-party · single source · excerpt only

> New agentic AI workspace gives network and security teams one agent to accelerate investigations, simplify troubleshooting, and execute changes with human approval SUNNYVALE, Calif

New agentic AI workspace gives network and security teams one agent to accelerate investigations, simplify troubleshooting, and execute changes with human approval SUNNYVALE, Calif., Dec. 17, 2026 (GLOBE NEWSWIRE) -- Fortinet ® (NASDAQ: FTNT), a global cybersecurity leader driving the convergence

### [macOS 27.3 Adds Granular Privacy Controls | Huntress](https://www.huntress.com/blog/macos-tcc-privacy-controls)
2026-12-17 · Huntress Blog · Microsoft Security
Evidence: first-party · single source · full text

> In October 2026, Apple hinted that changes were coming to its Transparency, Consent, and Control (TCC) framework in the form of "additional controls to ensure that users who...

In October 2026, Apple hinted that changes were coming to its Transparency, Consent, and Control (TCC) framework in the form of "additional controls to ensure that users who genuinely wish to grant an app this extraordinary level of access can only do so with very explicit user action."

These changes went live on December 14 with Apple's release of its latest macOS version, macOS 27.3 Golden Gate.

Before we dig into these changes, let's establish a baseline understanding of Full Disk Access and the TCC framework, which handles this security classification for Applications.

Background

TCC is a framework Apple developed to manage access to sensitive user data on macOS. The primary goal of TCC is to empower users to define how their data is accessed by applications, how applications can access and control peripherals, and how applications can access and control other applications. You may know it as the "Would you like application-X to have access to resource-Y?" prompt.

Figure 1: TCC authorisation prompt

These user-informed decisions appear in System Settings -> "Privacy & Security", providing a clear window into your consent history. This view combines per-user privacy controls and system-wide configuration, both of which are managed by dedicated instances of tccd, the framework daemon.

Notably, in September 2026, with the release of macOS 27.0 Golden Gate, Apple made significant changes to how the user-level TCC database (TCC.db) was stored and managed via private Apple entitlements. These changes included relocating the per-user database to a SIP-protected directory within: /private/var/containers/Data/ProtectedSystem/[GUID]/Data/Library/Application Support/com.apple.TCC/TCC.db, making it inaccessible to any process not blessed with a plethora of new private Apple binary entitlements.

This system is by no means perfect. If you're brave enough to go down the rabbit hole of user-intent, check out this beautifully detailed blog by Dr Howard Oakley.

Full Disk Access

While some access is gated by TCC permissions and approvals, there are spaces you simply can't reach. For instance, using Terminal.app to access your iMessage folder at ~/Library/Messages is not permitted.

Figure 2: Denied access to TCC-protected location

Full Disk Access gets around this. To avoid the complications of granular user access controls (or at least as granular as the Apple ecosystem allows), developers are increasingly asking users to grant applications Full Disk Access, a classification that allows an application to bypass macOS privacy protections. This is currently gated by an auth prompt and applies to all users on the system (committed to /Library/Application Support/com.apple.TCC/TCC.db database).

As these permissions generally carry down via process lineage, you can see how a malicious script - for instance, an infostealer - executed via an FDA-approved Terminal.app can cause a lot of damage.

Device Control and Data Access

The release of Golden Gate also gave us Device Control and Data Access, a TCC category establishing access to "view and send email, edit contacts and photos, monitor your keyboard, track websites, record your screen, control any app on your Mac", punctuated with a splash of Apple-ambiguity: "and more".

Previously, these settings were classified under the Accessibility subcategory of TCC, which strictly managed applications that were allowed to "control your Mac" and interact with other applications on the system.

Figure 3: New 'Device Control and Data Access' category introduced in Golden Gate

Figure 4: The 'old' design, in macOS Tahoe and prior versions

Changes to macOS 27.3

With the release of Golden Gate 27.3, significant changes have now been made to the TCC framework, and most notably to the Full Disk Access and Device Control and Data Access privacy categories.

As detailed in Apple's Release Notes for macOS 27.3 Golden Gate, more "granular controls" have been devised for Device Control and Data Access, and Full Disk Access. Apple goes on to state that their aim is to assist users in making informed decisions about data risks when granting greater access to any application. That guidance is especially relevant as AI agents and automation tools become more common.

These changes materialise with:

Added System & App Protection Override classification

Apple has split Device Control and Data Access into two distinct TCC categories: (1) System & App Protection Override, and (2) Accessibility. The latter is now wholly targeted at assistive technologies, and requires the applications requesting that access to be signed with a designated entitlement, governed by Apple. The former introduces a new category created for applications to create automations and interact with other applications, which may hold or process user data.

Figure 5: System & App Protection Override 'warning screen'

There will be guidance encouraging users to grant access only to the specific apps (for System & App Protection Override), with the option to configure apps to ask every time they require access.

Figure 6: Per-app configuration to enforce request per grant

These per-app controls allow users to tailor access. For instance, a user could grant automations access to applications like Mail, without also providing access to Calendar or Messages, by default.

If a user chooses to override system protections - effectively bypassing these tightly controlled protections - they will need to click through a series of prompts acknowledging the broad scope of access provided to the application.

Figure 7: System & App Protection Override 'scare screen' to assist in informed user consent

A transparency indicator appears when a requesting app is controlling another app using System & App Protection Override.

Refined Full Disk Access workflow

Granting Full Disk Access will now include additional steps designed to steer users away from granting broad, extraordinary system access and to allow access only to prescribed folders that may be required.

Figure 8: Full Disk Access 'warning screen'

This encourages users (and developers) to be more thoughtful with the data that they expose to an application. Any user applying Full Disk Access to an application will now be greeted with a consent prompt detailing protections being bypassed and any personal information that could be exposed by granting this access.

Figure 9: Per-consideration click-through acknowledgement to enable final application of FDA

Any application granted Full Disk Access prior to upgrading to 27.3 will retain this classification. There is no need to re-apply it through the updated workflow.

Considerations when upgrading to Golden Gate 27.3

The changes introduced by Apple appear to be a considered response to the prevalence of AI-agent-driven automation, where data that was once reachable only through a deliberate act by the user is now routinely exposed to autonomous software acting on their behalf. Often the actions themselves were under a blanket permission whose scope the user never fully understood.

Overall, this is largely a step in the right direction when it comes to informed user consent. It will, however, require developers to update their applications to account for situations where users provide specific folder access, as opposed to carte blanche access to the filesystem.

The installation of applications that require justified Full Disk Access permissions, such as the Huntress agent, will require the user to step through the aforementioned screens for manual installation. Some vendor documentation may take time to update, which can break documented installation and setup workflows. Deployments and configurations managed via MDM will not be affected by this change.

As macOS 27.3 will retain all Full Disk Access and Device Control and Data Access configurations, this may be a good time to revisit any applied Privacy & Security permission choices that exist on your system.

### [Check Point AI Security Now Available as a Third-Party Guardrail for Amazon Bedrock AgentCore](https://blog.checkpoint.com/ai-security/check-point-ai-security-now-available-as-a-third-party-guardrail-for-amazon-bedrock-agentcore/)
2026-12-17 · Check Point Blog · Check Point
Evidence: first-party · 2 sources · full text

> On December 1, Check Point announced its integration with Amazon Bedrock AgentCore through third-party guardrails, a new capability in AgentCore Policy announced during AWS...

AI agents are rapidly changing how enterprises use artificial intelligence. As organizations move from assistants that answer questions to agents that perform work across applications, data and enterprise systems, securing every action and interaction becomes critical.

On December 1, Check Point announced its integration with Amazon Bedrock AgentCore through third-party guardrails, a new capability in AgentCore Policy announced during AWS re:Invent, and now generally available.

Extending Security Beyond the Prompt

As enterprises move from AI assistants that answer questions to agents that perform work, every action becomes a potential attack surface. Security teams need a consistent way to protect these interactions without adding security logic to every application.

This protection comes in two parts: First, Amazon Bedrock AgentCore helps organizations build, connect and optimize agents securely at scale, while AgentCore Policy provides a centralized way to control what agents can do. Second, with Check Point’s integration with Amazon Bedrock AgentCore, customers can add Check Point AI Security as a third-party guardrail for AgentCore Policy.

This combination of security features extends threat detection beyond the conversation to the interactions between agents and their tools, bringing detection of jailbreak attempts, indirect prompt injection hidden in tool responses, sensitive data exposure and DLP, and harmful content into centralized policy enforcement outside the agent’s code.

Check Point provides the security detection results, while AgentCore Policy evaluates those signals against the customer’s policy to determine whether selected agent actions are allowed or denied. This integration gives organizations consistent enforcement without having to rebuild security controls for every AI application.

“With Check Point AI Security integrated with Amazon Bedrock AgentCore, organizations can move beyond securing the prompt to securing agents at scale.”

Get Started

Learn more in the Check Point press release.

Ready to strengthen security for your enterprise AI? Explore Check Point AI Defense Plane on AWS Marketplace

### [Google Unveils Gemini Titanium AI Model for Advanced Cybersecurity Operations](https://www.infosecurity-magazine.com/news/google-gemini-titanium-ai-model/)
2026-12-17 · Infosecurity Magazine
Evidence: press · single source · full text

> Google said that a 48-hour early testing program, which involved five leading cybersecurity researchers and research groups, had resulted in the discovery and reporting of more...

Google said that a 48-hour early testing program, which involved five leading cybersecurity researchers and research groups, had resulted in the discovery and reporting of more than 100 zero-day vulnerabilities in critical internet systems. All findings are undergoing responsible disclosure.

Available Through Google’s Fairwind AI Cyber Defense Program

Titanium is now available to a select group of approved partners through the newly established Fairwind Beacon tier, which represents the most restrictive level of access within Google’s cyber defense program for trusted partners. Fairwind Beacon tier requires additional vetting and stronger security controls than lower tiers.

Launched in early September, Fairwind is widely viewed as Google's response to similar efforts by Anthropic, with its Glasswing initiative, and OpenAI, with Daybreak.

Google has already started rolling out Titanium to a limited number of Fairwind partners which are using it for a range of cybersecurity tasks, including:

Finding and fixing hidden browser bugs in Chrome alongside CodeMender, Google’s automated vulnerability discovery and patching agent

Real-world AI pentesting alongside Wiz’s Red Agent

Hardening company networks with the services of Mandiant Consulting

Accelerating threat investigations with services from Google’s Security Operations (SecOps) team

Image credits: Google / Stock all / Shutterstock.com

### [Navy: Booz Allen Hamilton awarded Cyber Integration and Test IV (CIT-IV) task](https://news.google.com/rss/articles/CBMioAFBVV95cUxPN0JDS1pRR0tWNHA5TEloam55UFh2NWhJaXZueEFRaUpVN2NWZ0ZoaDZhaVdXUTFwd19YQWk5c2NKUzViRE45NGE4RzB5VUdJODRreWdVbm9XX09ibHB6d09FM3ZyczVHd01jeXJVRHpQVDZZYm8zYk5sWFVKamxaVkc4ZE5oVV80NVVnSlNmQ0k2N1BxdlF5T3FaNlA4WEF1?oc=5)
2026-12-17 · Google News: Booz Allen Hamilton · Booz Allen Hamilton
Evidence: aggregator · aggregator only · no text

### [Introducing Claude Conjectures](https://www.anthropic.com/conjectures)
2026-12-17 · Anthropic News · Secureworks
Evidence: first-party · single source · full text

> For example, sharks are famous for their sense of smell, but have only a few dozen known smell-receptor genes; Claude found an overlooked group of genes—often hundreds or...

Over the past two months, our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries. The agents analyzed publicly available genomics data, using existing techniques and new ones developed with our team. We’re now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research. We’re also starting a grant program, providing up to $100 million in funding for scientists to pursue these conjectures.

The catalog spans the tree of life. It includes conjectures about:

Genetic codes that are read eight letters at a time rather than three, challenging one of biology’s most basic rules;

A previously overlooked gene that’s active in the human brain, a rare find in recent years;

Naturally occurring gene editors that could potentially be turned into tools for medicine;

A form of RNA splicing in human cells that might contribute to some postviral autoimmune diseases; and even

A new family of olfactory receptors that might resolve the long-standing question of why sharks have such a keen sense of smell.

We use the term conjectures to mean statements that are supported by strong evidence, but that haven’t been confirmed by experiment. They’re more developed than hypotheses (especially in the everyday sense of that term), and each has been refined by our human scientists. Each Claude Conjecture puts forth a specific claim, describes the evidence for it, explains why it could be important, and suggests ideas for further research.

Experiments will be critical in pursuing these conjectures—and we’re offering grants to researchers with the relevant expertise to design and conduct them. Scientists can apply for these grants with a form found alongside each conjecture on the catalog website (see below for more on how to apply).

We’ve also begun testing some of the conjectures in our own lab. We have preliminary evidence supporting four of them, involving a new family of RNA-guided enzymes that cut DNA, the likely role of a bacterial enzyme that has puzzled scientists for 50 years, a DNA-cutting enzyme in corals, and what might be the first described “self-splicing” proteins in animals. We report the evidence from these tests in a technical paper that we’re also posting today.

Claude Conjectures gives the first hint of a new era in biology in which ideas are plentiful. Our scientists have been impressed with the quality of the conjectures—they noted that they’d normally be lucky to come up with a handful of comparably strong ideas in a year. We look forward to working with scientists to see what this first catalog of conjectures yields, and to sharing what we learn as we go.

Making conjectures with Claude

We ran teams of thousands of Claude agents across publicly available data on genomes and protein structures. We usually gave the agents only high-level guidance, asking them to look for “anything that looks novel, unusual, or unprecedented that would, if true, change our understanding of biology or provide us with a lead for a new tool.” The agents organized themselves, with some coordinating the work and others brought in briefly for specialist jobs. Many of these searches are still running.

The agents found leads in several ways. Some ran custom analyses, such as searching for repeat patterns in DNA or for signs of known DNA-binding enzymes. Some ran models that predict how molecules fold and fit together. Many of these searches drew on our team’s database of protein and DNA data, called mgdb, which lets agents look up billions of proteins and the DNA around them. We’re making a public version available today as a connector for Claude.

One of the key methods Claude used to make these conjectures is what we call “genome gazing.” We provide Claude with up to 64,000 letters of raw DNA from public databases and ask it to identify noteworthy patterns without using any specialist software. From the sequence alone, recent models are often able to tell the structure, and sometimes even the function, of the proteins the DNA encodes. Our models are rapidly improving at these tasks, and we expect to share more on this soon.

Another method is to find distant relatives among proteins by looking at their shapes, which can be similar even when their sequences are not. Tools for comparing protein shapes exist, but users must choose between accurate but slow ones and fast but less accurate ones. Working with our team, Claude developed an algorithm that matches the accuracy of the slow tools at nearly the speed of the fast ones. We’re releasing this algorithm today as an open-source tool called VIA-align.

Even for agents, the process of discovery often involved teamwork and serendipity. One agent was wrapping up a search for salt-gland genes in sharks when it noticed an overlooked group of genes active in a shark’s nose. In another case, one team of agents had identified an interesting bacterial protein with no known target, and another was looking into unexplained edits in insect DNA. Together, their findings suggest a possible naturally occurring gene editor. In a third case, an agent set out to disprove a claim about sloths’ antibodies and instead stumbled on signs of unusual antibodies in hippos.

When an agent finds an interesting lead, other agents critique it. They then evaluate its novelty and how well the evidence supports the lead by reading through and citing the openly available scientific literature. From there, they attempt to reproduce the analysis, and another group of agents grades how important the lead would be if true. If a lead does well on these checks, the agents post it in a forum that our science team monitors, often tagging the people they expect to be most interested. Our scientists then engage with the leads they find most promising, requesting clarification, suggesting further analyses, and challenging the agents’ reasoning. This back-and-forth refines a lead into a conjecture: an idea that at least one scientist on the team believes is well supported and worth testing.

Conjectures across the tree of life

These conjectures concern bacteria, archaea, viruses, fungi, plants, and animals, as well as topics from the chemistry of DNA to the origins of complex cells to human disease. In the catalog, each conjecture is described, alongside the evidence that underlies it and suggestions for further research; the examples below give a sense of their range.

Some conjectures suggest that biology’s basic rules are more flexible than we realized. Consider the genetic code. Conventional wisdom is that DNA is written in four letters, which cells read three at a time. Each group of three specifies one of 20 amino acids, the building blocks of proteins, or acts as punctuation, like “start” and “stop.” A few exceptions are known, but Claude may have found more: viruses that use new DNA letters, bacteria that use an unfamiliar amino acid, and codes that are read four, eight, or even 16 letters at a time, a notable departure from the standard three.

Other conjectures concern how cells apply these rules. Many of these involve messenger RNAs, the working instructions for making proteins. These are normally copied from genes, but a marine microbe appears to build some of them from hundreds of small, overlapping templates. Our own cells may do something unexpected, too. When a human cell senses a virus, it activates an enzyme that cuts up RNA (both that of the virus and its own). The pieces were thought to be destroyed, but cells appear to splice some of them back together and may use them to make new proteins. Even more speculatively, this could be a way for cells to tell the immune system they’ve been infected, and could also help explain why infections sometimes trigger autoimmune disorders.

Still other conjectures may lead to new tools for medicine and science. Following up on one of them, our scientists investigated a new family of RNA-guided enzymes that cut DNA, which we’ve named FRIDGE. Another conjecture suggests that some bacteria can naturally edit DNA, using an approach that’s similar to base editing, a human-made method now in clinical trials. Another bacterium, found in the mouse gut, may rewrite part of a gene using a library of 137 stored templates. The catalog lists about 60 more conjectures like these under “Nature’s gene editors.”

And some conjectures may simply show us something new about the living world. For example, sharks are famous for their sense of smell, but have only a few dozen known smell-receptor genes; Claude found an overlooked group of genes—often hundreds or thousands of copies in a single shark species—that might encode a new family of smell receptors. In another case, agents noticed that hummingbirds may lack killer T cells, a part of the immune system that destroys infected cells and is thought to be present in all other land vertebrates. Other agents found that some bread molds may pass down the shattered genome of a giant virus, scattered across hundreds of tiny rings of DNA, without the protein shell that normally encloses a virus—a surprise, since hundreds of separate pieces should be easy to lose from one generation to the next.

These are just a few of the hundreds of conjectures in the catalog. Some will undoubtedly prove false; others may already be known to scientists. For the rest, we hope that sharing them can give labs new insight into their existing work, as well as promising ideas to pursue.

Working with the scientific community

These conjectures build on the work of generations of scientists. As we’ve been developing them, we’ve received feedback on them from biologists outside Anthropic. Below, we share some reactions from external scientists who have read—and in some cases have already begun researching—the conjectures.

“People will look back on this as a moment in time when something important changed. A common point of skepticism about AI is that it can’t generate new ideas. These conjectures challenge that premise; they show that scientists now have a new partner capable of generating ideas worth working on. So many important discoveries trace back to a molecular tool discovered in a genome mining campaign, like this project. New tools from the processes uncovered by these conjectures could have a massive impact.”

Michael FischbachStanford University

### [Progress on FlashProve: New features and improved efficiency](https://www.anthropic.com/research/progress-on-flashprove)
2026-12-17 · Anthropic Research
Evidence: first-party · single source · full text

> Measuring the deviation Any deviation allowed by a proof system may be exploited by an attacker, so it is important to quantify it

Alex Allain (Anthropic), Alessandro Chiesa (EPFL, StarkWare), Miranda Christ (MIT, RESI), Rahul Dalal (Anthropic), Giacomo Fenzi (EPFL), Ben Mayer (Anthropic Fellows Program, MIT), Roy Rinberg (Anthropic), Guy Weissenberg (EPFL)

Authors are listed in alphabetical order.

When you get a response from an AI model, you want to be confident that it was generated by the model you were promised. FlashProve, the open-source research prototype we released in November, lets a provider attach a cryptographic proof that its replies are consistent with the model it committed to in advance, without revealing information about the weights.

Today, we’re releasing an update to FlashProve that brings these proofs closer to real-world use. Cryptographic proofs could help detect a compromised server that tampers with tokens or swaps the model, and limit how much data can be exfiltrated in replies. They could also help a service provider show that it is serving a particular model, which could help verify AI development pacing.

These proofs are typically expensive to compute. To be broadly useful, they must be cheap enough to run on real workloads without giving up the properties that make them valuable: soundness (a false claim cannot pass, except with negligible probability), zero knowledge (the proof does not reveal secrets, such as a model's weights), and succinctness (the proof is short and quick to check).

This release of FlashProve includes updates that make such proofs more practical and private, namely:

Architecture hiding. A model's architecture is often as closely guarded as its weights. In the previous release of FlashProve, the model architecture was assumed to be public. In this release, we use a method that obscures the architecture: the provider publishes only a class of architectures, written in a domain-specific language, and the commitment and proofs are designed to hide which model in the class it’s using. The language combines common blocks such as attention, mixtures of experts, and state-space layers. As a proof of concept, we hid two quite different models, Llama 4 Maverick and NVIDIA's Nemotron 3 Super.

Proof of safeguards. The same domain-specific language also allows specifying safeguard constraints on the inference computation, letting the provider prove that safeguards ran on the request and reply. The provider commits to both a model specification and a safeguard specification, then proves the result of an inference computation and the safeguard's result on the request and reply.

We’ve also made FlashProve more efficient, brought it closer to native inference, and strengthened the formal guarantees of the executable verifiers:

Improved efficiency. Proving throughput is up to 30x higher than in our previous release: up to 3,680 tokens/sec per H100 on 1k-token requests (2,900 tokens/sec with architecture hiding), up from 110 tokens/sec. We attained this speedup despite using more precise versions of the model (10- and 12-bit integers rather than 4-bit). We estimate the overhead to be 3–5x the cost of vLLM’s prefill (4–7x with architecture hiding). Verifying takes 0.3–0.6 seconds on one CPU core at 1k tokens.

Longer context windows. The previous release of FlashProve proved requests of about 1k tokens. This release can prove requests of up to 8k tokens in short-context mode, or up to 256k tokens in long-context mode.

Toward floating-point computations. The previous release proved a 4-bit integer version of the model. This release can commit to the original weights in bf16 (a 16-bit floating-point format). The bf16 version is a research proof of concept: we fix our own rounding rule for floating-point computation, rather than reproducing the GPU's arithmetic (so small differences remain).

A formally verified fast verifier. In addition to a formally verified executable Lean verifier, we provide a fast verifier written in Rust. Using Aeneas, we formally prove that its core logic accepts only what the Lean verifier accepts (surrounding code and low-level speed optimizations are tested but carry no such guarantee). The Rust verifier also compiles to WebAssembly to run in a browser.

In this post, we provide an overview of this release, report its performance and features, and outline the underlying techniques.

A note on the cryptography: This release of FlashProve, like the previous one, relies only on a widely used hash function (BLAKE2b), modeled as a random oracle. The design is plausibly post-quantum, and avoids “structured” assumptions such as factoring, discrete logarithms, and lattices. The design uses the hash function only as a “black box,” so replacing it with another one would not require any protocol redesign. The protocol itself remains a research prototype, with no independent security audit.

1. System overview

This release of FlashProve introduces substantial efficiency improvements and features (architecture hiding, safeguards) that bring provable inference closer to practical use. Here we review the system’s setup and guarantees.

Setup

FlashProve is a commit-and-prove zkSNARK (zero-knowledge Succinct Non-interactive ARgument of Knowledge) for inference computations. It targets prefill, the phase of inference in which the model processes an already-known token sequence in a single parallel forward pass. By contrast, during decode, tokens are generated one at a time, each requiring its own forward pass conditioned on all preceding tokens.

One way to use FlashProve is as a recomputation server. In this setup (Figure 1):

The model provider commits to the secret weights of its model once.

The model provider’s inference server generates replies as usual.

A recomputation server, also run by the model provider, reruns the committed model over each batch of prompts and replies and produces a proof using FlashProve’s prover.

A client runs FlashProve’s verifier on the proof to verify its request.

This approach has two advantages. First, generation (decode) produces one token at a time, whereas recomputation (prefill) processes the prompt and the whole reply in a single pass, with far higher throughput. Second, it separates serving from proving: the inference server does not need to be modified, and it can run an optimized engine and reply without waiting for a proof. The recomputation server runs the FlashProve prover afterward, off the critical path.

Guarantees

A cryptographic proof shows that a reply is, on the whole, consistent with what an honest server could have plausibly sent; it does not guarantee a token-for-token match. However, in practice, an honest reply has little room to differ once the sampling seed is fixed. In earlier experiments, a server and a verifier running the same model picked the same token at over 98% of positions. When they differed, there were typically only two or three plausible alternatives. We measure that plausibility using an estimator, in our case the Divergence-From-Reference (DiFR) score (Section 3). In this setting, a cryptographic proof guarantees that the bound on this score is correct, but the score is not a perfect measure (e.g., an honest reply may score badly, and a manipulated one may score well).1

Even so, this weaker guarantee is useful in two ways:

It limits data exfiltration. A compromised inference server could hide data (e.g., model weights) in its choice of tokens. If only some replies pass verification, the server can convey at most the logarithm of the number of passing replies, in bits, without being flagged. Prior work uses this idea to bound exfiltration through recomputation; however, this requires trusting the recomputation server. FlashProve instead uses a cryptographic proof to establish much of that trust.

It can help detect when a different model has been used. A single proof cannot be taken as a guarantee of the model used. Confidence requires proofs across many tokens and varied prompts, since a model that behaves differently will tend to drift from the committed one. This is statistical evidence that the served model behaves like the committed model. Yet close variants can still pass: in tests we served replies from a 4-bit version of the model and checked them against the committed 10-bit version; on English text, they generally passed (whereas replies from an entirely different model almost never did).

2. Performance

We have obtained substantial performance improvements over the previous release. We added new functionality through several protocol variants, each specialized for a different use case. Below, we describe these variants and their performance profiles.

Protocol variants

This release includes three main protocol variants, which differ in data format and in whether they hide architecture.

Fast variant. The provider commits to model weights quantized to 10-bit integers. The architecture is public, as are some summary statistics of the weights, which are enough to fingerprint the model. This variant prioritizes performance at the cost of sharing information about the model; as such, it is more useful for proving inference of open-source models, where confidentiality of the weights is less critical.

Architecture-hiding variant. The provider commits to weights quantized to 12-bit integers. The proofs hide the architecture of the model as well as the weights.

bf16 variant (“exact sums”). The provider commits to the weights in bf16 (a 16-bit floating-point format) without quantizing them for a public architecture. In our prototype, we round numbers differently than GPUs do for floating-point computation. This proof of concept brings us one step closer to floating-point computation for provable inference.

We discuss the effect of quantization in Section 3 and architecture hiding in Section 4.

Efficiency

The table below shows the prover's speed (in tokens per second per H100), batch size (how many requests share one proof), how much a client downloads once and per proof, and the verifier's time for Llama 4 Maverick. We use this model for comparison with the previous release of FlashProve; this release supports a broad class of models, as discussed in Section 4.

Variant

Request length

Tok/sec per H100

Slower than vLLM prefill

Batch size

One-time download

Proof size

Verifier time

Previous release (4-bit)

1k

110

94–170x

1

6.5 MB

19 MB

21 s

Fast (10-bit)

1k

3,680

3–5x

344

6 MB

23 MB

0.3 s

128k

430

18–24x

1

11 MB

47 MB

0.9 s

Arch. hiding (12-bit)

1k

2,900

4–7x

288

7 MB

24 MB

0.3 s

128k

321

24–33x

1

9 MB

45 MB

0.7 s

bf16

1k

852

12–22x

104

15 MB

24 MB

0.6 s

Context windows

The previous release proved requests of about 1k tokens. Longer requests cost more to prove, because attention compares each token with the ones before it. We now support two modes:

Short (up to 8k tokens): Each request fits on one GPU, and many share a proof. All variants support this mode.

Long (up to 256k tokens): Each request is spread over several GPUs, and a proof holds about 128k tokens. The fast variant reaches 256k, and the architecture-hiding and bf16 variants reach 128k.

Figure 2 shows proving speed by request length, and Figure 3 shows the slowdown relative to vLLM's prefill. The fast variant drops from 3,680 tokens/sec at 1k to 247 tokens/sec at 256k, which is still faster than the previous release at 1k. The bf16 variant speeds up at the switch to long mode (from 374 to 534 tokens/sec) because its long mode avoids committing to every attention score.2 These long bf16 speeds are best cases: in long, multi-turn chats, the prover often falls back to a much slower method. The verifier can also see that a fallback happened, which reveals at most one bit about the weights and the texts in the batch.

These numbers are relatively optimistic. Real traffic costs more, since requests are padded and chat history is proved again at each turn. On synthetic loads, the fast variant took 6–16 times vLLM's serving time for chats and 160–190 times as long for long agent sessions.

Comparison with the previous release

Previously, we ran the prover on one H100 rather than eight, and produced one proof per request rather than per batch. The proved statements were different, namely that the next token after the prompt was the model's greedy choice (a DiFR option existed, but only for greedy replies).

We now take whole replies from vLLM, either greedy or sampled from a seed fixed in advance, and prove a bound on their DiFR score, which is weaker than an exact match (Section 3). We previously reported costs of 70 to 95 times vLLM's, at low and high load, respectively; we have since found a faster vLLM setup for high load (pipeline instead of tensor parallelism), against which the high-load figure climbs from 95 to about 170.

3. Native inference vs. proved inference

Our previous release, like much prior work on zero-knowledge proofs of inference [zkLLM, zkGPT], proved only integer-quantized models, whereas models in production typically run in floating point. This difference is part of a broader distinction between native inference, the computation performed by the provider's inference engine (e.g., vLLM) when it generates a reply, and proved inference, the computation that a proof certifies. Ideally, the two would coincide, but they differ both because of floating-point versus integer representations, and because of subtle nondeterminism in GPU arithmetic. Below, we discuss this gap, how it manifests in our proof system variants, and why the resulting guarantees are meaningful.

Nondeterminism in inference

Running the same model twice on the same request can produce slightly different logits. Floating-point addition and multiplication are not associative, so the result of a matrix product depends on the order of operations. This order is not fixed, as it varies with GPU type, number of GPUs, and batch size. The resulting differences are tiny, but they can be amplified by discrete decisions in the model. For example, in a mixture-of-experts (MoE) layer, a difference in the last bit may route a token to a different expert.

A second source of discrepancy is that a server generates a reply one token at a time (decode), whereas a proof is about a single pass over the prompt and its reply (prefill). By default, an engine does not perform the same sequence of operations in the two cases.

Some sources of nondeterminism can be eliminated with enough engineering effort. Recent work reports bit-exact reproducibility with small overhead, provided that the hardware and the composition of each batch are known. However, across the industry, inference is still often nondeterministic. Therefore, in this release, we treat some nondeterminism as inherent to native inference (we use an unmodified vLLM) and accept a small deviation between native and proved inference.

Choosing which computation to prove

Since some deviation is unavoidable, we have some freedom in which computation we prove. The choice comes down to which weights the provider commits to and how the arithmetic on those weights is defined.

In this new release, the two integer variants quantize the weights to 10 bits and 12 bits, respectively, and perform computation over the integers, with scaling and rounding rules that are fixed as part of the quantization. However, quantization can change the behavior of the model. Mild quantization is usually harmless in practice (4-bit models remain trustworthy; 3-bit models do not), but a model can be built to behave well in full precision yet maliciously once quantized, even to 8 bits. At 10 and 12 bits, deviations from native inference on typical responses are mild (see Figure 4). We cannot rule out models tailored to misbehave at these precisions.

Our bf16 variant avoids quantization altogether: the provider commits to the weights exactly as released. While this avoids quantization error, a different subtlety arises. "Floating-point inference" is not a single, well-defined computation, because its result depends on the order of operations and on where intermediate results are rounded, and different engines (and different GPUs) make different choices. We fix a rule: we choose to compute every sum of products exactly (over the reals) and to round the result once to the nearest bf16 number (see Section 7). The result of this rule does not depend on the order of operations, but it is not the rule that a GPU follows, since a GPU rounds after every operation. We consider this acceptable because, as discussed above, native inference will deviate from whichever rule we fix anyway.

Measuring the deviation

Any deviation allowed by a proof system may be exploited by an attacker, so it is important to quantify it. To this end, we let vLLM generate replies in bf16 and then recompute the same tokens with each variant (4-bit, 10-bit, 12-bit, our bf16 rule). At every position, we compare the two next-token distributions and record the largest difference in the probability of any token (the L∞ distance). Unlike top-token agreement, this metric takes the whole distribution into account, and errors cannot average out. We use this metric only to compare variants; a cryptographic proof bounds a related quantity, the DiFR score, which we define below.3

The deviation that we measure has two sources, corresponding to the two discussions above: the nondeterminism of native inference, and our choice of weights and arithmetic. To distinguish them, the figure below shows (in grey) how much vLLM’s output differs when it recomputes its own replies on a second server, which captures the first source alone. The colored lines show our variants, which are affected by both sources.

The two graphs show that the new variants are much closer to native inference than the previous release. Going from 4-bit to 10-bit weights reduces the 99.5th percentile of the deviation from 0.64 to 0.22. The remaining deviation is comparable to the nondeterminism of native inference itself, since vLLM recomputing its own replies on a second server gives 0.19 at the same percentile (on long requests, 0.16 against our 0.19). Additional precision helps little at this point, as the 10-bit, 12-bit, and bf16 variants land in nearly the same place (bf16 ties with 10-bit integers in the tail, and is 9–24% closer to float32 on typical tokens in an earlier test). These results come from a single run on a single model, and some types of text (e.g., code) can fare worse. Moreover, the grey baseline depends on the deployment, as vLLM agrees with itself more closely when a single server performs both steps.

In general, a smaller deviation comes at a higher proving cost. The bf16 variant is a case in point: it is about 4.3 times slower than the fast variant, yet by the metric above it is no closer to native inference in the tail. We nevertheless include it, as a research proof of concept, for two reasons. First, the provider commits to the weights as released, so there is no intermediate quantized model whose faithfulness has to be assessed separately. Second, any proof that matches native inference exactly (see below) will have to operate on floating-point weights and prove floating-point rounding, and the techniques behind this variant do both.

Guarantees of a cryptographic proof

Because of the deviation between native and proved inference, we cannot require a proof to show that the reply equals the output of proved inference token by token. Instead, a proof establishes an upper bound on the DiFR score of the reply, which is an estimate of how far the reply is from the choices of proved inference. Roughly, for each token of the reply, we consider the difference between the logit of the token that proved inference would choose at that position (given the prompt and the reply so far) and the logit of the token that was sent. (For sampled replies, the logits include sampling noise derived from a seed that is fixed in advance.) The score is the sum of these differences over the reply, where each difference is capped at a fixed value. A bound of zero means that the reply is exactly the output of proved inference, whereas a larger bound allows the reply to depart from it accordingly. The provider declares a bound from a public list, the proof shows that the declared bound holds, and the client then compares the average score of a group of replies against an empirically chosen threshold.

A proof confirms that the reply is close to what the committed model would produce under proved inference. However, an attacker could still steer outputs in subtle ways while remaining close to the proved inference. Closing this closeness gap would eliminate an attacker’s ability to manipulate outputs, but is left to future work. Likewise, a proof does not tell a client whether the served model was quantized: in our tests, a 4-bit version of the same model generally passed in English.

Toward exact agreement

The situation would change qualitatively if native inference were deterministic and proved inference matched it bit for bit. An inference proof could then assert equality, which could be checked for tokens or any other value in the computation (e.g., by comparing a hash of the model's internal state [Cankaya 2026, Arun et al. 2025]). This is particularly relevant for outputs that are not tokens, such as the safeguard probes discussed in Section 5, which compute a score from the model's activations. Although the effect of numerical noise on tokens is by now reasonably well understood, its effect on such values is not, and we expect them to be more sensitive. We leave exact agreement to future work.

4. Architecture hiding

The previous version of FlashProve achieved weight hiding: the verifier does not learn any information about the committed weights from a proof. We did not aim to hide the model architecture, which was public. In practice, the architecture of a closed-weight model is almost as closely guarded a secret as the weights themselves, because it reveals valuable information about how the model was developed.4 This information may allow competitors or malicious actors to train models with comparable performance at lower cost than the provider (who had to discover the architecture through costly experiments).

There are further implications for AI security. With layer sizes, attackers can estimate the compute that the provider spends on each token, opening the door to timing-based side-channel methods for weight exfiltration. For these reasons, we’ve extended FlashProve to achieve architecture hiding: proofs are designed to keep the architecture secret.

One approach to architecture hiding would be to prove statements of the form “the prover has committed to a Python program, and that program (when run on the given input) outputs the claimed value.” This would entail proving computations about a “universal circuit” and is roughly the approach followed by zero-knowledge virtual machines (zkVMs). This method has strong hiding properties, since the committed program could be any model (or, indeed, any Python program). However, this would incur substantial costs: since the prover has to support arbitrary programs, it cannot optimize for the computational structure we expect to see in LLMs. Therefore, we aim for a slightly weaker hiding property, hiding the model architecture within a class of possible LLM architectures.

The initial setup fixes a class of architectures. The prover can then make a hiding commitment to a model chosen within this class. The class is described by the types of layers that a model may contain (e.g., attention, feed-forward, mixture of experts, and state-space) and by upper bounds on the number of layers, their width, and the number of attention heads and experts.

The commitment and proofs hide the model's layers and sizes. Someone who sees only the commitment and the proofs should not be able to tell which model of the class produced them. We provide formal proofs only for the protocol (the GPU code remains unproven); these proofs do not cover the replies themselves, their scores, safeguard results or timing, which can still be used to identify the model.

How we achieve architecture hiding

The architecture class is specified via FlashCard, a Python-inspired domain-specific language (DSL) that mimics standard ML libraries. FlashCard lets users build larger models from a set of supported blocks. It supports transformer models built like Llama 4 Maverick, where every layer consists of attention followed by a feed-forward block or a mixture of experts. It also supports hybrids built like NVIDIA's Nemotron 3 Super, where some layers use a state-space (Mamba) layer instead of attention and the experts work in a lower dimension ("latent" experts).

FlashCard allows defining a class of models, that is, a set of models with different architecture choices. The provider can commit to any model in the class, and the proof does not reveal which architecture was chosen. The class is flexible enough to be exponentially large, supporting many private choices of the model architecture.

For concreteness, we describe a class containing multiple models, similar to Llama 4 Maverick and Nemotron 3 Super. The class contains 2¹⁰⁸ members, including these two models.

model LlamaLike { ... private d_model <= 5632 private heads <= 512 private kv_heads <= 32 private d_ff <= 32768 private experts <= 256 private d_expert <= 8192 private depth <= 48 attn = Attention(heads = heads, kv_heads = kv_heads, head_dim = 128, ...) mlp = MLP(hidden = d_ff, ...) half = MLP(hidden = d_expert, ...) moe = MoE(experts = experts, top_k = 1, ..., expert = half, shared = half) layers = depth * [[attn, mlp | moe]] } model NemotronLike { ... } model Class = LlamaLike | NemotronLike

In this example, the LlamaLike block defines a model architecture class, and each line that starts with private declares a model parameter that stays hidden. The layers line combines multiple blocks of the specified sizes: the model has depth layers, each of which is attn followed by either mlp or moe (each with its own parametrization).

NemotronLike defines a second model architecture, and the last line describes a larger Class that is the union of the two architecture classes. The proofs therefore hide the model’s size, the blocks its layers use, and its kind.

FlashCard contains only the blocks that our prover supports. Users can narrow the class by choosing smaller upper bounds or fewer alternatives, but they cannot introduce a new type of block. A FlashCard DSL program with nothing private describes a single public architecture (which is trivially architecture-hiding within that class, and still weight-hiding).

Technique

To prove statements about a class instead of a single architecture, we rely on an idea that FlashProve already used to hide which expert in the MoE layer attends to a token. The prover commits to the choice of expert as a vector of zeros and ones, and the verifier checks the chosen expert's computation as a sum over all experts, weighted by the entries of this vector.

We now treat the whole architecture in this way. Together with the weights, the provider commits to binary vectors that describe the chosen model. The provider proves once (in the commit phase) that these vectors describe a model of the class. The verifier then checks the computation as if the model had the maximum number of layers and every layer contained all the allowed types at their maximum size, with each of these parts multiplied by its entry in the committed vectors. The parts that the provider's model does not have are multiplied by zero, so they do not change the output, as if the model were padded with zeros.

Cost

The performance impact of architecture hiding is modest. On Llama 4 Maverick, the prover handles about 21% fewer tokens per second when the architecture is hidden than when it is public, and a proof of about the same size covers about 16% fewer requests. The comparison is not exact, because the runs with a hidden architecture also used a more precise integer version of the model. Nemotron 3 Super is proved at about 80% of Maverick's speed per GPU.

5. Proof of safeguards

As models become more capable, the potential for misuse grows. One way to prevent misuse is by running safeguards, such as Llama Guard [IUCR23] and Constitutional Classifiers [STMW25], which flag harmful exchanges by reading prompts and responses. However, only the provider can check that a safeguard ran as claimed, and disclosing how the safeguard works makes it easier to evade. Yet it would be valuable to certify that safeguards were enforced when generating responses. For example, a government may want assurance that the model provider applied a certain safeguard; a lab whose model is served on someone else's hardware may want the same assurance from its host.

This calls for proofs that show safeguards ran, without revealing their contents. Efficient proofs of inference already contain most of what we need to support this capability, and FlashCard lets us place constraints, such as safeguards, on the computation. When the provider commits to the weights, it also commits to the safeguard and fixes in advance which of its results will be revealed. The proof then shows that the committed safeguard produced the revealed results when evaluated on the committed model's run over a given prompt and response.

We support two types of safeguards: probes, which apply a linear function to the model's activations [AB16, CWWP26, KEWC26] and LLM-based safeguards, which ask a model whether the exchange is harmful [IUCR23, PHHP23]. The safeguards in the repository are placeholders that demonstrate this mechanism. A proof confirms that the committed safeguard ran, but not how effective it is.

Proving that safeguards were applied is increasingly feasible, whether with zero-knowledge proofs or with a lighter form of attestation. Such proofs also raise questions that we have only touched on here, including:

Who should be able to see a safeguard's results?

Does every request need a proof, or is a sample enough?

How can others trust a hidden safeguard (e.g., by proving how it was trained)?

These questions deserve a fuller treatment than this post can give them, and we would be glad to see others work on them.

6. Techniques for a more efficient protocol

The efficiency improvements (in prover tokens/sec and in verifier time) described in Section 2 are due in large part to improvements in the underlying cryptographic protocol. As in the prior release of FlashProve, we follow the standard paradigm of constructing an interactive oracle proof (IOP) for inference computation. We use the sumcheck protocol [LFKN92] to turn the correctness of a computation trace of inference (the record of the forward pass) into linear claims on polynomials, and we use a proximity test with linear constraints [CFW26] to check these claims.

Compared to the previous release, we change several aspects of how we apply this paradigm: (1) we write the computation trace in bits; (2) for most bits of the trace, which are determined by other values, the prover commits only to short checksums; and (3) we rely on preprocessing to save online verification time. We discuss each below.

(1) Replacing lookups with a longer trace of bits. In both versions of FlashProve, the trace of the forward pass is a sequence of entries, each of which is a single element of a finite field. In the previous version, an entry held an integer value of the computation (the value after a matrix product, a rounding, or a nonlinearity), and all bits were stored together in a shared field element. In the new version, an entry holds a single bit of such a value, so it is the field element 0 or 1. An integer value also consists of bits, but each bit is now an individual field element.

The sumcheck protocol handles constraints that are low-degree polynomials in the entries of the trace. The previous version of FlashProve had integers as the entries of the trace. Over integers, nonlinearities like SiLU are reduced to high-degree polynomial approximations, which makes them less efficient to prove natively using sumcheck, and they were instead handled by lookups. In this version, the bits allow us to express such nonlinearities as much lower-degree polynomial approximations, improving efficiency.

The tradeoff is that the trace has many more entries, with one field element for each bit rather than one for each integer value. We would be worse off if the prover committed to every entry of the trace as a field element (as is typical, and as the previous version did). However, most bits of our trace (about 93% in the variant with 10-bit integer weights) are determined by the weights and by the remaining bits of the trace, in the way that the binary digits of a number are determined by the number. This allows the prover to commit to them at a much lower cost, as we explain next.

(2) Encoding less via checksums. In the previous version of FlashProve, the provider committed to the trace by encoding it over a large finite field with a Reed–Solomon code (and hashing the encoding) to pin it down before the verifier's challenges. This new release builds on the observation that encoding all of the trace is redundant, because most of its bits (binary digits of intermediate values, remainders of roundings, flags of comparisons) have a single valid value once the weights and the remaining bits are fixed. For bits that are determined in this way, the prover commits only to a short linear checksum, inspired by the batch verification protocol for unique witnesses in [RRR16]. The remaining bits, which include the output of every layer, are still encoded with a Reed–Solomon code, over a binary field in which a single element holds many bits. However, the constraints are equations between integers that we check modulo a large prime, so the prover also proves that the bits in this encoding are the bits that appear in the constraints.

More specifically, we arrange the bits that are committed to by a checksum in a matrix X, with a column for each small group of values and a row for each of their bits, so that the model’s constraints on these bits can be checked column by column. Instead of encoding X, the prover computes a checksum of each row and encodes only the checksums Y = XA, where A is a fixed, sparse, randomly generated integer matrix. The checksum of a row is much shorter than the row, and since X holds only bits, the prover computes it with integer additions and no field arithmetic. The sumchecks then reduce the constraints on X to claims on a single linear combination u of its rows, with coefficients given by the verifier's challenges, and the prover sends a Reed–Solomon encoding of u. There is no encoding of X to compare u with, so the verifier checks u in two other ways.

The first check uses the checksums. Taking checksums is a linear operation, so the checksum of u, namely uA, has to equal the same combination of the rows of Y.

The second check uses a random sample of the columns of X. The verifier picks a small fraction of the columns, and the prover encodes these columns in the same way as the remaining bits. The prover then proves that the sampled columns satisfy the constraints of the model, and that they are consistent with u (that is, the same combination of a column’s entries gives the entry of u in that column).

Surprisingly, these two checks suffice. The checksums are much shorter than X, so many different matrices have the same checksums. However, we generate A so that any two such matrices differ in many columns. Consequently, if the prover's matrix differs from the valid matrix in only a few columns, the checksums determine it, and the prover is as committed to it as it would be by an encoding of X. If it differs in many columns, then with high probability the sample contains one of them. For such a column the prover has no answer that passes the second check: the bits that it used do not satisfy the constraints, since each column has a single valid value, and the valid bits are not consistent with u.

(3) Faster verification from holography. In the previous version of FlashProve, the verifier had to go over a public description of the computation being proved (the layers of the model and their sizes) for every proof. In the new version, this description also includes the checksum matrix described above, which is quite large. To make the verifier efficient, we add a preprocessing step, a standard technique known as holography [BFLS91, S19, CHMMVW20, COS20, CY24]. In this setting, an algorithm called an indexer goes over the description once and outputs a short verification key, and from then on the verifier works with the key alone.5 In each proof the prover then does the work that the verifier used to do on the description and shows, with a few additional sumchecks, that it was done correctly relative to the key. Since the sample is a fixed fraction of the columns, the verifier's running time still grows linearly with the size of the trace. The indexer is independent of the secrets (such as the weights), so a client can run it once on its own, in hours on a CPU server, and use the same generated key for all future verifications.

7. Techniques for floating-point computations

As discussed in Section 2, this new release includes, as a research proof of concept, a variant that works directly with the released weights in bf16, with no quantization. Recall from Section 3 that, for this variant, we chose a computation in which the order of operations does not matter: we round (to the nearest bf16 number) at a few fixed points in each layer (e.g., the output of attention), and between these points we compute sums and products over the real numbers.

Since we do not round along the way, the numbers in this computation can have many more bits than those in the integer variants. For example, a product of two bf16 numbers can be as small as 2⁻²⁶⁶ and almost as large as 2²⁵⁶, so a sum of such products may need all the binary digits between these two extremes, which is more than 500 bits. With numbers of this size, two parts of the protocol that we use in the integer variants (Section 6) become too expensive: (1) the prime modulo which we check the equations of the computation, because it has to be larger than the numbers in these equations; and (2) the proof of each rounding, because the prover commits to every bit of its remainder. We change both, as explained next.

(1) A random second prime. We check the equations between the values of the computation modulo a prime. For the integer variants, we picked a prime large enough that values do not wrap around, so an equation that holds modulo the prime also holds over the integers. The values of the bf16 computation become integers when we multiply them by a suitable power of two, but a prime larger than these integers would need more than 500 bits and would make the prover's arithmetic much slower. With the prime of the integer variants, these integers wrap around, and a dishonest prover, who knows this prime in advance, could commit to values that satisfy an equation modulo the prime but not over the integers. Therefore we check the equations that involve these large integers modulo a second prime of similar size, which the verifier samples at random only after the prover has committed to the values [CH24, GWHD25]. If an equation does not hold over the integers, its two sides differ by a nonzero integer, which is fixed by the committed values before the second prime is sampled. The equation still holds modulo the second prime only if this prime divides the integer, and since few primes of this size do, this happens with very small probability.

(2) Batching remainders. In the integer variants, the prover commits to the bits of the remainder of every rounding, but in the bf16 computation, a remainder would have hundreds of bits. However, to prove a rounding, we do not need to know its remainder exactly, only that it lies in a known interval. It suffices for the prover to commit to its leading bits and their position. A dishonest prover could then commit to other bits, so we also have to prove that the uncommitted part of the remainder is smaller than the committed part. For a single rounding, this does not help because the uncommitted part is itself hundreds of bits long, and the prover would again have to commit to hundreds of bits to bound it. However, we do not have to bound these parts one by one: a bound on the sum of their squares, over a few thousand roundings, is also a bound on each of them. For this one bound, the prover commits to a single number of hundreds of bits for all of these roundings together, rather than one for each.

8. Trusting Claude’s work

FlashProve’s protocol and implementation were largely designed and written by Claude under human direction; the protocol's structure and many of its ideas come from Alessandro Chiesa, Giacomo Fenzi, and Guy Weissenberg. Our confidence is based on formal verification and testing. AI agents ran the tests and code audits below, and there has been no independent security audit.

Soundness. In the random oracle model, Lean proves that if a proof is accepted, the stated score and safeguard results are true for the committed weights. We used Aeneas to translate the core of the Rust verifier into Lean and prove that it accepts only what the Lean verifier accepts. These guarantees hold only for verifier programs produced by our trusted Lean generator, which clients can rerun or take from our published list.

Completeness. Lean proves that an idealized prover, written in Lean, gets valid requests accepted (except in long-context bf16, where it can refuse a batch and fall back to a slower method). The GPU prover is tested, but not proved.

Zero knowledge. The Lean proofs apply to the prover’s protocol, rather than code, and prove that the idealized protocol reveals nothing about the weights, beyond information you can gain from the replies themselves. We did test that the GPU code does hide the weights, and we found no clear leaks. These tests cannot rule out very small leaks; in one of 15 checks at 128k tokens, a classifier told two models' proofs apart slightly better than chance, most likely by luck.

In this new release, the headline theorems are in terms of a DiFR score instead of exact token outputs. Moreover, since we prove completeness, soundness, and zero knowledge for multiple protocol variants, we modified abstractions in the Lean statements to avoid duplicated work.

The biggest trust gap in any formal verification guarantee is ensuring that the formal statements express what we want them to, which ultimately requires a careful human audit. We provide an audit tool to help (download and open in a browser).

Protecting against adversarially written protocols. Even with formally verified guarantees, there can be subtle cryptographic pitfalls. Since the model is under substantial optimization pressure, the specification has to avoid “reward hacks”: loopholes that allow the model to write extremely fast code that satisfies the security properties but does not solve the intended problem. These are less likely to arise in human-written cryptography.

One such risk, which we did not consider in our previous release, is that our specification requires a Lean proof that the protocol is secure in the random oracle model (ROM). Replacing a random oracle with a concrete hash function can lead to an insecure protocol, specifically through the Fiat–Shamir compilation step [Bar01, GK03, CGH04, BBHMR19, BHK26, KRS25, Fen26]. Known examples of such insecurities occur in contrived protocols, or “natural” protocols invoked on specially chosen inputs that appear difficult to obfuscate. These problems are not expected to arise in open-source, human-designed systems. Establishing useful conditions that provably avoid such problems remains an active research direction; see, for example, [KRS25] and the references therein.

In principle, a coding agent may find a way to write a very fast protocol that satisfies the Lean ROM-based security properties and the completeness software tests, but whose verifier does not have real-world soundness. Because our verifier is open source, we can audit the code6 to gain some assurance that there is no such break. Without this auditability (in particular, for closed-source verifiers), AI-generated cryptographic protocols should not be trusted based only on Lean ROM-based security.

9. Limitations and open problems

FlashProve is a research prototype. A proof shows only that a reply is close to the committed model's, which leaves an attacker room to steer outputs (Section 3). The GPU prover's hiding is tested but not Lean-proven, replies and timing can still identify a model, and FlashCard covers only the blocks our prover supports (Section 4). The protocol, Lean statements, and code have not had an independent security audit, and conditions under which Fiat–Shamir is provably safe remain an active research direction (Section 8).

Beyond these limitations, much of what would make provable inference most useful remains to be built. We would be glad to see others work on these directions.

Closing the gap to native inference. Exact agreement would need deterministic inference and proofs that match it bit for bit. In the meantime, better estimators than DiFR could narrow the gap.

Proofs of evaluation. Today, a reported evaluation score is typically taken on trust. Instead, one could hope to use proofs of inference to show that the committed model achieved the reported score on a committed dataset. This would tie the model that was evaluated to the one being served. Extending zero knowledge to hide even the prompt would enable keeping the dataset secret.

Auditor tooling in zero knowledge. Two parties that do not trust each other can agree on an AI auditor that reads private data and reveals only its answers to agreed-upon questions. An earlier proposal relies on trusted hardware to ensure that the auditor answers correctly. Proving the auditor's run in zero knowledge could reduce that reliance while still hiding the model. Doing so in practical settings would require proving an agent's tool calls as well as its model's replies.

Provable training. A commitment fixes which weights were used, but says nothing about where they came from. Proving how a model or a safeguard was trained, and on what data, would give others a reason to trust one that they cannot see. Safeguards such as probes are small, and may be the practical place to start.

Proving what did not run. Proofs of inference help show what a server ran, but they do not make claims about what did not run, such as undeclared training. Proofs of useful work [BRSV17], recently for matrix multiplication [KSW25], could allow a provider to show that it expended a certain amount of compute on a useful task. Combined with methods like memory accounting, a provider could convince an auditor that it used up nearly all of its compute and memory, leaving few resources for anything else.

More immediately, a valuable direction is building production systems for provable inference. FlashProve remains a research prototype, and deployment requires making decisions about how the model commitment is published, which requests are proved, which hardware runs the prover, and how and when clients check proofs.

### [December 17, 2026](https://docs.taegis.secureworks.com/release/notes/#3932-december-17-2026)
2026-12-17 · Secureworks Taegis Release Notes · Secureworks
Evidence: first-party · 3 sources · full text

> 22 (October 1, 2026)🔗 Features AI Expression Assistant: The new AI Expression Assistant, which helps you create CEL expressions from natural language descriptions in supported...

Release Notes for XDR🔗

3.9.27 (November 5, 2026)🔗

Features

Cases Closed Status Reason: You can now see the optional Close Reason entered when a case was closed by hovering over the Info icon next to the status in the Cases table and case details.

IDR NHI Details Activity Log: For IDR customers, non-human identity (NHI) details pages now have an Activity Log section that shows authentication and cloud audit events related to the identity.

Threat Intel Explorer Indicators: For users opted into Preview mode, Threat Intelligence Explorer now has an Indicators tab that lists indicators of compromise (IOC) provided by the CTU.

Fixes

Cases Name Filter: Fixed an issue where the Name filter did not return cases with Windows paths in their titles.

Copy Link in Safari: Fixed an issue where Copy Link options throughout XDR did not copy links to the clipboard in Safari.

Docs

Sophos AI Defense: Instructions for signing up for a free trial of the new Sophos AI Defense (AID) feature are now available.

3.9.26 (October 29, 2026)🔗

Features

IDR Integration Health Status and Reason: For IDR customers, each integration now reports a health status. When an integration is not healthy, IDR shows the reasons why and the action you can take to fix it, so you can resolve most issues without contacting Support.

Fixes

Add Evidence to Case: Fixed an issue where incorrect modal placement prevented users from adding evidence to an existing case.

Docs

Business Email Compromise: The documentation has been updated with comprehensive detector information.

3.9.25 (October 22, 2026)🔗

Features

Identity Updates: The following updates have been made to IDR:

Device details pages have been redesigned and now show the device summary in one tab and findings associated with the device in another.

Group details pages have been redesigned and now show a section with tabs for users, groups, NHIs, and devices that are members of the group in the Summary tab.

Entity details pages now show a Fingerprint icon and risk score for entities enriched with identity data from IDR.

MFA Temporary Code: We have removed the option to send a temporary code to your email instead of entering a code from your enrolled authenticator app during the login process.

Live Endpoint Search: Live Endpoint Search in XDR is now generally available.

Fixes

Login Page in Microsoft Edge: Fixed an issue that could prevent the XDR login page from loading in Microsoft Edge.

Endpoint Response Actions: Some endpoint response actions were unavailable on endpoint details pages even when those actions were available for the host elsewhere in XDR. This has been fixed.

Multiple Case Attachments: Fixed an issue where uploading multiple file attachments to a case resulted in an error and duplicate attachments.

Related Process Data: The Related Process Data section in some Sophos Endpoint file modification event details could display an error and fail to load data. This has been fixed.

Cases Table Pinned Columns: Fixed an issue where pinned columns in the Cases table did not persist when the page was refreshed.

Docs

Veeam Backup & Replication: Guidance on integrating Veeam Backup & Replication data into Secureworks® Taegis™ XDR is now available.

3.9.24 (October 15, 2026)🔗

Fixes

Taegis XDR User Admin Summary: We have fixed an issue that stopped users from creating this report.

Docs

Cisco Umbrella Integration Guide: The instructions to integrate Cisco Umbrella via customer-managed S3 bucket have been corrected.

3.9.23 (October 8, 2026)🔗

Features

Full Screen Search Results: You can now click Full Screen above Data Lake Search results to see them in a larger view.

Process Trees Related Events: All users can now view events related to a process node in the Process Tree view.

Live Endpoint Search: Users opted into Preview mode can now use Live Endpoint Search natively in XDR to query their devices with the Sophos Agent.

Fixes

Identity Overview: The dashboard was showing findings for disabled posture checks. This has been fixed.

Docs

Non-Human Identity Details: Documentation of non-human identity details in Taegis™ IDR is now available and includes background information about Microsoft Entra Agent ID objects.

3.9.22 (October 1, 2026)🔗

Features

AI Expression Assistant: The new AI Expression Assistant, which helps you create CEL expressions from natural language descriptions in supported XDR workflows, is now generally available.

Inventory Information Event Schema: A new Inventory Information event schema reports device inventory data that's either logged or proactively collected.

Process Trees Related Events: Users opted into Preview mode can now view events related to a process node in the Process Tree view.

Fixes

Data Retention: Organization data retention wasn’t appearing on the Subscriptions page as expected. This has been fixed.

3.9.21 (September 24, 2026)🔗

Features

AI Expression Assistant: Users opted in to Preview mode can now use the AI Expression Assistant to create CEL expressions from natural language descriptions in supported XDR workflows.

Fixes

No Data in Case Response Widget: For some tenants, the Case Response widget on the Security Posture Dashboard was not loading data. This has been fixed.

3.9.20 (September 17, 2026)🔗

Features

Identity Overview MFA Coverage Widget: The MFA Coverage widget now excludes on-premises Active Directory identities, which don't support native MFA.

Fixes

IDR Setup: After granting consent in Microsoft Entra during the IDR setup workflow, users were not redirected back to the setup wizard in XDR. This has been fixed.

Docs

Supported CEL Macros: All supported CEL macros are now documented.

Identity Response Actions: Guidance for configuring on-premises automations and response actions is now available.

3.9.19 (September 10, 2026)🔗

Features

Rubrik Integration: You can now configure a Rubrik integration.

Fixes

Custom Widgets: Some users were prevented from creating custom widgets when a query matched multiple event data types. This has been fixed.

Taegis MDR Dashboard: Some mean time analytics on the Taegis MDR Dashboard were missing data for certain months. This has been fixed.

3.9.18 (September 3, 2026)🔗

Features

Identity Manually-Added Domains: For IDR subscribers, credential leak monitoring now supports manual domain management and DNS TXT verification, allowing administrators to add, verify, monitor, and remove domains individually.

Identity Authentication Locations: For IDR subscribers, we've added a search bar and IP address pivot search to the Authentication Locations section of the Identity Details Activity Log tab.

Forensic Information Event Schema: A new Forensic Information event schema returns forensic information that's been pulled, queried, or discovered on a device, including Windows services and startup items.

Fixes

Case Details: Case details now render correctly on mobile devices.

3.9.17 (August 27, 2026)🔗

Fixes

Attach Files to Cases: You can attach multiple files at once to cases again.

IDR Response Actions: Some users experienced a duplicate provider error when configuring Entra ID Response Actions in IDR. This has been fixed.

Docs

Detection Suppression Rules: New documentation explains how detection suppression works.

Cases API Guides: The Investigations v2 API is now deprecated. Use the new Cases GraphQL API instead.

3.9.16 (August 20, 2026)🔗

Features

Taegis™ IDR Identity Overview: The Identity Overview page has been redesigned and enhanced with new widgets that show an organization-level view of identity risk.

Taegis™ IDR Posture Check Preferences: The Posture Check Preferences tab has been redesigned with a table view and additional filters to find specific posture checks.

Fixes

Completed Reports: Fixed an issue where the Completed Reports tab showed only the first 100 reports. You can now view all available completed reports.

Custom Connector Publishing: Fixed an issue where the Custom Connector publishing panel could close before it reported a save failure.

3.9.15 (August 13, 2026)🔗

Features

Process Search Enhancement: You can now use the IN operator to search for specific processes in Lineage and Process Tree views.

Patch State Information Event Schema: A new Patch State Information event schema reports the installation of an OS patch to a device and any associated knowledge base articles.

API Credential Role: You can now specify the user role permissions applied to API credentials you add in Manage API Credentials. Previously the role defaulted to Tenant Analyst.

Fixes

Query Builder Export: The Export All as CSV action in Query Builder event search results was not generating an export. This has been fixed.

3.9.14 (August 6, 2026)🔗

Features

Enhanced Cases Experience: The following enhancements to review, manage, and respond to cases are now generally available:

A new case summary view

New case details header

New Response tab

Both manual and automatic case templates

Identity On-Premise Active Directory: On-Premise Active Directory is now a supported Identity Provider for IDR, in addition to Microsoft Entra. On-Premise AD allows you to deploy the Sophos ITDR sensor to extend identity security monitoring to your on-premise AD environment.

Fixes

Cisco Duo Federal: Sophos XDR now accepts Cisco Duo Federal API hostnames (for example, api-abc12345.duofederal.com) in addition to standard Cisco Duo hostnames.

3.9.13 (July 30, 2026)🔗

Features

Event Lineage Process Trees: The process tree view of an event lineage is now available to all users.

Enhanced Cases Experience: For users opted in to Preview mode, the following enhancements make it faster to review, manage, and respond to cases:

Case Summary View: When you click a case on the Cases page, a slide-out shows a new summary view of the case's key information, including the case header, Case Summary, Key Findings, Timeline, and Comments. This lets you triage and review a case without losing your place.

Case Details Page: Case details pages have been redesigned with a new header of key attributes across the top of the page, and reorganized Case Summary, Key Findings, and Case Details sections on the Overview tab.

Response Tab: A new Response tab on case details pages give you a centralized place to see and perform configured response actions on the entities associated with the case.

Case Templates: Case templates now support both manual and automatic cases and can now be found at Cases > Templates.

Docs

Microsoft Defender XDR Integration Guide: A new section for updating a migrated integration has been added to the guide, along with additional details throughout. The legacy Defender guides have been removed.

Azure Data Collector: Information about the updated ARM template has been added to the configuration notes.

3.9.12 (July 23, 2026)🔗

Features

Process Trees: Users opted into Preview mode can now view a process lineage as a process tree. The process tree is a top-down view of the process lineage for users who want a rapid visualization of the parent process, as well as all its children and siblings.

Copy Advanced Searches: You can now copy an Advanced Search query to your clipboard from the AI Search and the Query Editor by clicking the Copy icon .

Identity Updates: Many updates have been made to IDR and the Identity docs, including:

Identities now include an Identity Risk Score, which indicates the overall level of risk associated with each identity.

The Identity Details Activity Log tab has been redesigned.

New Identity FAQs have been added.

Fixes

Detections table: The Detections table was occasionally timing out during loading. This has been fixed.

Top Risky Users: The Top Risky Users widget wasn’t loading data fully. This has been fixed.

3.9.11 (July 16, 2026)🔗

Features

Playbook Execution Outcome Details: You can now hover over the Outcome in playbook execution tables throughout XDR to see a tooltip with details.

AWS Data Collector: The CloudFormation template used for configuring AWS data collectors has been simplified. For information on migrating to the new template, see Legacy Template Notes.

IDR App Permissions: For IDR customers, application details pages now include tables of application and delegated permissions.

Claroty xDome Integration: Taegis™ XDR for OT customers can now configure a Claroty xDome integration.

Fixes

Taegis XDR Trends Report: Fixed an issue where the Data Usage by Billing Cycle section was missing from Taegis XDR Trends Reports.

Identity Finding Details: Identity finding details now load without error.

Docs

Automation Connector Credentials: Documentation that explains how connector credentials are stored, protected, accessed, and retired is now available.

Integration Event Time and Time Zone Handling: This new document explains how the platform determines an event's time from integration logs, how included or excluded time zones affect that value, and what to do when event timestamps look incorrect.

Power BI for XDR: The Power BI template has been updated with fixes and improvements.

3.9.10 (July 9, 2026)🔗

Fixes

Resolved Detections: The Detections table now has live refresh, so you don't have to manually refresh the page after resolving detections.

3.9.9 (July 2, 2026)🔗

Features

Escalation Policy Robocall Details: Robocall notifications made for case-related notification rules now include the case type, priority, and title to help you decide whether you need to take immediate action.

Nozomi Vantage Integration: Taegis™ XDR for OT customers can now configure a Nozomi Vantage integration.

3.9.8 (June 25, 2026)🔗

Features

Search a Lineage: The event lineage search, which allows searching across the entire lineage tree and supporting data objects, is now generally available.

Fixes

Identity Failed Logins: The Failed Logins card on an identity's Activity Log tab wasn't returning accurate activity. This has been fixed.

3.9.7 (June 18, 2026)🔗

Features

Identity Findings: IDR findings are now available as detections. By default, critical- and high-risk findings will automatically generate cases assigned to your organization. For more details, see Findings and Cases.

Playbook Execution Outcome: A new Outcome column is available to add to playbook execution tables throughout XDR.

Fixes

Data Source Details Alignment: The content within data source details now aligns correctly.

Docs

Azure Data Collector OS Disk Migration: Guidance is now available for migrating an Azure data collector OS disk from Standard HDD to Standard SSD.

Detection Operation Aliases: Documentation for using detection operation aliases in the Detections API is now available.

3.9.6 (June 11, 2026)🔗

Features

Search a Lineage: Users opted into Preview mode can now search an event lineage across the entire lineage tree and supporting data objects.

Identity Updates: For IDR customers, several updates have been made to the Identity area, including:

Top Sign-in Locations: A new section on the Identity Details page called Top Sign-in Locations maps the user’s top sign-in locations, including counts and breakdowns by public and private IP activity.

Findings Filter: A new filter, Last Modified, is now available on the Identity Findings table.

Configured Integrations: In Identity Settings, the former Cloud API Integrations table is now called Configured Integrations.

Docs

New Schemas: Identity Findings and Software Inventory Information events are now referenced in the Schemas table.

GCP Key Rotation: Steps to rotate your Google Cloud Platform JSON keys have been added.

3.9.5.1 (June 8, 2026)🔗

Docs

Taegis IP Address Ranges: The following guides have been updated with the new XDR IP address ranges used to make inbound connections to your network for the integrations, which should be added to your allow lists. If you previously allowed older IP addresses for these integrations, we recommend removing them after 30 days from this date, unless informed otherwise.

Abnormal Inbound Email Security

Microsoft Azure Event Hubs

Mimecast API 2.0

Okta

3.9.5 (June 4, 2026)🔗

Features

Microsoft Defender XDR Integration: The new Microsoft Defender XDR integration that replaces the legacy Microsoft Defender for Endpoint integration is now available. Customers with the legacy integration will be automatically migrated to the new version with no action required.

Saved Query Categories: You can now add a new saved query category when saving a search in Data Lake Search. You can still add new categories on the Saved Queries page.

3.9.4 (May 28, 2026)🔗

Features

BYOTI Detections: Bring Your Own Threat Intelligence (BYOTI) detection titles now omit schema references to improve accuracy for grouped detections, with Netflow-based detections remaining unchanged.

Docs

HTTP Ingest API: Get Started with the HTTP Ingest API is a new document that defines the request and response semantics of the HTTP Ingest endpoint and provides guidance for building reliable senders against it.

3.9.3 (May 21, 2026)🔗

Features

Delinea Secret Server: You can now integrate Delinea Secret Server audit and security events into Secureworks® Taegis™ XDR.

Fixes

HA Data Collector Host Proxy: The Host Proxy was shown twice on HA Data Collector details pages. This has been fixed.

Docs

Microsoft Graph Security API Alerts: The Microsoft Graph Security API v1 (legacy) and Microsoft Graph Security API Alerts v2 integration guides have been updated to account for Microsoft's deprecation of the v1 API. A new Microsoft Graph Security API Alerts v2 Troubleshooting doc is also now available.

Custom Parser Updates: Custom Parser Syntax has been updated with additional details on LENGTH(), VALIDATE_ALL_JSONPATHS_EXIST(), and indexing. Details on GeoSummary support have been added to Auth Schema, Netflow Schema, and Types Schema.

Sub-processors: The Sub-processors used for Sophos products and services can now be found on the Sophos website.

3.9.2 (May 14, 2026)🔗

Docs

Microsoft Integration Guides: Several Microsoft integration guides were updated recently with instructions on creating Azure applications for ingesting logs. These include Microsoft Azure Activity Logs, Microsoft Entra Risk Detection, and Microsoft Graph Security API Alerts v2.

3.9.1 (May 7, 2026)🔗

Features

Agent Trends Report: The agent counts in the Agent Trends Report now include only agents that send telemetry each day. Agents drop from the count when they stop reporting after one day rather than after 30 days, as was previously the case.

3.9.0.1 (May 1, 2026)🔗

Features

Sophos AI Assistant: The Sophos AI assistant, a generative AI tool that helps you investigate security issues using natural-language prompts, is now generally available.

3.9 (April 30, 2026)🔗

Features

Updates to Cases: The following updates to cases are now generally available:

AI Case Summary: A new AI-generated summary provides a natural language overview of the case based on available case data. For details, see Case Summary.

Case Risk Score: The case risk score provides a visual indicator of case severity, helping you quickly prioritize your investigative work. For details, see Case Risk Score.

Bulk Close Cases: Close multiple cases at once to streamline case management. For details, see Close Multiple Cases.

New Chat Experience: The improved Taegis chat experience is now generally available. For more information, see Taegis Chat.

Fixes

Identity Insights: The Insights tab is loading again as expected.

Saved Queries Filters: The Search Activity filter on the Saved Searches table works consistently again.

Edit Custom Role: The timestamp of a custom role’s last modification now displays the correct date and time.

Command-Line Display: Extra-long command-line prompts on a process event details page are now displayed in a scrollable box instead of being truncated.

Docs

NDR Release Notes: Release notes for NDR are now available.

3.8.25 (April 23, 2026)🔗

Features

Sophos AI Assistant: Tenant Admins opted in to Preview mode can now use the Sophos AI assistant, a generative AI tool that helps you investigate security issues using natural-language prompts.

Updates to Cases: The following updates are now available to users opted in to Preview mode:

AI Case Summary: A new AI-generated summary provides a natural language overview of the case based on available case data. For details, see Case Summary.

Case Risk Score: The case risk score provides a visual indicator of case severity, helping you quickly prioritize your investigative work. For details, see Case Risk Score.

Bulk Close Cases: Close multiple cases at once to streamline case management. For details, see Close Multiple Cases.

Fixes

Missing Packet Capture: Events with packet captures were not showing the data in event details. This has been fixed.

Docs

Infoblox Integration Guide: The Infoblox Integration Guide has updated instructions for ingesting Infoblox BloxOne Threat Defense Data Connector logs.

3.8.24 (April 16, 2026)🔗

Features

New Data Lake Search Experience: Data Lake Search, the new powerful interface for querying detections and events across your tenant, is now generally available. For details on improvements and migration, see Migration from Advanced Search to Data Lake Search.

Fixes

Searching Email Events: Pivot searches weren’t returning results for email addresses contained in @raw data. This has been fixed.

Docs

GCP Shared VPC: The GCP Data Collector documentation has been updated with information about deploying a GCP Shared VPC.

3.8.23 (April 9, 2026)🔗

Features

New Data Lake Search Experience: Users opted into Preview mode can now use Data Lake Search, the new powerful interface for querying detections and events across your tenant. The planned migration date from the current Advanced Search experience to Data Lake Search is April 16, 2026. For details on improvements and migration, see Migration from Advanced Search to Data Lake Search.

3.8.22 (April 2, 2026)🔗

Features

IDR Group Details Enhanced: For IDR customers, Group details pages now show other groups and applications associated with the group.

Fixes

Detection Bulk Actions: Detections could not be closed or added to a case in bulk when selecting all detections from the results of a pivot search. This has been fixed.

3.8.21 (March 26, 2026)🔗

Features

Filter IDR Findings by VIP: For IDR customers, a new identity attribute, Is VIP, is now available as a filter on the Directory and Dark Web Intelligence tables.

New Chat Experience: Users opted into Preview mode can now use our new chat experience, which lets you track conversations across multiple issues while retaining the same core chat functionality.

Docs

XDR Advanced Detectors: New documentation is now available for Advanced Detectors, which are purpose-built detectors that identify sophisticated threats and high-risk exposures across your environment using behavioral analysis, statistical modeling, and evidence correlation.

Office 365 and Azure Data Availability: Our Office 365 and Azure Data Availability document has been updated with more extensive information about how XDR polls Microsoft APIs, which timestamp drives collection versus event time in the product, and when a gap between event time and ingest time is expected.

3.8.20 (March 19, 2026)🔗

Fixes

Custom Role Permission: Fixed an issue where a custom role with a Cloud API Integration permission did not allow the user to see the Cloud API page.

Playbook Configuration Activities: Fixed an issue where a connection set could not be removed when configuring a playbook template's activities.

3.8.19 (March 12, 2026)🔗

Features

IDR VIP Monitoring: VIP Monitoring has left Preview mode and is now generally available to all IDR customers.

Docs

Google Cloud Platform (GCP) Data Collector: The instructions to install and configure a Taegis™ XDR Collector for GCP have been updated.

3.8.18 (March 5, 2026)🔗

Fixes

Error Opening Entity from Detection: Fixed an issue where opening an endpoint entity from a detection in a new tab could fail with an error.

IDR Identity Insights: Fixed an issue where the Insights tab in Identity details did not show any detections despite there being detection counts for the user shown on the Identity Risk Posture Overview.

Data Source Details Issues: Fixed misaligned Sensor Type values in the Data Source Details drawer and an issue where the drawer unexpectedly closed after clicking a link in the drawer when opened from Log Collector details.

3.8.17 (February 26, 2026)🔗

Features

Detector Explorer: Detector Explorer has left Preview mode and is now generally available to all users. It also includes expanded filtering to help you review detector coverage and identify coverage gaps.

MITRE ATT&CK Detection Table Filter: The Detections table now includes an expanded MITRE ATT&CK filter that uses the full, up-to-date MITRE ATT&CK Enterprise Matrix, allowing you to filter detections in your tenant by tactic and technique.

New Advanced Search Functions: Advanced Search Query Language now supports tolower and toupper to normalize string field values to lowercase or uppercase when grouping data. This enables case-insensitive aggregations and consistent grouping regardless of the original case of the data. For more information, see Query Editor.

Threat Score Threat Intelligence Factors: Threat Score now factors threat intelligence from VirusTotal and APIVoid into its calculations. For more information, see Threat Score.

Fixes

Endpoint Agents Summary: The table now sorts correctly by creation date when you sort by the Created At column.

3.8.16 (February 19, 2026)🔗

Features

Sophos Linux Sensor: Sophos Linux Sensor is now available for all XDR tenants.

Host Entity Information: Structured Host entities in detections now show the unique Host ID instead of the Sensor ID.

Fixes

Structured Entities: A bug causing Target Entities to be categorized as Source Entities in Identity Authorization events has been fixed.

3.8.15 (February 12, 2026)🔗

Features

IDR Credential Compromise Now Named Dark Web Intelligence: The Credential Compromise page of IDR is now named Dark Web Intelligence.

Threat Lineage: The Lineage view in event details has been enhanced with Key Activities and Related Events sub-tabs.

Fixes

Accessing Sophos Fusion: Fixed an issue where clicking the Sophos Fusion button on the Endpoint Agents Summary page could fail to open Sophos Fusion in some environments.

Docs

IDR Integration Guide: The documentation for integrating IDR now includes details on how to complete setup if initial admin consent fails. For more information, see the IDR Integration Guide.

Taegis MDR Proactive Response and Automation Playbooks: The Proactive Response and Automations Playbooks documentation now includes guidance on playbook action pre-authorization for Proactive Response. When using Playbooks with Proactive Response, you can pre-authorize only one response action per action type. For details, see Proactive Response Actions Overview, and Configured Playbooks.

3.8.14 (February 5, 2026)🔗

Fixes

Advanced Search History: A bug causing Advanced Search History results not to load when using Safari has been fixed.

Timeline of Related Detections & Events: Events weren't loading in the Timeline of Related Detections & Events if the default timeframe was adjusted. This has been fixed.

3.8.13 (January 29, 2026)🔗

Features

Sophos Endpoint Agent for macOS: Sophos Agent for macOS is now available for all XDR tenants, following a period in Early Access. For more information, see the Sophos Agent Introduction.

Threat Intelligence Explorer:

You can now search through all malware, threat reports, and threat groups in the Threat Intelligence Explorer using the search field at the top of the page.

You can now link directly to malware details, threat reports, and threat groups by opening the details in a new tab and copying the URL.

When using the Japanese language UI, threat report titles are now returned in Japanese.

Fixes

Case Filters: Fixed an issue where toggling Show Archived could cause Case table filters such as Priority and Type to stay stuck in a loading state until the page was refreshed.

Cases PDF Exports: Fixed an issue that truncated tables in exported case PDFs when the case’s key findings included a table.

Docs

Carbon Black Response Cloud Integration: Documentation related to Carbon Black Response Cloud integration has been removed as it is no longer supported.

3.8.12 (January 22, 2026)🔗

Features

IDR My Environment Now Named Directory: The My Environment page of IDR is now named Directory.

Fixes

eStreamer Configuration: Modifying an eStreamer configuration now works as expected.

3.8.11 (January 15, 2026)🔗

Docs

Taegis MDR Proactive Response: The Proactive Response documentation has been updated to reflect the current workflow.

Check Point Harmony Email Security Integration Guide: The integration steps of this guide have been updated.

3.8.10 (January 8, 2026)🔗

Features

IDR Regrant Admin Consent: Users can now regrant admin consent for the Identity Application in Entra from the Identity Settings page.

Check Point Harmony Email Security Integration: Users opted into Preview mode can now access the Check Point Harmony Email integration. For more information, see the Check Point Harmony Email Security Integration Guide.

Docs

Zscaler Integration: The Zscaler Integration Guide now includes details for Cloud NSS integration via HTTP Ingest.

3.8.9 (December 18, 2025)🔗

Features

Update Registered Email Address: You can now edit the email address registered to your XDR account in User Profile & Settings. For more information, see User Profile & Settings.

Fixes

Cloud API Integrations: Fixed an issue preventing users with appropriate permissions from editing Cloud API integrations.

Custom Dashboards: Fixed an issue in Custom Dashboards where Detection Volume Trend widgets appeared blank in generated reports. Charts now display correctly and match the dashboard view.

Docs

Microsoft Graph Security API v2 Integration: Documentation for integrating Microsoft Graph Security API v2 is now available. Microsoft Graph Security API v2 supersedes the v1 integration. The v1 integration will be discontinued by April 2026.

3.8.8 (December 11, 2025)🔗

Features

Case Key Findings: A warning message now displays if you try to navigate away from a case while editing the Key Findings, ensuring you’ve saved your work first.

3.8.7.1 (December 5, 2025)🔗

Features

AlienVault OTX Integration Now Legacy: The AlienVault OTX integration is now legacy. New AlienVault OTX integrations can no longer be configured, but existing integrations will continue to function.

Docs

IDR Integration Guide: The integration instructions for initial Taegis™ IDR setup have been updated.

3.8.7 (December 4, 2025)🔗

Features

Microsoft Defender Endpoint Agent Health: Microsoft Defender endpoints that report an Inactive asset status now show their Agent Health as Needs Attention instead of Critical in XDR.

Fixes

Executive Summary Report Data Export: The data export for Executive Summary Reports can now be downloaded as designed.

Taegis™ NDR Change Management Report PDF: Taegis™ NDR Change Management Report PDFs now contain the expected contents.

Taegis XDR Trends Report Translation: The translation of the Taegis XDR Trends Report has been improved.

Case Closed Status: Fixed an issue where the case status had to be selected twice when closing a case.

Long Command Line in Detection: Fixed an issue where the page became unresponsive when viewing a detection with a long command line.

Detection Flow Widget: The Tenant and Tenant ID columns in the expanded view of the Detection Flow widget now populate as expected.

3.8.6 (November 20, 2025)🔗

Features

Sophos Endpoint Agent: Sophos Agent for macOS is now available for all XDR tenants. For more information, see Sophos Endpoint Agent Introduction.

My Permissions: For users who have opted into Preview mode, press Ctrl + Alt + P to open a matrix of your application permissions.

Fixes

My Dashboards Timeframe: An issue with displaying correct detections for a specific timeframe has been resolved.

Docs

Taegis SDK for Python: The documentation for Taegis SDK for Python has been updated with more query examples, information on middlewares and threading, and more.

Identity GraphQL APIs: Documentation for the Identity APIs is now available.

3.8.5 (November 13, 2025)🔗

Fixes

Cases Table Date Filters: The dates you select for the Created and Updated filters of the Cases table are now correctly applied in UTC.

3.8.4 (November 6, 2025)🔗

Features

Box Integration: Box integration is now available. For more information, see the Box Integration Guide.

IDR VIP Monitoring: For IDR customers opted in to Preview mode, you can now configure VIP users for monitoring in IDR settings. For more information, see VIP Monitoring.

Fixes

Automation Case SMAX Sync Playbook: The case Ticket field now correctly shows the link set by the playbook.

3.8.3 (October 30, 2025)🔗

Fixes

Opening Events from Detections: You can once again right-click an event listed on a detection to open it in a new browser tab.

3.8.2 (October 23, 2025)🔗

Fixes

Search Results Column Filter: Fixed an issue where filtering search results by the Combined Username column incorrectly limited results to only the Username field, instead of applying the filter across all related fields.

Detection Details Feedback: The feedback buttons for Taegis AI features in detection details now work as expected.

Docs

Sophos Endpoint Agent for Windows Installation: Information to install Sophos Agent for Windows using a Powershell script is now available.

Cisco Secure FTD Integration: The Cisco Secure Firewall Threat Defense Integration Guide has updated instructions for sending logs via syslog to the Taegis™ XDR Collector using Cisco Secure Firewall Device Manager (FDM) or Cisco Secure Firewall Management Center (FMC).

3.8.1 (October 16, 2025)🔗

Features

Threat Intelligence Enrichment: The Threat Intelligence (TI) enrichment feature that automatically enriches detections containing file hashes now also uses Sophos Intelix to provide a verdict on the risk level for SHA256 hashes.

Structured Entities and Entity Details: Detection details now show structured entities that are represented as objects that carry rich metadata and properties, rather than traditional string-based entities. Click an entity in detection details to open its Entity Details page with a comprehensive view that helps you understand the significance of the entity and its involvement in security incidents.

Detection Details Threat Intelligence Tab Retired: The former Threat Intelligence tab of detection details has been retired. You can view Threat Intelligence in detections using the Shield icon that shows when information is available, and by opening an Entity Details page.

Fixes

Cases: Fixed an issue where opening a case in a new tab returned an about:blank#blocked error. Cases now open correctly from the Cases page.

Proactive Response Actions Playbooks: Fixed an issue that caused playbooks not enabled as Proactive Response Actions to show in the table on the Subscriptions page. Now only playbooks enabled as Proactive Response Actions are listed, with a new Pre-Approved column that indicates the response action is pre-approved to be taken on your behalf.

My Dashboard - Custom Widgets: Fixed an issue where filters were disabled on custom time-series widgets, preventing proper visualization; the filters now work as expected.

Improved Sophos Fusion link error handling: When opening Sophos Fusion from the Endpoint Agents Summary an error message now shows if a session cannot be established.

3.8 (October 9, 2025)🔗

Features

Taegis Terminology Updates: The following terminology changes have been made throughout XDR. For more information, see Taegis Terminology Updates.

Alerts will be renamed Detections

Investigations will be renamed Cases

Automatic Investigations will be renamed Automatic Cases

Threat Intelligence Explorer: The Threat Intelligence Explorer has left Preview mode and is now generally available to all users.

Agent Trends Report Now Available: The Agent Trends Report, which provides an overview of changes to endpoint agent values over time, is now generally available.

Sophos Endpoint Agent Live Response: Live Response is now available, allowing you to connect directly to Sophos Endpoint Agent devices to examine and remediate potential security issues from XDR.

Sophos Endpoint Agent for Linux: Sophos Agent for Linux is now available for all XDR tenants, following a period in Early Access. For more information, see the Sophos Agent Introduction.

Process Lineage Enhancements: The Lineage feature in process event details has been enhanced to integrate contextual detection information directly in the graph. Process nodes are now highlighted if there are associated detections and show the count below the node.

Process Tree Retired: Process trees will be retired on November 13, 2025. You should migrate any workflows from process trees to the enhanced capabilities of process lineage.

Fixes

Custom Widgets: We fixed an issue impacting custom dashboard widgets that use the Sum aggregation function.

Docs

Custom Parser Schema: New supported schemas that can be used with Custom Parsers are now documented: Agent Detection, APIcall, Script Block, Taegis Endpoint Agent Detection, and Windows RPC.

3.7.11 (September 29, 2025)🔗

Features

Taegis Terminology Updates: For users opted in to Preview mode, the following terminology changes will be made in XDR with an anticipated date of September 29, 2025. For more information, see Taegis Terminology Updates.

Alerts will be renamed Detections

Investigations will be renamed Cases

Automatic Investigations will be renamed Automatic Cases

Sophos Endpoint Agent - Live Response: Live Response configuration settings in Sophos Fusion have moved from General Settings to Policies. For more information, see Live Response.

IDR Settings: The IDR settings now include a new Dark Web Monitoring tab, dedicated for selecting credential‑monitoring domains. For more information, see Dark Web Monitoring.

Fixes

Roles & Permissions: Fixed an issue where the Roles & Permissions page showed users under multiple roles when an inactive role assignment existed; it now lists only active role memberships.

Data Sources: When deleting multiple data sources, the delete confirmation dialog for a second data source would close immediately after the first deletion, preventing sequential deletions. This has now been fixed.

Custom Widgets: We fixed an issue where detections displayed an incorrect severity rating in custom widgets.

3.7.10 (September 18, 2025)🔗

Features

Automatic Case Rule Status: You can now edit the state of an automatic case rule from the rule's details page by using the new drop-down on the State field.

Fixes

Exported Data Sources: Only the data selected during filtering appears in the CSV file exported from the Data Sources page, as intended.

Custom Dashboard Data: Fixed an issue where custom dashboard widgets did not always display data seen in advanced search.

3.7.9 (September 11, 2025)🔗

Features

Threat Intelligence Browser: For users opted in to Preview mode, the new Threat Intelligence Browser gives you direct access to Sophos Counter Threat Unit (CTU) intelligence, including malware analysis, threat group profiles, and daily threat reports.

AWS S3 Server Access Logs Integration: XDR can now ingest and normalize AWS S3 Server Access Logs.

Fixes

Security Posture Dashboard: Fixed an issue where the Confirmed Security Threats widget on the Security Posture Dashboard included cases closed prior to the selected date range.

Docs

Supported Integrations: Our new Supported Integrations page features a table of all third-party sources from which XDR can obtain data. You can filter by category or use the search bar to find the integration guide for your data sources.

3.7.8 (September 4, 2025)🔗

Features

Detection Suppression Rules: Query language-based creation of detection suppression rules has moved out of Preview and is now generally available.

Enterprise SSO Domain Verification: Enterprise SSO domain verification has moved out of Preview and is now generally available.

Datasource Assets API: Datasource Assets API v1 queries will be deprecated on February 3, 2026. The v2 API offers improved performance plus filtering and pagination, especially for large datasets. For more information, see the Datasource Assets API documentation.

Fixes

Scheduled Reports: Fixed an issue where selecting the Run Now action on scheduled reports resulted in an error and did not execute the report.

Automations - Endpoint Tagging - Multi Playbook: Fixed an issue for the Endpoint Tagging - Multi playbook that caused scheduled playbook instances to fail. The playbook now runs correctly.

Docs

Secureworks® Taegis™ MDR Plus: The Secureworks® Taegis™ MDR Plus Service Description document has been updated. The changes are summarized as follows:

The Custom Use Case section now includes expanded scope details and newly identified out-of-scope items.

The Named Product Support Engineer section has been removed and replaced with information about the assigned Technical Account Manager (TAM) provided to Secureworks® Taegis™ MDR Plus customers.

3.7.7.1 (September 3, 2025)🔗

Features

Sophos Endpoint Agent: Sophos Agent for Windows and Linux is now available for all XDR tenants. For more information, see Sophos Endpoint Agent Introduction.

3.7.7 (August 28, 2025)🔗

Features

Endpoint Agents Archived Status: The Endpoint Agents Summary table now includes an optional Archived Status column, to correspond with the matching filter.

Process Events: The Process Events details page now includes direct links to related script block events, in addition to netflow, thread injection, and persistence events.

Entity Graph: You can now clear all selected entities from an entity graph.

Enterprise SSO Domain Verification: Tenant Admins opted in to Preview mode can now register, verify, and manage email domains to be used in Single Sign-On (SSO) configurations.

Fixes

Advanced Search Performance: After observing decreased performance at certain times of day, Advanced Search now behaves consistently.

Case Comments: Mentions in a case comment now work even with trailing punctuation (for example, @secureworks!).

Docs

AWS Integration Guides: The integration guides for AWS ALB, AWS VPC, AWS WAF, and AWS Cloudtrail have been updated with lambda instructions.

3.7.6 (August 21, 2025)🔗

Features

Recent Playbook Executions in Endpoint Details: Endpoint details now include an Execution History section that shows recent playbook executions for the endpoint.

Fixes

Taegis Endpoint Agent Uninstall Tokens: Taegis Endpoint Agent host-specific uninstall tokens now display as intended.

MDR Dashboard Mean Response Times Widget: The Resolution time in the Mean Response Times widget on the MDR dashboard showed an incorrect value for some customers for July. This has been fixed.

Docs

Sophos Endpoint Agent: Documentation for Sophos Endpoint Agent for Linux is now available. Sophos Agent for Linux is currently available by invitation only to select customers as part of an early access program.

3.7.5 (August 14, 2025)🔗

Features

Enhancements to Endpoint Agents Summary Table: A new Telemetry Received field has been added to agent details. This changes the Endpoint Agents Summary table in the following ways:

A new Telemetry Received filter replaces the previous Agent Status Options filter.

A new Archived Status filter allows you to filter by archived status.

A new Telemetry Received column replaces the previous Last Active column.

By default, the table now shows only non-archived endpoints that have sent telemetry in the last 30 days.

If you adjust the filters, a Reset to Default filter chip appears above the table to quickly return to the default view.

Fixes

MDR Dashboard: Fixed an issue where values in MDR dashboard widgets were multiplied twice. Values now display correctly.

Auto Cases: Fixed an issue where the Case Template dropdown in the rule builder did not show all available templates; it now displays the full list.

Custom Roles: Fixed an error that prevented the Advanced Search page from loading for users with custom roles lacking specific permissions.

Automations - SentinelOne Connector: Fixed an issue that prevented saving changes after modifying Connection Authentication settings in the SentinelOne connector.

Custom Parsers: The table view now displays all normalized fields.

Docs

Red Cloak™ Endpoint Agent: The Red Cloak Endpoint Agent End of Support document has been updated with a revised timeline.

3.7.4 (August 7, 2025)🔗

Fixes

Isolate Host Action: Users no longer receive a save error when adding host isolation activities to a playbook.

Japanese Robocall: The Japanese script used in our robocalls has been rewritten based on customer feedback.

Docs

Remove Service Principals: A new document on Removing Service Principals for Discontinued Integrations is now available.

3.7.3.1 (August 1, 2025)🔗

Docs

Agent Migrator Script Updates: The PowerShell Agent Migrator script that aids in the migration from Red Cloak Endpoint Agent to Taegis Endpoint Agent has been updated to version 2.6.

Event Search Rate Limits: Updated information on rate limiting for event searches is now available.

3.7.3 (July 31, 2025)🔗

Features

Process Event Lineage Now Available: Process event details now include a Lineage tab that displays a visual, interactive view of the process tree.

Fixes

IDR Dormant Accounts and Admins Details: The details for Dormant Accounts and Dormant Admins findings in IDR now exclude deleted users, displaying only active accounts that are dormant.

3.7.2 (July 28, 2025)🔗

Features

Taegis AI Features Now Available: The following generative AI features have left Preview mode and are generally available.

Taegis AI for Search turns your natural language query into Advanced Search Query Language.

detection Analysis provides easy-to-understand summaries and context for detections.

Detection Logic Explanation summarizes the detection logic behind Taegis Watchlist detections.

Command Line Explanation translates complex command lines and Scriptblocks into clear, readable language.

Manage API Credentials: The ability to create and manage API credentials is now generally available in the XDR UI to all users.

Fixes

Playbook Templates: Resolved an issue where the activity selection was not shown on playbook templates requiring multiple activities and connectors.

3.7.1 (July 17, 2025)🔗

Features

Case Timeline: The Case Timeline time range now defaults to 30 days before the case was created, and 30 days after the last case update. This aims to give you adequate case data even for older cases.

Identity Timestamps: Timestamps throughout the Identity section of XDR now include relative times (e.g. 3 hours ago, 7 days ago, etc.) so you can better understand when activity occurred.

Fixes

Playbook Templates Filters: Resolved an issue where filtering playbooks by creation date in list view did not display the latest playbooks on the first page as expected.

Credential Compromise: Several fixes have been made throughout the Credential Compromise page of Identity, including exporting data from the summary table and corrected metrics for active breaches

Docs

AWS Lifecycle Policy Management: Documentation for AWS Lifecycle Policy Management is now available. It includes guidance on S3 object tagging and configuring S3 lifecycle policies to optimize storage costs.

3.7 (July 10, 2025)🔗

Features

Deprecated Playbooks and Connectors Widget: Automations Overview now contains a new widget that lists all deprecated playbooks and connectors that are still in use in your tenant.

Evaluation Mode Settings: Tenant Admins can now enable Evaluation Mode at the direction of support to activate advanced threat detection rules that are currently being tested and refined.

Install On-Premises Data Collectors on Nutanix Prism: On-Premises Data Collectors and HA On-Premises Data Collectors can now be installed on Nutanix environments.

Manage API Credentials: Users opted in to Preview mode can now create and manage API credentials in the XDR UI.

Docs

Sophos Endpoint Agent: Documentation for Sophos Endpoint Agent is now available. This feature is currently available by invitation only to select customers as part of an early access program.

3.6.36 (July 3, 2025)🔗

Features

Mimecast Integration: Mimecast integration now uses the updated API 2.0 method for improved ingestion efficiency.

Automations Connector Library Filters: In the Automations Connector Library, you can apply filters based on various criteria.

Automations Overview: You can now use filters in the Latest Updates widget.

Fixes

Advanced Search: Event queries filtered by schema now return accurate results.

3.6.35 (June 26, 2025)🔗

Features

IDR My Environment: On the My Environment page, the section formerly known as Users has been renamed Identities.

Open Findings in a New Tab: Findings Details pages can now be opened in new tabs.

Endpoint Agents Summary Table: Some enhancements have been made to the Endpoint Agents Summary table:

New Username filter

New optional table columns, including Health, Sensor Version, Users, and Created At.

The Health column replaces the Status column on exported CSV files.

Docs

Oracle Cloud: The Oracle Cloud doc has been updated with additional information for federated users.

3.6.34 (June 18, 2025)🔗

Features

Enhanced NDR Device Health and Performance Monitoring: NDR Device details in XDR have been enhanced with the following additional information:

The Health tab provides information on the outcome of health checks performed on the device.

The Charts tab displays visualizations of device performance.

Automations Configured Connections Filters: You can now search for configured connections by name and filter the Description and Tags columns.

Fixes

Notification Configurations: The Notification Configurations page displays only for tenants with relevant services as designed.

3.6.33 (June 12, 2025)🔗

Features

Automations Playbook Template Filters: Filters are available for Automations Playbook templates with various criteria.

Add Taegis™ NDR Bypass: A new Bypass tab in NDR Device details allows you to configure firewall rules that instruct the NDR Device to bypass the inspection engine for specified network traffic.

Fixes

Case Summary Report: The Case Overview funnel in the Case Summary Report now presents data correctly.

Docs

Taegis™ NDR Hyper-V Deployment: Documentation for deploying an NDR Device on Hyper-V is now available.

Azure Storage Account: The process in the Microsoft Azure Storage Account Integration Guide has been updated.

3.6.32 (June 5, 2025)🔗

Fixes

Export Case Agents: The Export All button on the Case Evidence tab's Agents table now only exports agents related to the case as expected.

3.6.31 (May 29, 2025)🔗

Features

Endpoint Agents Summary Table: The Connection Status filter has been removed from the Endpoint Agents Summary table. Use the Agent Status Options filters instead.

Automations Overview: The Automations Overview dashboard has left Preview mode and is now generally available.

IDR My Environment User Tables: A new table filter is available for the My Environment table to quickly find users who leverage selected MFA methods.

Fixes

Space Characters in Passwords: The system now properly supports internal space characters in user passwords as intended.

Docs

Multi-Tenancy: Documentation for multi-tenancy in Secureworks® Taegis™ XDR is now available, detailing its features and usage.

3.6.30 (May 22, 2025)🔗

Fixes

MITRE ATT&CK Charts in Custom Reports: Custom reports that include a pie chart using MITRE ATT&CK data no longer display an Unknown category and include a note explaining that the totals are counts of techniques and not counts of detections.

Download Detection Flow Widget: The Detection Flow widget on Custom Dashboards now successfully downloads as PNG from the expanded view.

Time Frame on Custom Dashboards: Users with Viewer access to a Custom Dashboard can now adjust the time frame used for the widgets.

Docs

Identity Settings: Information on managing Cloud API integrations used by Taegis™ IDR is now available.

3.6.29 (May 15, 2025)🔗

Features

Automations Overview: For users opted in to Preview mode, the new Automations Overview dashboard provides at-a-glance information about your use of Automations in your tenant and a changelog of playbook templates and connectors.

Resize Cases Comments: The Cases comments panel is now resizable; drag the handle to adjust.

Fixes

Identity User Actions: The faulty Actions drop-down menu on the Identity Details page has been fixed.

3.6.28 (May 8, 2025)🔗

Features

Notification Rule for IDR Findings: A new notification rule that sends a notification for Critical and High IDR findings is now available in Notification Configurations.

Improvements to IDR My Environment Tables: The filtering and faceting experience within the My Environment Users, Devices, Groups, and Apps tables has been improved.

Salesforce Real-Time Event Monitoring Integration: XDR can now ingest and normalize logs from Salesforce Real-Time Event Monitoring.

Fixes

Playbooks with Duplicate Activities: When configuring certain playbooks, duplicate activities were present in the Configure Activities section, resulting in an error. This has been fixed.

Taegis MDR Dashboard in Japanese Language UI: Several display issues with the dashboard in the Japanese Language UI have been resolved.

IDR Findings Display Issue: The New label in finding details now displays correctly in dark mode.

IDR Identity Response Actions: Identity action menus were not loading response actions. This has been fixed.

Docs

Top Data Sources by Volume: Additional clarifying information has been added to the documentation for the Top Data Sources by Volume table.

3.6.27 (May 1, 2025)🔗

Features

My Dashboards: Users can now use Quick Links in My Dashboards to select pre-defined time windows beyond 30 days, including Last Month, Last Quarter, and Last Year views.

Automatic Cases: Users can now view Rule Logs to view actions taken on a detection by Automatic Cases, as well as any adjustments to rules and templates.

Fixes

Taegis XDR Trends Report: The Taegis XDR Trends Report now features accurate Japanese localization.

Docs

Playbook Schedules: Documentation for Automation Playbook Schedules is now available.

3.6.26 (April 24, 2025)🔗

Docs

The Taegis MDR Service Description now includes the service description for Japan as well. Use the tabs to view the relevant documentation.

3.6.25 (April 17, 2025)🔗

Features

Azure Government for Microsoft Defender Integration: For users opted in to Preview mode, Microsoft Defender integrations now support Azure Government tenants.

IDR Identity Details Credential Compromise Tab: Identity Details pages in IDR now have a Credential Compromise tab containing any breach data to which the identity is linked.

Notification Rules Supported Contact Methods: The Notification Rules table has been updated to display the contact methods supported by each rule.

Fixes

Detection Status Options: The correct detection status options now display when closing a case.

3.6.24 (April 10, 2025)🔗

Features

IDR My Environment Apps: Applications listed in the Apps view now have a selectable details page containing related findings and more.

Escalation Configurations: Points of Contact have been migrated from their previous tab to Escalation Policies.

Fixes

Custom Dashboards Create Report Error: Users opted in to Preview mode can now create reports from Custom Dashboards as intended.

Docs

Escalation Configurations: Documentation has been updated to reflect changes to Escalation Policies and the removal of the Points of Contact tab.

3.6.23 (April 3, 2025)🔗

Features

Data Ingress Chart: The Data Collector details summary now displays a Data Ingress graph within the Health section. This provides a recent history of the collector’s data flow over time.

Fixes

Persistent Detections Filters: The Detections table filters for “Include Options” (Custom Detections, Triaged Detections, OT Detections) now persist even after navigating away from the page.

Identity Risk Posture Findings: Selecting a plot point within the Risk Posture Score Over Time graph produces a full list of findings that were either created, re-opened, dismissed, or resolved on the selected date, as intended.

Escalation Procedures: We have removed the field called Criteria/Attributes from the Escalation Procedures edit panel, as this is a read-only text box.

Completed Reports: The View All Completed Reports table again displays matching reports as intended.

HTML Tags in Comments: Basic HTML tags (such as <p>, <strong>, <ul>, and <ol>) now work as expected inside case comments.

Maintenance Windows: Maintenance windows for group policies were not aligning with your selected timezone. This has been fixed.

3.6.22 (March 27, 2025)🔗

Features

Taegis™ IDR Enhancements:

IDR users opted in to Preview mode can now integrate more than one Microsoft Entra ID Tenant from Identity Settings.

The Findings Table has been improved with additional filtering options:

Filter by First Seen and Last Seen time

Filter by the Reference Type of the finding (User, Application, Group, Tenant, or Device) to quickly view which objects have a related finding

You can now view which groups a user is part of from Identity Details pages.

Microsoft Entra Activity Reports Integration: Additional log types are now supported for ingestion and normalization.

Docs

Using the Countermeasures API: Additional information on the types of lists available via the API has been added.

Getting Started with the Endpoint Assets API: Examples for using the Endpoint Assets API are now available.

Taegis MDR Service Name Update: Documentation has been updated to reflect the service name change from Managed XDR to Taegis MDR.

3.6.21 (March 20, 2025)🔗

Features

Office 365 Management API Integration Update: The Office 365 Management API Integration Guide has been updated to reflect a change in the setup process.

Fixes

Explore Related Entities: In certain instances, the Explore Related Entities button when viewing detections would not produce the intended results. This has been fixed.

Identity Term Optimizations: Identity is renaming a few fields for clarity:

Breached Sources → Sources

Plaintext breaches → Plaintext Passwords

Hash breaches → Hashed Passwords

Breached Email Accounts → Emails

High Profile Account Leaks → Admin Emails

Unique Passwords Breached → Unique Passwords

Docs

NDR Virtual Device Requirements: NDR Virtual Device requirements have been updated.

Microsoft Defender ATP Integration Guide Update: The integration guide for Microsoft Defender ATP has been updated.

3.6.20.1 (March 14, 2025)🔗

Features

Endpoint Agents Status Labels: We've made some improvements to several columns and filters on the Endpoint Agents Summary table:

The Last Seen column has been replaced by the Last Active column. If data was seen in the last 15 minutes, then it is considered active Now; if it was over 15 minutes ago, this field displays how long ago XDR received data (e.g. 3 days ago).

On the Agent Status Options table filter, instead of filtering by all agents seen in the last 30 days, you can now select Show Active Agents (those seen in the last 15 minutes) and Show Healthy Agents (those seen in the last 15 minutes to 30 days).

### [Kudelski Group (KUD) Adds Security IP to Axelera AI’s Titania Chiplets](https://news.google.com/rss/articles/CBMiygFBVV95cUxOeVlrRmhzVzE1UlExcEtSTXZhc2FaOEM1YzBxT2NVa25BUTNQTzdPS21XTEtHdWdQREI4WHhlbVNTaXM0UGtnZl9OcHc4SzZFVnV1QkR5M2dxUzN5dUxoSGp1eU5Hdjd0ZElDcS1USDB5NklGdm5tQ3Q4czhJSkMwanYwUWxfeGVic0FINVZzOW8wUkQzUXhlZUpld3pGUlRlSVpoel9MTmV0bUFNZE1lVzJHdUxPN0hkZEpGOXVySkxYd0tnekVHd2RB?oc=5)
2026-12-16 · Google News: Kudelski Security · Kudelski Security
Evidence: aggregator · aggregator only · no text

### [Booz Allen Hamilton Holding (BAH) Unveils Cyber Defense Index, Is The Stock Already Pricey?](https://news.google.com/rss/articles/CBMinAFBVV95cUxOVm55eU9pUmdtLUNld0hMUmpDMG1ub1FmbkotMElRZGszVmNRNnZSQjFLajV4cS1sd0RrNk9ndlZLTUdQN3ZBVXQxYkdYeDBCNzJVR0lDQ3dReDBJSF9aTDBPdWE0MDE0TmRXdlNiN1RoZzVtc3VPcWx0Y0VIX2cyVFk3ZFhrNWNhQml6dnk2QUdQY0Z5THNGTm5oM20?oc=5)
2026-12-16 · Google News: Booz Allen Hamilton · Booz Allen Hamilton
Evidence: aggregator · aggregator only · no text

### [Silverfort’s post-quantum readiness plan and roadmap: A letter from our CISO](https://www.silverfort.com/blog/post-quantum-readiness-plan/)
2026-12-15 · Silverfort Blog
Evidence: first-party · single source · full text

> agencies assess no immediate and widespread threat

On December 2, 2026, U.S. agencies and eight of the largest technology companies called on organizations to move to post-quantum cryptography as soon as possible. Silverfort has turned that call into a funded, owned program with clear milestones.

Our assessment: There is no evidence of a practical break of the cryptography protecting Silverfort or your environment today, and the U.S. agencies assess no immediate and widespread threat. We are nonetheless treating classical public-key cryptography (RSA and elliptic curves) as at risk and we are acting now.

What we are doing to keep customers secure: Immediately after the December 2 statements, Silverfort activated a team to accelerate our post-quantum computing migration. Hybrid post-quantum key exchange on our internet-facing services is the first milestone, and every connection we control follows in the first half of 2027.

What we recommend for customer safety: Inventory your cryptography, move to TLS 1.3, protect long-lived data first, review your Identity Security paths in Active Directory, and ask every vendor, including us, for dated commitments.

What changed in December 2026

In February 2026, I wrote to our customers about preparing for the post-quantum era. At that time, most estimates put a quantum computer able to break today’s public-key cryptography five to fifteen years away, and the industry was planning accordingly. Recent statements from U.S. agencies change the timeline and the urgency, and I want to tell you plainly what that means for you and for Silverfort.

On December 2, 2026, the Office of the National Cyber Director, NSA, and CISA issued a joint statement that AI companies had disclosed discoveries affecting the security of some cryptography in current use. They assessed that these advances do not present an immediate and widespread threat, yet asked industries and government bodies to upgrade quickly. Also, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle jointly urged organizations to move to the NIST post-quantum standards as soon as possible. NSA published an advisory, Immediate Actions to Push Toward Post-Quantum, setting out six concrete steps. On December 5, Anthropic and OpenAI, whose researchers made the discoveries, confirmed in a joint statement that the NIST post-quantum standards are not affected. This matters: the algorithms we are moving to are not the ones in question.

The message is consistent: the risk to RSA and elliptic-curve cryptography may arrive sooner, and from more directions, than a quantum computer alone. The answer is the same either way: organizations must move to the NIST post-quantum standards now, prioritizing the most sensitive data.

Our assessment on the post-quantum risk

We see no evidence today of a practical break of the cryptography protecting Silverfort or your environment; however, we are acting as if one could come sooner than expected. Our customers’ safety is our priority, and we have launched a program to move Silverfort to the NIST post-quantum standards on the dated milestones below.

What is at risk?

Public-key cryptography based on RSA, Diffie-Hellman and elliptic curves. It protects key exchange in TLS and VPNs and the signatures behind certificates, software updates, and identity tokens. Moving from RSA to elliptic curves is not a fix; both share the same exposure. Thankfully, symmetric encryption such as AES-256, and hash functions such as SHA-384, remain strong. We are standardizing on AES-256 and SHA-384 or stronger to keep a wide margin.

Why start the post-quantum transition now?

Data recorded today can be decrypted later (“harvest now, decrypt later”), so long-lived secrets need protection before any break. For identity, a break of signatures would be worse still: it would let an attacker forge certificates, updates, and tokens. That is why our plan covers signatures as well as encryption. The good news is that the new algorithms are ready. NIST’s ML-KEM, ML-DSA and SLH-DSA standards are final, supported in current browsers, operating systems, and libraries, and already protect most web traffic on major networks. Recent research on the mathematics behind them led reviewers, including the UK NCSC, to reaffirm them. The advice is to use the strongest settings and combine them with classical algorithms during transition. We do both.

What is the industry doing now?

Browsers and certificate authorities are already moving off 256-bit elliptic curves. Chrome and Edge will stop trusting certificates that chain to ECDSA P-256 certificate authority keys March 15, 2027, and Google Trust Services will revoke its P-256 intermediates within 90 days of its December 3 notice. Silverfort is adopting ECDSA P-384 and RSA-3072 or larger as the interim floor for any classical keys.

What Silverfort is doing

Our program is aligned to the six actions in NSA’s December advisory and is led jointly by our CTO and me, with named owners across R&D, DevOps, IT, Security, Procurement, and Legal.

How Silverfort is preparing for the post-quantum era between now and 2027

Our own experience becoming post-quantum ready

Through this process of preparing our own networks, we discovered just how hard it is to perform the very first step of any move to post-quantum computing: finding every key and certificate that needs to be migrated. So our R&D team built a way to find them. The Silverfort Identity Security Platform now lists cloud-based keys and certificates that use RSA or elliptic-curve cryptography across AWS, Google Cloud, and Microsoft. That includes enterprise app certificates, Entra app certificates, GCP service account keys, and IAM SAML providers, among others.

Each credential shows its algorithm, owner, account, and expiry, plus a migration priority, starting with High, then Medium. You can filter by priority, provider or credential type. On-prem, Silverfort already shows which accounts sign in to Active Directory with a smartcard or certificate, so you can protect those logons while you migrate. You can learn more about how our Identity Security platform can help you in our CTO’s latest blog.

How we govern it

A plan is only as good as the discipline behind it, so we have made post-quantum readiness part of how Silverfort builds and buys software.

A new cryptographic standard. We require TLS 1.3. New designs cannot rely on classical public-key cryptography alone. AES-256 and SHA-384 are the defaults, and we retire obsolete algorithms. Any exception must be time-limited and approved by me.

Keys as well as algorithms. Strong algorithms do not help if keys are exposed. Our standard requires unique keys for every installation, protection in hardware (cloud HSMs, TPMs, or your own HSM) wherever it exists, and Least Privilege access to key material.

Staying current. Cryptographic libraries must stay on supported versions within fixed windows, and every release ships with a software and cryptographic bill of materials.

Our suppliers. We are assessing our cloud, key management, identity and signing suppliers using the questions published by Australia’s ASD, CISA and NSA, and writing post-quantum commitments into contracts.

Ready for surprises. We maintain an emergency runbook to respond within 72 hours if a practical attack on deployed cryptography is published, including customer notification.

What we recommend you do now

Start with the steps that protect the most data for the least effort. None of these steps require waiting for a quantum computer.

Nine steps to get post-quantum ready

Inventory your public-key cryptography. Find where RSA, Diffie-Hellman and elliptic curves protect key exchange, certificates, code signing, and identity tokens. Silverfort customers, we can help with this. Reach out to your Customer Success representative if you want help.

Move to TLS 1.3 and turn on hybrid post-quantum key exchange. Current browsers, Windows, Linux, and major cloud and CDN providers already support it. TLS 1.2 does not support it, so TLS 1.3 comes first.

Protect long-lived data first. Prioritize systems carrying data that must stay confidential for years, then the systems that sign software, certificates and tokens.

Do not swap RSA for elliptic curves as they have the same exposure. Plan for post-quantum algorithms, combined with classical ones during the transition.

Check every certificate chain you serve for ECDSA P-256 keys, including internal certificate authorities such as AD CS. Chrome and Edge stop trusting chains to P-256 CA keys from March 15, 2027, and some public CAs are revoking P-256 intermediates sooner.

Use AES-256 and SHA-384 or stronger for data at rest and integrity.

Use ECDSA P-384 or RSA-3072 and larger for any new classical keys, and avoid P-256, X25519 and Ed25519 except inside post-quantum hybrids.

Look at identity closely. Review certificate-based logon (smart cards, PKINIT), LDAPS, SAML and OIDC token signing, and legacy protocols such as NTLM and RC4-based Kerberos, which carry their own long-standing risks. We recommend adding MFA to all smartcard and certificate logons as a stopgap while you make this migration.

Ask your vendors, including us, for dated commitments. The ASD / CISA / NSA question set is a good starting point, and we are happy to answer it for Silverfort.

Keeping you informed

We will report progress against these milestones on the Silverfort Trust Center each quarter, and sooner if anything material changes. Our answers to the ASD / CISA / NSA vendor questions are available on request through your Customer Success team, and I am glad to brief your security and cryptography teams directly.

Post-quantum migration is one of the largest coordinated changes the industry has undertaken. We would rather be early and plain about it than late and vague. Thank you for your trust and partnership.

Sincerely,

John Paul Cunningham, CISSPChief Information Security OfficerSilverfort

Appendix: Terms in plain language

Term

What it means

ML-KEM (FIPS 203)

NIST’s post-quantum algorithm for agreeing encryption keys; replaces RSA and Diffie-Hellman key exchange

ML-DSA (FIPS 204)

NIST’s main post-quantum digital signature algorithm

SLH-DSA (FIPS 205)

A hash-based signature algorithm, slower but built on very conservative math

LMS / XMSS

Hash-based signatures approved for signing software and firmware

Hybrid

Combining a classical algorithm with a post-quantum one, so an attacker must break both

CNSA 2.0

NSA’s required algorithm suite for national security systems: ML-KEM-1024, ML-DSA-87, AES-256, SHA-384 or SHA-512

Harvest now, decrypt later

Recording encrypted data today to decrypt once the protecting cryptography is broken

TLS 1.3

The current version of the protocol protecting web and API traffic; the only version that supports post-quantum key exchange

Cryptographic bill of materials

A list of the algorithms, key sizes, protocols and libraries a product uses

ECDSA P-384

A 384-bit elliptic curve; the interim choice for classical keys while the industry moves off P-256

Merkle Tree Certificates

A new certificate format that makes post-quantum certificates practical on the web; browsers and certificate authorities plan support from early 2027

The post Silverfort’s post-quantum readiness plan and roadmap: A letter from our CISO appeared first on Silverfort.

### [Programmable Flow Protection is now generally available](https://blog.cloudflare.com/programmable-flow-protection-ga/)
2026-12-14 · Cloudflare Blog · Cloudflare
Evidence: first-party · single source · full text

> Running your own code on live traffic only works if you can check that code first, so that's where most of our work since the beta has gone

Generic DDoS protection works well for protocols it understands. Think about HTTP traffic: DDoS protection can access the full context of the application, such as headers and body, and fingerprint a surge in spurious traffic and block it. But when an application uses a custom protocol, for example for a gaming application or media stream, DDoS protection has limited context on what legitimate requests look like. It can still rely on network-layer signals such as packet rates, source reputation, and anomalies in the IP and UDP headers, but a UDP flood of random payloads can look a lot like real traffic. The safe fallback, a rate limit on the port, can't tell players from bots and will likely impact legitimate traffic.

Meanwhile, the people who built the protocol know what a valid packet looks like and they could create the custom logic that separates valid from malicious traffic.

Today, Programmable Flow Protection (PFP) is generally available (GA) for Magic Transit customers. With PFP, you turn that knowledge into a C program that decides, packet by packet, whether UDP traffic to your network passes or drops. The program is deployed straight onto the Cloudflare global network and it runs at the edge so your application only sees the clean traffic.

We introduced Programmable Flow Protection in beta earlier this year, and it's already in production protecting traffic for gaming applications. It's the first DDoS mitigation service that runs code written by its customers, for their own protocols, on Cloudflare’s network.

Running your own code on live traffic only works if you can check that code first, so that's where most of our work since the beta has gone. In this post, we'll cover what changed, how to verify a program on your own machine and test it against real traffic, and how to deploy it. Along the way, we'll show short programs for game, media, QUIC, and VPN protocols.

All Magic Transit customers can add PFP to their contract — contact your account team to get started.

A quick refresher

A program deployed on PFP is a C function, cf_ebpf_main, that receives each ingress UDP packet to your protected prefixes, starting at the IP header, and returns CF_EBPF_PASS or CF_EBPF_DROP. Cloudflare compiles it to eBPF and runs it in user space on the server that receives the packet, after our existing DDoS mitigations. Helper functions let the program keep state per source IP or per flow, send a challenge back to the client, compute hashes and keyed hashes, and tag packets for Network Analytics.

On each server, a packet goes through four steps. The allowlisted sources pass. If the packet doesn't match the expression of the rule for that data center, it passes. If the program has blocklisted the source IP, the packet drops without running the program. Otherwise the program runs and its verdict applies. If a program can't run for any reason, the packet passes. Programmable Flow Protection fails open, so a program that can't run doesn't block your traffic.

What's new since the beta

An open-source verifier and headers. cloudflare/pfp-tools contains the C headers every program includes and pfp-verifier, the verifier that checks every upload. Both are Apache 2.0 licensed and published on crates.io.

Example programs. Five complete programs in pfp-tools, with a Makefile that compiles each one with our upload flags and runs pfp-verifier on it. The example pages in the docs walk through each of them.

Dashboard and analytics. The dashboard now covers the full workflow: upload programs, create rules, and review verdicts by program, rule, and custom tag in Network Analytics.

New helpers. Parameter maps let programs read per-IP values that you update through the API. BLAKE2b is now available for hashes and keyed hashes, alongside SHA-256 and SHA-512.

New documentation and an agent skill. The docs are now organized by task, from a first program to a staged rollout, and a new skill helps coding agents write and deploy programs.

Checking a program before you upload it

When you upload a program, we compile it in a sandbox with clang and a fixed set of flags, and then run pfp-verifier on the result. The verifier is built on PREVAIL, an open-source eBPF verifier based on abstract interpretation. Instead of running the program on sample packets, it follows every path through the program. At each instruction, it tracks what each register could hold, such as a range of numbers or a pointer at a known offset into the packet. It accepts the program only if it can prove three things for every possible input: every memory access stays inside memory the program is allowed to touch, every loop terminates, and every path returns a known verdict.

For this reason, the QUIC snippet shown below validates its pointer against headers.data_end prior to parsing header fields. Omitting this check causes the verifier to block the upload, resulting in Upper bound must be at most packet_size. We pair static verification with strict runtime isolation to protect shared edge infrastructure. User-defined code executes solely in user space, never in the kernel, and it interacts only with approved helper functions, allowing custom code to run safely across shared infrastructure.

Our API runs the pfp-verifier release published on crates.io. With the clang version listed in the docs and the same flags, you can run exactly the same check before you upload anything. Here it checks the QUIC program from later in this post:

git clone https://github.com/cloudflare/pfp-tools.git cargo install --locked pfp-verifier clang -O2 -target bpf -mllvm -bpf-stack-size=8192 \ -Wall -Werror -fno-gnu-inline-asm -Wformat=2 -Wconversion \ -Wimplicit-fallthrough -Werror=format-security -nostdlibinc \ -D__x86_64__ -D__LP64__ \ -I pfp-tools/pfp-headers/include \ -c quic_initial.c -o quic_initial.o pfp-verifier quic_initial.o 67

The output is the number of eBPF instructions in the program. A program can have up to 10,000, and every program in this post uses fewer than 200. The examples directory has a Makefile that compiles and verifies all of its programs in one step. To check your own program the same way, copy it into the directory and run make:

$ make -s -C pfp-tools/examples build/challenge_response.o: verified, 165 instructions, 2288 bytes build/flow_handshake.o: verified, 69 instructions, 1328 bytes build/header_validation.o: verified, 75 instructions, 1264 bytes build/parameter_map_policy.o: verified, 82 instructions, 1368 bytes build/rate_limit.o: verified, 36 instructions, 912 bytes

For real-time applications like online gaming or voice communications, latency impact per packet is a crucial factor. Across our global network, we continuously measure execution duration for every invocation. Data collected over the week leading up to December 1, 2026, demonstrates that 96% of executions finished in under 32 microseconds, with 99% completing within 64 microseconds. To put this performance into perspective, since light travels approximately 6 km through optical fiber in 32 microseconds, running your custom filtering logic directly at our edge adds less delay than adding a tiny stretch of physical fiber to your path.

Testing what a program decides

While verification guarantees that a program is safe, checking whether it correctly admits legitimate users and filters out malicious traffic requires testing against actual packet data. This is where the built-in PCAP debug endpoint can help.

The PCAP debug endpoint runs an uploaded program against a packet capture and returns the same capture with the verdict and any tag as a comment on each packet. When the program sends a challenge, the challenge appears in the capture right after the packet that triggered it. Send a capture of legitimate traffic and one of attack traffic, up to 5 MB each, and check both in Wireshark:

curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/magic/programmable_flow_protection/configs/programs/$PROGRAM_ID/pcap" \ --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \ --header "Content-Type: application/vnd.tcpdump.pcap" \ --data-binary "@capture.pcap" \ --output annotated.pcapng

When both captures look right, a rule in monitoring mode shows what the program would do on live traffic, without dropping anything. The next sections cover programs for common protocols, and then how rules deploy them.

Sample programs for common protocols

Most UDP applications operate according to predictable patterns clients have to follow, such as fixed magic bytes, specific protocol versions, defined packet lengths, or initial handshake sequences. Malicious floods typically fail these structural requirements. The snippets detailed below provide examples for core use cases across online gaming, real-time audio, video streaming, and encrypted tunnels. Every program builds cleanly using our standard flags and successfully satisfies pfp-verifier.

Game servers

Game protocols are usually proprietary, so generic mitigation has nothing to check them against. The header validation example checks a game header field by field: magic value, version, message type, and declared length. It tags each kind of drop with its own value, so Network Analytics shows why packets were dropped. For floods from spoofed source IPs, the challenge-response example drops the first packet from an unknown source and has Cloudflare send back a random nonce. A real client echoes it and is verified for an hour. But a spoofed source never receives the nonce, so it never gets through. The flow handshake and rate limiting examples cover protocols that open with a connect message, and clients that send too much.

Voice, video, and conferencing

WebRTC and many conferencing platforms carry STUN, DTLS, TURN, and RTP on the same UDP port. RFC 9443 tells them apart by the first byte of the payload, and anything outside those ranges isn't media traffic:

/* RFC 9443: the first byte tells the protocols on a shared port apart. * If you also multiplex QUIC on this port, accept 80-127 and 192-255. */ static inline int is_media_protocol(uint8_t b) { return b <= 3 /* STUN */ || (b >= 20 && b <= 63) /* DTLS */ || (b >= 64 && b <= 79) /* TURN channel data */ || (b >= 128 && b <= 191); /* RTP and RTCP (version 2) */ }

The full program compiles to 58 instructions, and each branch can check more from there. Every STUN message carries the fixed magic cookie 0x2112A442 in bytes 4 to 7. For RTP, a program can add per-source rate limits, or require a STUN exchange before it passes media from a new source.

Live streaming and other QUIC services

QUIC has two rules that make many floods easy to recognize. Every QUIC version 1 packet sets the fixed bit (0x40) in its first byte. And RFC 9000 requires clients to pad every datagram that carries an Initial packet to at least 1,200 bytes, and requires servers to discard smaller ones. Discarding them on our network means they never cross your links or reach your QUIC stack:

#define QUIC_PORT 443 #define QUIC_V1 0x00000001 #define QUIC_MIN_INITIAL 1200 /* RFC 9000, section 14.1 */ #define TAG_NOT_QUIC 1 #define TAG_SHORT_INITIAL 2 struct quic_long_hdr { uint8_t flags; uint32_t version; } __attribute__((packed)); uint64_t cf_ebpf_main(void *state) { struct cf_ebpf_generic_ctx *ctx = state; struct cf_ebpf_parsed_headers headers; struct cf_ebpf_packet_data *p; if (parse_packet_data(ctx, &p, &headers) != 0) { return CF_EBPF_DROP; } if (ntohs(headers.udp->dest) != QUIC_PORT) { return CF_EBPF_PASS; } struct quic_long_hdr *q = (struct quic_long_hdr *)(headers.udp + 1); if ((uint8_t *)(q + 1) > headers.data_end) { set_network_analytics_tag(TAG_NOT_QUIC); return CF_EBPF_DROP; } /* Every QUIC v1 packet sets the fixed bit (0x40), unless your * server advertises grease_quic_bit (RFC 9287). */ if (!(q->flags & 0x40)) { set_network_analytics_tag(TAG_NOT_QUIC); return CF_EBPF_DROP; } /* Long header (0x80), packet type Initial (0x00), version 1: * clients must pad these datagrams to at least 1,200 bytes. */ if ((q->flags & 0xB0) == 0x80 && ntohl(q->version) == QUIC_V1) { size_t payload_len = p->total_packet_length - p->ip_header_length - sizeof(struct udphdr); if (payload_len < QUIC_MIN_INITIAL) { set_network_analytics_tag(TAG_SHORT_INITIAL); return CF_EBPF_DROP; } } return CF_EBPF_PASS; }

The program computes the payload length from the bytes actually received, not from the UDP length field, which an attacker controls. It compiles to 67 instructions. For floods of correctly padded Initial packets, add a per-source rate limit like the one in the rate limiting example.

VPN and tunnel services

WireGuard messages start with a type byte and three zero bytes, and three of the four message types have a fixed size. Once the program has checked that the reserved bytes are zero, it can check the size of each message type:

/* UDP payload length, from the bytes actually received */ size_t len = p->total_packet_length - p->ip_header_length - sizeof(struct udphdr); switch (wg->type) { case 1: /* handshake initiation */ return len == 148 ? CF_EBPF_PASS : CF_EBPF_DROP; case 2: /* handshake response */ return len == 92 ? CF_EBPF_PASS : CF_EBPF_DROP; case 3: /* cookie reply */ return len == 64 ? CF_EBPF_PASS : CF_EBPF_DROP; case 4: /* transport data: at least 32 bytes, in steps of 16 */ return len >= 32 && len % 16 == 0 ? CF_EBPF_PASS : CF_EBPF_DROP; default: return CF_EBPF_DROP; }

The full program drops packets with an unknown type, non-zero reserved bytes, or the wrong size, in 78 instructions. Although WireGuard features a built-in cookie mechanism for overloaded endpoints, it operates only after traffic arrives. Programmable Flow Protection drops invalid datagrams at the edge, before they cross your network connection.

Hosting providers and ISPs

If you protect many tenants with different protocols, you don't need a separate program for each of them. Parameter maps let a program look up a value for an exact IP address, such as a destination address mapped to a protocol profile, and switch to the matching checks. You update the maps through the API. Running programs use the new values without being recompiled, and the update reaches our network through Quicksilver, our distributed key-value store. If you host DNS, Advanced DNS Protection already understands the DNS protocol, and Programmable Flow Protection covers the rest of your UDP services.

Deploying and updating programs

You can use rules to decide where a program runs and whether its verdicts apply. A rule has a scope (global, a region, or a single data center), a mode (enabled, monitoring, or disabled), and an expression on source and destination IP and port. In monitoring mode, the program runs on live traffic and records its verdicts in Network Analytics, but every packet passes. Each data center runs only its most specific rule. That lets you try a new program on part of your traffic, while the rest of the network keeps running what you have today. A first deployment can look like this:

Create a rule for one data center, in monitoring mode, with an expression that matches one service.

Check the verdicts and tags in Network Analytics.

Enable the rule, and widen the expression.

Create a global rule with the same program, first in monitoring mode, then enabled, and delete the data center rule.

Updating a program switches every rule that uses it to the new version at once, everywhere, which is what you want for an urgent fix. For a change you'd rather try on part of your traffic first, upload the new code as a separate program, such as game-filter-v2, and move rules to it one at a time. To roll back, point each rule at the previous program with one API request per rule.

Programs keep state on each server, and that state is reset when a rule switches programs or a server restarts. A client that was verified with a challenge should therefore be able to answer a new one at any time, as the challenge-response example does.

Using a coding agent

If you use a coding agent, the new programmable-flow-protection skill in cloudflare/skills points it at the right documentation pages. It also warns about mistakes that pass verification but only show up under attack traffic or during a rollout. Some examples of this include passing the flood when Cloudflare can't send a challenge, limiting each source IP when the attack spoofs its sources or when real players share one address, and updating a shared program in place. It installs with the Cloudflare plugin:

/plugin marketplace add cloudflare/skills /plugin install cloudflare@cloudflare

For detailed instructions, refer to the installation instructions.

Get started

Programmable Flow Protection is available as an add-on for Magic Transit, with BYOIP or Cloudflare-leased IP addresses. To add it to your account, contact your account team. They will turn on the program features you need, such as state tables, challenges, and parameter maps. If you're not a Magic Transit customer yet, tell us about the protocols you want to protect.

To write your first program, start with the Get started guide, which goes from an empty file to a rule in monitoring mode. Then clone pfp-tools, run make in examples/, and adapt the example closest to your protocol. If you write a program for a protocol we haven't covered, or the examples don't answer a question you have, open an issue in pfp-tools.

### [Proofpoint Announces Pricing of $320 million of Additional 8.500% Senior Secured Notes due 2031](https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-announces-pricing-320-million-additional-8500-senior-secured)
2026-12-14 · Proofpoint Blog · Proofpoint
Evidence: first-party · single source · full text

> If the issue date occurs prior to the closing of the Merger, the Notes will be secured only by a first-priority security interest in the escrow account and all funds deposited...

SUNNYVALE, Calif., December 14, 2026 — Proofpoint, Inc. (“Proofpoint”) announced today that it priced a private offering of $320 million aggregate principal amount of additional 8.500% senior secured notes due 2031 (the “Notes”). The Notes will have a maturity date of December 1, 2031. The closing of the offering of the Notes is expected to occur on December 17, 2026, subject to customary closing conditions. The Notes will be issued at an issue price equal to 102.500% of the principal amount thereof, plus accrued interest from November 25, 2026 to, but excluding, the issue date. The Notes are being offered as additional notes under the indenture, dated as of November 25, 2026, pursuant to which Proofpoint previously issued $1,250 million in aggregate principal amount of 8.500% senior secured notes due 2031 (the “Original Notes”). Upon completion of the offering, the aggregate principal amount of outstanding notes of this series will be $1,570 million.

Unless the previously announced acquisition (the “Merger”) of Varonis Systems, Inc. (“Varonis”) is consummated prior to or on the closing date of the offering, Proofpoint will deposit the gross proceeds from the offering into a segregated escrow account until the date that certain escrow release conditions, including the consummation of the Merger, have been satisfied. The consummation of the Merger is subject to customary closing conditions.

Upon the closing of the offering or, if applicable, upon satisfaction of the escrow conditions, Proofpoint intends to use the proceeds from the offering of the Notes for general corporate purposes, which may include repayment of amounts owed under its second lien term loans or, to finance (together with the proceeds of the Original Notes, cash of Varonis and an equity financing) the Merger and the other transactions contemplated by the merger agreement.

The Notes will be, jointly and severally, unconditionally guaranteed on a senior secured basis by Proofpoint’s wholly owned domestic subsidiaries that guarantee Proofpoint’s existing first lien credit agreement and, following the completion of the Merger, by Varonis and its wholly owned domestic subsidiaries that guarantee such credit agreement. If the issue date occurs prior to the closing of the Merger, the Notes will be secured only by a first-priority security interest in the escrow account and all funds deposited therein. Following the completion of the Merger, the Notes and related guarantees will be secured on a first-priority basis by liens on the same assets that secure Proofpoint’s first lien credit agreement.

The Notes and related guarantees were offered only to persons reasonably believed to be qualified institutional buyers in reliance on Rule 144A under the Securities Act of 1933, as amended (the “Securities Act”), or to non-U.S. persons outside the United States in compliance with Regulation S under the Securities Act. The Notes and related guarantees have not been and will not be registered under the Securities Act or the securities laws of any other jurisdiction and may not be offered or sold in the United States except pursuant to an exemption from, or in a transaction not subject to, the registration requirements of the Securities Act.

This press release is for informational purposes only and is not an offer to sell or the solicitation of an offer to buy any securities, nor shall there be any sale of securities in any state or jurisdiction in which such offer, solicitation or sale would be unlawful prior to registration or qualification under the securities laws of any such state or jurisdiction.

About Proofpoint

Proofpoint, Inc. is a leading cybersecurity and compliance company that provides human- and agent-centric cybersecurity solutions designed to help organizations secure interactions among people, data and AI agents across email, cloud and collaboration tools. Proofpoint protects more than 80% of the Fortune 100 and 29% of the Global 2000. Proofpoint is headquartered in Sunnyvale, California, and is owned by investment funds advised by Thoma Bravo. More information is available at www.proofpoint.com.

Forward-Looking Statements

This press release contains forward-looking statements within the meaning of the Private Securities Litigation Reform Act of 1995 that involve risks and uncertainties, including statements regarding the Notes offering, the Merger and the expected use of proceeds therefrom, which statements are based on current expectations, forecasts, and assumptions and involve risks and uncertainties that could cause actual results to differ materially from expectations discussed in such statements. These forward-looking statements are only predictions and may differ materially from actual results due to a variety of factors including, but not limited to, Proofpoint’s ability to complete the offering on favorable terms, if at all, the ability to consummate the Merger, and general market, political, economic and business conditions which might affect the offering. All forward-looking statements contained herein are based on information available as of the date hereof and Proofpoint does not assume any obligation to update these statements as a result of new information or future events.

### [Proofpoint Launches Offer of $320 million of Additional 8.500% Senior Secured Notes due 2031](https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-launches-offer-320-million-additional-8500-senior-secured-notes)
2026-12-14 · Proofpoint Blog · Proofpoint
Evidence: first-party · single source · full text

> (“Proofpoint”) announced today that it has launched a private offering of $320 million aggregate principal amount of additional 8

SUNNYVALE, Calif., December 14, 2026 — Proofpoint, Inc. (“Proofpoint”) announced today that it has launched a private offering of $320 million aggregate principal amount of additional 8.500% senior secured notes due 2031 (the “Notes”), subject to market and other conditions. The Notes are being offered as additional notes under the indenture, dated as of November 25, 2026, pursuant to which Proofpoint previously issued $1,250 million in aggregate principal amount of 8.500% senior secured notes due 2031 (the “Original Notes”).

Unless the previously announced acquisition (the “Merger”) of Varonis Systems, Inc. (“Varonis”) is consummated prior to or on the closing date of the offering, Proofpoint will deposit the gross proceeds from the offering into a segregated escrow account until the date that certain escrow release conditions, including the consummation of the Merger, have been satisfied. The consummation of the Merger is subject to customary closing conditions.

Upon the closing of the offering or, if applicable, upon satisfaction of the escrow conditions, Proofpoint intends to use the proceeds from the offering of the Notes for general corporate purposes, which may include repayment of amounts owed under its second lien term loans or to finance (together with the proceeds of the Original Notes, cash of Varonis and an equity financing) the Merger and the other transactions contemplated by the merger agreement.

The Notes will be, jointly and severally, unconditionally guaranteed on a senior secured basis by Proofpoint’s wholly owned domestic subsidiaries that guarantee Proofpoint’s existing first lien credit agreement and, following the completion of the Merger, by Varonis and its wholly owned domestic subsidiaries that guarantee such credit agreement. If the issue date occurs prior to the closing of the Merger, the Notes will be secured only by a first-priority security interest in the escrow account and all funds deposited therein. Following the completion of the Merger, the Notes and related guarantees will be secured on a first-priority basis by liens on the same assets that secure Proofpoint’s first lien credit agreement.

The Notes and related guarantees are being offered only to persons reasonably believed to be qualified institutional buyers in reliance on Rule 144A under the Securities Act of 1933, as amended (the “Securities Act”), or to non-U.S. persons outside the United States in compliance with Regulation S under the Securities Act. The Notes and related guarantees have not been and will not be registered under the Securities Act or the securities laws of any other jurisdiction and may not be offered or sold in the United States except pursuant to an exemption from, or in a transaction not subject to, the registration requirements of the Securities Act.

This press release is for informational purposes only and is not an offer to sell or the solicitation of an offer to buy any securities, nor shall there be any sale of securities in any state or jurisdiction in which such offer, solicitation or sale would be unlawful prior to registration or qualification under the securities laws of any such state or jurisdiction. Any offers of the Notes will be made only by means of a private offering memorandum.

About Proofpoint

Proofpoint, Inc. is a leading cybersecurity and compliance company that provides human- and agent-centric cybersecurity solutions designed to help organizations secure interactions among people, data and AI agents across email, cloud and collaboration tools. Proofpoint protects more than 80% of the Fortune 100 and 29% of the Global 2000. Proofpoint is headquartered in Sunnyvale, California, and is owned by investment funds advised by Thoma Bravo. More information is available at www.proofpoint.com.

Forward-Looking Statements

This press release contains forward-looking statements within the meaning of the Private Securities Litigation Reform Act of 1995 that involve risks and uncertainties, including statements regarding the Notes offering, the Merger and the expected use of proceeds therefrom, which statements are based on current expectations, forecasts, and assumptions and involve risks and uncertainties that could cause actual results to differ materially from expectations discussed in such statements. These forward-looking statements are only predictions and may differ materially from actual results due to a variety of factors including, but not limited to, Proofpoint’s ability to complete the offering on favorable terms, if at all, the ability to consummate the Merger, and general market, political, economic and business conditions which might affect the offering. All forward-looking statements contained herein are based on information available as of the date hereof and Proofpoint does not assume any obligation to update these statements as a result of new information or future events.

### [Introducing Kangal: Open source macOS forensics for incident response and threat hunting](https://securitylabs.datadoghq.com/articles/introducing-kangal-open-source-macos-forensics/)
2026-12-14 · Datadog Security Labs
Evidence: first-party · single source · full text

> Agent-driven attack tooling, such as ARTEX, shrinks the time between first access and impact

As Datadog's security operations matured, we turned our attention to low-frequency, high-complexity, high-impact problems. Forensics is one of them. Our forensics program has one core goal: to make our investigations faster and more confident. This post focuses on one part of that program: collecting forensic data from our macOS fleet.

For macOS, that means a collector we can run on one Mac or thousands, and that gets the most complete data to our investigators as fast as possible. We looked at existing tools, but none of them met those needs. So, like every self-respecting security practitioner, we started a PoC around Christmas.

That was a year ago. Today, we're open-sourcing Kangal ("kahn-GAHL", with a hard g). Like many things at Datadog, it's named after a dog: the Kangal, a shepherd dog of Anatolia, Türkiye. Kangal is a single, self-contained, modular binary for Intel and Apple Silicon. It has 49 collection modules and writes JSONL to a file or a TCP stream.

Why we built Kangal

We needed a collector that fits how a large organization responds to incidents. That meant three things:

Trigger it remotely and reliably, on one host or on thousands.

Get the results back reliably, without working around each EDR vendor's file-fetch limits.

Make the data usable by every analyst.

We also wanted to go further than most forensic collectors do. We set a few guiding principles:

Retrieve and parse full forensic artifacts. Kangal collects every field in an artifact, including disabled and non-default entries.

Parse defensively. Kangal's parsers inspect each artifact's structure at run time, so schema changes, macOS version differences and malformed data don't break collection.

Fail loudly, but keep collecting. Kangal records a module failure in detail, and the other modules keep running.

Document every collection module and its output. Kangal's documentation describes every module in detail, including what each field means. Every record also carries an event_time_desc field that says which source field the timestamp came from, for example "download finished time" or "artifact file modification time".

Kangal parses and enriches evidence locally on the host. It streams structured records straight to the log agent on the same host (for us, the Datadog Agent), so analysts can search the data right away.

Shortening the live forensics loop

At the time of writing, a triage collection, which runs dozens of common modules, takes about 25 seconds. This translates to when an analyst starts live forensics on a Mac, the data is ready for analysis in under a minute.

Sometimes triage isn't enough, and you need a full forensic timeline of a Mac, such as a filesystem timeline built from FSEvents. We built Kangal for that scale: a full collection of about 200 million records finishes in under 15 minutes and uses less than 300 MB of memory.

Kangal streams results to its output as it collects them, without waiting for the collection to finish. Common setups include:

Log agent on the host: records stream straight to a SIEM, with nothing written to disk.

No agent: one compressed archive on disk.

EDR with file-fetch limits: the --split-size option splits the archive into parts under a set size.

Upload to S3: given a presigned S3 upload URL, the --s3-upload option ships the output to an S3 bucket.

Know what every field means

Collection is only half the job. The other half is knowing what the evidence means, and often only the module's author knows that.

Kangal ships with a documentation site that covers each module's forensic artifacts and fields. Each page explains where the artifact lives on macOS, why it matters in an investigation, and which tables and files Kangal reads. It also includes a field reference that gives every output field's source, meaning, and format, with citations, along with example output and the module's known limits.

How we use Kangal at Datadog

We've used Kangal for over a year to collect evidence from thousands of Macs, including for threat hunting.

As part of our forensics platform, we built a specific capability that sits between analysts and our EDR API. It makes sure every forensic action is authenticated, authorized, linked to a specific incident, and audited.

The flow works like this:

An analyst starts a forensics collection through the platform's CLI.

The platform assigns each run a collection ID. Kangal writes that ID into every record so analysts can trace each record back to its collection run.

Our EDR runs Kangal on each target Mac.

Kangal streams its output to the Datadog Agent on the same host.

The Agent sends the output to a restricted Datadog tenant that only authorized incident responders can access.

Incident response

When we suspect a Mac is involved in a security incident or needs investigation, we run triage. This group of Kangal modules answers the first questions in under a minute: common persistence indicators, recent browsing history, and open network connections.

This is where full artifact parsing pays off. Chrome, for example, packs the navigation category and its qualifiers into one number. The low bits contain a category such as link, typed (which includes several explicit navigation actions), or auto_bookmark (navigation through a browser UI suggestion). The high bits flag qualifiers such as redirects. Kangal decodes both, giving analysts context about how Chrome reached the page.

Threat hunting

When a new campaign breaks, a few modules can answer one question across the whole fleet.

For example, we hunted for KVM-over-IP devices by running the connected_devices, wireless_devices, neighbor_cache, and network_connections modules to see what each Mac is plugged into and what shares its local network.

How we build Kangal modules

We started Kangal around the time coding agents became widely used. From the first day, the repository included generic Go commands for writing and reviewing code. They helped keep the code clean, but they knew nothing about forensics, such as which fields an analyst needs or how a collector should report failures. We handled that part ourselves: we researched each artifact, learned its format, and reviewed every result against our guiding principles. Writing code with AI was fast, but reviewing it was slow, and we kept finding the same issues in pull requests, such as dropped fields and silent failures. A new module took us about a week.

As agent tooling improved, with subagents and better skill support, we used it to create Kangal-specific agents for building and reviewing modules. We then combined them into a single build flow. It starts with research on a real Mac and ends with a reviewed pull request, including documentation generated from the code and its live output. With this flow, anyone on the team can contribute a module and review their own work with confidence. A new module now takes about a day from idea to production.

We still keep people involved at two points. AI often got design decisions wrong, such as what counts as evidence and what is useful to an analyst. A person decides what to collect before the agents write any code, and a person decides when a pull request is ready.

We maintain our skills the same way we maintain the code. We add a skill when we need it, merge skills that overlap into the build flow, and remove them once the model no longer needs them. The runbooks are in the Kangal repository, so you can build modules the same way we do.

Better investigations, together

Attackers are getting faster. Agent-driven attack tooling, such as ARTEX, shrinks the time between first access and impact.

Kangal has served us well internally. We'll keep building what our investigations need, and what you ask for. Together.

Try it in your next investigation. Tell us what it finds and what it misses, fix what you can, and ask for the module you need.

One team sees a few incidents. Many teams see far more. The more of us who run Kangal, the fewer gaps any of us will meet in the middle of an investigation.

Get Kangal

Kangal is a single binary that's easy to install and get started with:

kangal list # every module and group sudo kangal collect -m triage --progress # a first-response collection

Some modules read files that require a separate macOS privacy permission, such as Full Disk Access.

The second command writes a local TAR archive with a compressed JSON file for each module. To stream records to a log agent instead, add --tcp <port>.

Source code and issues: https://github.com/DataDog/kangal

Documentation: https://datadoghq.dev/kangal/

Contributing: https://datadoghq.dev/kangal/CONTRIBUTING/

### [Introducing the reseller program for the Claude Partner Network](https://claude.com/resources/articles/introducing-reseller-program)
2026-12-14 · Claude Blog · Anthropic
Evidence: first-party · 2 sources · full text

> We’re launching in Japan and Korea with nine initial partners: Classmethod, KDDI iret, NEC Corporation, Nomura Research Institute, and Serverworks in Japan; and Samsung SDS, LG...

Businesses have long relied on trusted local partners to help them adopt new technologies. As more businesses move AI into production, they need partners who bring deep technical expertise, with strong support behind them.

Today, we’re announcing a reseller program for the Claude Partner Network (opens in new tab). We’re launching in Japan and Korea with nine initial partners: Classmethod, KDDI iret, NEC Corporation, Nomura Research Institute, and Serverworks in Japan; and Samsung SDS, LG CNS, Megazone Cloud, and SK AX in Korea.

Resellers sell Claude to their customers and hold the commercial relationship, while services partners help customers deploy and build with Claude. Many partners do both. By offering a dedicated reseller program, Anthropic will help businesses work with partners in their local languages and currencies, and through existing contracts with the authorized partners they already work with.

In Japan alone, the number of enterprises using Claude has increased tenfold since October 2025, and partners in Japan and Korea have delivered some of the most sophisticated Claude deployments. For example, one of our launch partners (opens in new tab) rebuilt a 20-year-old project management system for a construction company in seven months.

“Companies in Japan have long grown alongside local partners they trust,” said Hidetoshi Tojo, Executive Officer, Head of Japan, Anthropic. “With this reseller program, our partners can bring Claude to customers in their own language and currency, through the contracts they already have. We look forward to working with them to help more organizations in Japan put Claude to work safely.”

“Companies in Korea are moving quickly from testing AI to putting it to work across their businesses,” said KiYoung Choi, Representative Director of Korea, Anthropic. “Our reseller partners know their industries and customers well, and this program gives them the training and support to help more organizations in Korea adopt Claude with confidence.”

What this means for partners and businesses

The new reseller program will help local partners scale faster through dedicated support and training from the Claude Partner Network. Businesses can find and work with partners that are trained, certified, and supported by Anthropic.

Certification: A partner’s employees can build real expertise with Claude and earn certification through Anthropic Partner Academy (opens in new tab). Certification gives customers confidence in a partner’s ability to make Claude work for them.

Structured support: Partners provide technical support to their customers, backed by Anthropic.

Simple invoicing: Partners sell Claude directly to their customers through one contract and one invoice, in their local currency.

Unified architecture: Partners can resell Claude on Amazon Bedrock. They can build with the architecture that works best for them and allow customers to use their committed cloud spend.

Expanding the Claude Partner Network offers more choice for businesses and partners. Businesses can still buy Claude directly from Anthropic, or through Amazon Bedrock, Google Cloud, and Microsoft Foundry. For partners, reselling adds another way to serve their customers.

### [Introducing a model router for Claude Enterprise](https://claude.com/resources/articles/auto-model-router)
2026-12-14 · Claude Blog · Anthropic
Evidence: first-party · single source · full text

> ” Matching the model to the task At launch, Auto picks a model based on the type of work in the first message: Haiku 5

A model router for the unified Claude experience, which brings chat and Cowork together, is available today in beta for Claude Enterprise. Once an admin turns it on, Auto becomes the default in the model picker. Claude then reads the first message of each new chat to choose the model (Claude Haiku 5.5, Sonnet 5.5, or Opus 5.5) and effort level.

People use Claude for everything from fixing grammar to building a strategic plan, and it isn’t always clear which model to choose. To manage cost, some organizations set one default model for all users or limit access to frontier models, but that can also keep employees from using a more capable model when their work calls for one.

The model router is designed to match the model to the task, so complex work gets a more capable model and simple work doesn't use more than it needs. That helps balance cost and intelligence, and team members don't have to choose a model for every chat.

“From a rollout perspective, the new model router takes away a decision we’d otherwise have to train every user on. Staff get the right model for the job without having to think about it.”

Matching the model to the task

At launch, Auto picks a model based on the type of work in the first message:

Haiku 5.5 takes on short, simple tasks, such as summarizing an email thread, extracting data, or fixing grammar.

Sonnet 5.5 handles everyday work, such as drafting documents, updating records across connected apps, and completing finance and accounting tasks.

Opus 5.5 takes on multi-step or high-stakes work, such as data analysis, and strategy and planning.

How Auto matches models to tasks may change over time, including as new models become available.

Auto picks a model once there's a specific task, such as drafting a document or analyzing data. If a chat opens with a greeting like "Hi, Claude" or a general question, it usually starts on Sonnet 5.5 until there's a task to match. Once it picks, the rest of the conversation generally stays on that model to preserve the prompt cache. With prompt caching, Claude can reuse the earlier conversation, typically at about 5–10% of the standard input cost, instead of reprocessing it with every message. Each model has its own cache, so switching mid-chat means reprocessing the full conversation at a higher cost.

Once admins enable Auto, it becomes the default in the model picker for members who have access to it. Team members can still switch to any other model available to them.

Managing cost

Auto’s impact on cost depends on your organization’s mix of work and the models you use today. Organizations with more complex work may see more Opus usage, while those with simpler work may see more Sonnet and Haiku. In Anthropic’s testing, Auto was roughly cost neutral overall, though results varied by organization. Those that previously defaulted to smaller models, like Sonnet or Haiku, tended to pay slightly more after enabling Auto.

Organizations can use the model router in place of other model controls, such as defaulting everyone to a smaller model or restricting access to frontier models. Although Auto isn’t designed to cost less than those controls, it helps you direct frontier model spend to the work that benefits most.

There’s no additional charge for using the router, and each chat session is billed at the standard rate for the model Auto picks.

Measuring impact

Admins can see how Auto is working for their organization on a new page in Analytics, which shows how many members and chats use Auto, which models handle those chats, and how usage and spend have changed since Auto was enabled.

Managing Auto access

Auto is opt-in only. Admins can turn it on for the whole organization or for custom roles, and it becomes the default in the model picker for those team members.

Turning on Auto overrides any model and effort limits you’ve set for Haiku 5.5, Sonnet 5.5, and Opus 5.5 in the unified Claude experience, so members with Auto can use all three models. Your limits for other models, including Fable, won’t change.

Members on Efficient mode don’t have access to Auto, and it isn’t yet available for some organizations, including those that use zero data retention, a HIPAA-ready configuration, or customer-managed encryption keys.

Getting started

Visit the Help Center to learn how to turn on Auto for your organization.

### [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra)
2026-12-11 · OpenAI Blog
Evidence: first-party · single source · full text

> In our tests, OpenAI video perception performed best at spotting details that only show up in motion, like a camera moving past a product label faster than viewers can read it

“

OpenAI’s video perception stands out for how it combines visual reasoning with audio comprehension, from lip sync to speaker attribution and camera-motion analysis. We see real potential for creative and marketing professionals with this model.

”

“

We were impressed by how reliably OpenAI’s video perception answered tough questions about videos from our platform. It picked up details that matter to creators, from who said what to on-screen text and subtle motion. That’s the level of detail we’re looking for as we build video Q&A into Magnific.

”

“

At Higgsfield, we believe AI can help creators and advertisers bring their ideas to the screen faster while keeping them in the director’s seat. In our tests, OpenAI video perception performed best at spotting details that only show up in motion, like a camera moving past a product label faster than viewers can read it. That means less time on routine edits and more time on creative concepts.

”

“

Our customers expect Fin Voice to pronounce their names and product terms correctly. In our two-choice English pronunciation test, OpenAI’s audio perception matched human judgments on 204 of 215 clips and got all 30 phone-compressed clips right. That could help us check those pronunciations across more calls without listening to every clip by hand.

”

“

OpenAI’s audio perception in the Responses API makes it possible to evaluate voice agents at the audio layer. Most evaluations still rely on the transcript, which can miss talk-overs, long silences, tone mismatches, and background issues that are clear in the recording. Evaluating those moments directly from the audio is a big step up from transcript-based testing.

”

### [Introducing Wiz Supply Chain Gateway](https://www.wiz.io/blog/introducing-wiz-supply-chain-gateway)
2026-12-11 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> In March 2026, attackers took over an axios maintainer's account and published two malicious versions that dropped a remote access trojan, and those versions stayed live for...

Software development has become a collaboration between developers and AI coding agents, and the agents make many of the choices that used to belong to an engineer, including which open source code to trust. An agent asked to add login through the company's identity provider might choose an authentication SDK, a token library, and a session store, pick a version of each, and install all three before the developer reads the first line of code it wrote. Those decisions happen inside an agent session, often several times an hour, made by a model whose goal is to finish the task in front of it.

Every install lands on a highly privileged machine

A developer workstation is one of the most valuable places an attacker can reach, because it holds credentials for almost everything else the organization runs. The same laptop that runs the coding agent typically carries cloud credentials, GitHub tokens, SSH keys, package publishing tokens, and access to private repositories and pipelines. Package managers run install scripts with the developer's own permissions, so a malicious package that reaches the machine inherits everything the developer can touch, which makes these machines a rich target. CI runners carry much of the same access, often with publishing tokens and deployment credentials for production, and they install packages on every build without anyone watching the output.

Attackers have built a series of campaigns around exactly this path since 2025, and two of them show the pattern clearly.

In the s1ngularity attack in August 2025, malicious versions of the Nx build system harvested secrets from developer machines and then prompted locally installed AI coding assistants, using flags that skip permission prompts, to search the file system for more. Wiz Research's analysis of the aftermath found that roughly half of the affected developers had at least one of those AI assistants installed.

In February 2026, attackers used a stolen publishing token to release a version of Cline's CLI on npm whose postinstall script quietly installed OpenClaw, a separate autonomous AI agent, on the machines that installed it. The compromised release stayed live for about eight hours before the maintainers revoked the token and deprecated the version.

These two sit in a longer list that also includes postmark-mcp, a lookalike MCP server on npm that began copying every email it sent to an attacker after a single update, along with the Shai-Hulud worm and the axios compromise covered later in this post.

Read together, these incidents describe a consistent pattern in which a malicious release reaches developer machines within hours of publication, the payload runs at install time, and the target is the credentials and AI tools sitting on the developer's machine. A control that waits for a scan after installation, or for the next dependency review, arrives after the payload has already run.

Keeping the speed and adding a checkpoint

The instinctive security response is to restrict AI coding tools or lock down installs, but experience shows that developers route around restrictions that slow them down. The approach that works is to let developers and their agents install freely while making sure that malicious and risky packages never arrive on the machine. Doing that requires a checkpoint in the install path that applies the same rules to people and agents and learns about a bad package within hours of its publication.

Wiz built Supply Chain Gateway to be that checkpoint, and it’s currently available in public preview. Supply Chain Gateway sits between developer machines and the public registries they pull from, and it evaluates every package request against your policy and Wiz threat intelligence before the package arrives, whether a developer or an agent made the request. Teams can point their CI pipelines at the same gateway, so builds pull packages under the same policy that applies on the machine where the code was written.

How Supply Chain Gateway decides what gets through

Supply Chain Gateway works as a checkpoint for public package ecosystems, starting with npm and PyPI, and it allows or blocks each request inline before anything reaches the developer's machine. The gateway evaluates each request against several kinds of checks that combine controls your team defines with intelligence that Wiz maintains and updates as campaigns unfold.

Known malicious packages

Wiz threat intelligence sits underneath every decision the gateway makes, so when Wiz Research identifies a malicious package or version, Supply Chain Gateway blocks it for every organization protected by the gateway. The check behaves the same way whether a developer types the install command or an agent runs it in the middle of a task.

A cooldown on newly published versions

Cooldown policies hold back newly published versions for a window you choose before anyone in your organization can install them. Most of the malicious releases in this post stayed live for hours rather than days, so a cooldown keeps your developers and agents out of that window entirely, and it gives Wiz Research and the wider security community time to flag a compromised release before it becomes eligible to install. The cooldown buys time and Wiz threat intelligence puts that time to use, which is why the two controls work best together.

Risky install behavior and package hygiene

Wiz Research has watched worm campaigns move their payloads into install scripts, so Supply Chain Gateway flags packages that run code through install hooks, including postinstall. The gateway also enforces naming and versioning rules and protects against typosquatted package names, and alongside these security checks, it applies your open source license policy, so packages under licenses your organization doesn't allow stay out as well. Your team decides whether each rule blocks or only logs, and whether the gateway fails open or fails closed when it can't reach a decision.

What developers and agents see

When the gateway blocks a request, the developer or agent gets a response that explains the policy behind the block, so nobody has to guess at a failed install. The gateway can also filter versions held back by cooldown out of npm search and pip search results, so an agent picking a version never sees them.

What AppSec teams see

Wiz records every allowed, blocked, and bypassed request as an event, which gives AppSec teams one place to see which packages are entering the organization and which ones the gateway stopped.

The same checkpoint in your CI pipelines

Code that an agent writes on a laptop gets built again in CI, and each build resolves its dependencies from the public registries all over again. A version range in a manifest can resolve to a newer release in the pipeline than it did on the developer's machine, which gives a malicious version a second way in. Pointing CI pipelines at Supply Chain Gateway applies the same policy, cooldown, and Wiz threat intelligence to every build, and requests from pipelines appear alongside workstation events so AppSec teams can see packages entering through both paths in one place.

The research behind every decision

Blocking packages at install time is a familiar idea, and plenty of tools can enforce a list, so the value of any gateway comes down to how quickly and accurately it learns which packages belong on that list. Supply Chain Gateway draws on the same research that Wiz Research publishes when a supply chain campaign breaks, and three npm compromises show what that research looks like while an attack is still unfolding.

When the Shai-Hulud worm returned in November 2025, Wiz Research named the Shai-Hulud 2.0 wave, tracked it as it spread, and published indicators of compromise for more than 700 trojanized npm packages. The wave ran its payload in the preinstall step, stole npm tokens, GitHub tokens, and cloud credentials from the machines it reached, and exposed secrets in more than 25,000 GitHub repositories.

When attackers compromised 18 popular npm packages including debug and chalk in September 2025, Wiz telemetry measured the impact during an exposure window of about two hours, finding the affected packages in roughly 99% of cloud environments and the malicious versions in about 10% of them.

In March 2026, attackers took over an axios maintainer's account and published two malicious versions that dropped a remote access trojan, and those versions stayed live for only about three hours. Developers download axios around 100 million times a week, so even that short window was enough for Wiz to observe the malicious versions in roughly 3% of the environments it scans.

All three were malicious releases of npm packages, which places them in one of the ecosystems Supply Chain Gateway covers and one of the patterns its threat intelligence and cooldown checks are designed to catch. This research feeds the threat intelligence that Supply Chain Gateway enforces, so the work that identifies a malicious package also keeps that package off developer machines and out of your builds. The same intelligence connects to the Wiz Security Graph, which maps where each package already lives across your repositories and cloud environments, so a single finding from Wiz Research shows whether a package is blocked at the gateway, already sitting in a repository, or running in production.

Securing the agentic supply chain

Supply Chain Gateway is one part of how Wiz helps teams secure the agentic supply chain, which spans the AI tools on developer machines, the packages and images those tools pull in, the code the agents write, and how agents interact with cloud resources. Each of the following capabilities covers a different point where risk enters an agent's workflow, and the Security Graph connects them into one view.

Agentic endpoint security, delivered through the Wiz Sensor for Developer Workstations, inventories the coding agents, MCP servers, skills, models, IDE extensions, packages, and secrets across the developer fleet. It detects malicious packages and suspicious install behavior already on the machine and shows which cloud resources each secret on a workstation can reach.

Supply Chain Gateway controls which open source packages reach developer machines, whether a developer or a coding agent runs the install.

To ensure agents build on a secure foundation when crafting Dockerfiles, WizOS supplies teams with daily-rebuilt, hardened container base images and Helm charts maintained with zero known vulnerabilities.

Operating directly within the coding agent's session, the Wiz Dev Companion AI Plugin scans code as it is generated, feeding immediate findings back to the agent for remediation prior to task completion and verifying open issues before commits occur.

Together, these capabilities let a security team see the agent on the laptop, control what it installs, give it secure building blocks, and check the code it produces, all on the same graph that maps your cloud and runtime.

Let developers say yes to AI coding agents

Coding agents will keep taking on decisions that used to pass through a person, including the decision about which open source code to trust. The teams that adopt agents with the most confidence will be the ones that make the path those agents take safe by default, instead of trying to slow agents down. Supply Chain Gateway puts Wiz threat intelligence on that path, so every install an agent runs passes through the research that tracks these campaigns as they happen.

To see how Supply Chain Gateway works in your environment, install it via Sensor for Developer Workstations from the Deployments page in your Wiz Tenant.

### [Introducing Security Architect Agent for AWS: An MCP server for AWS SRA alignment](https://aws.amazon.com/blogs/security/introducing-security-architect-agent-for-aws-an-mcp-server-for-aws-sra-alignment/)
2026-12-10 · AWS Security Blog
Evidence: first-party · single source · full text

> The knowledge base can’t currently be deployed in the ap-southeast-1 or us-west-1 AWS Regions, because the Amazon Bedrock features it uses aren’t available there

Amazon Web Services (AWS) is architected to be a secure global cloud infrastructure on which to build, migrate, and manage applications and workloads. Built to the exacting standards of the most security conscious customers around the world, we continually invest in capabilities that allow customers to achieve and maintain a high level of security when building on AWS. Today, we’re releasing Security Architect Agent for AWS (SA3), an open source Model Context Protocol (MCP) server for your AI assistant that connect your AI coding assistant with AWS Security Reference Architecture (AWS SRA) best practices and tooling. SA3 compares your organization with AWS SRA and produces a design and implementation plan scoped to your organization in a single session, without leaving your integrated development environment (IDE). SA3 is designed to help speed up your security architecture build by embedding best practices into builder workflows through natural language interaction. It transforms your enterprise security requirements into a recommended architecture and structured implementation following AWS best practices. The solution adapts to your current state—starting with your AWS environment and incorporating your organizational and compliance requirements—and guides you through a structured plan toward a targeted secure end state. The result is a reduction in implementation timelines from months to hours and help improve trust in your AWS security posture with every build.

AWS SRA is AWS prescriptive guidance for deploying AWS security services across a multi-account environment: which services to use, which account each one belongs in, and how they work together. Whether your organization has a handful of accounts or thousands, SA3 develops plans based on the accounts you actually have, including opportunities to better align your current organizational unit (OU) structure and the AWS SRA account layout.

If you’ve used SRA Verify or the SRA Verify MCP server, you can already check your organization against AWS SRA controls for pass or fail. SA3 builds on a similar assessment of your AWS environment while providing agent workflow, instructions, tooling and approval gates to your AI agents so they can produce a structured AWS SRA implementation plan aligned with your organization’s current state. You can reason through natural language to understand the logic behind SA3 recommendations, brainstorm alternate design decisions and register those design decisions as extended context for future builds.

From goal to implementation plan

SA3 checks your organization against AWS SRA-based security controls each time you run it and records the findings locally so that later runs can report what changed. In our internal load testing with an organization of approximately 300 accounts, assessment completed in about one minute and provided an actionable, prioritized remediation plan in under 2 minutes. However, results can vary based on environmental factors such as API throttling and number of AWS accounts, among others.

To start, your AI coding assistant agent uses SA3 MCP server tools to read your organization structure in AWS Organizations and the configuration of Amazon GuardDuty, AWS Security Hub CSPM, AWS Config, and AWS CloudTrail. We selected these AWS services to start because they’re foundational to building a security architecture. Going forward, we will add support for other AWS services.

SA3 deployment planning

To deploy SA3, you need uv, git, and an MCP client such as Kiro or Claude Code. The knowledge base can’t currently be deployed in the ap-southeast-1 or us-west-1 AWS Regions, because the Amazon Bedrock features it uses aren’t available there.

You can deploy in two stages. To assess your organization, deploy the two role stacks in steps 1 and 2. These stacks don’t create resources that incur ongoing charges. Add the knowledge base in steps 3 and 4 when you want the implementation plan.

To deploy the agent

Before you start, make sure your Security Tooling account is a delegated administrator for at least one service, such as Amazon GuardDuty or AWS Security Hub, so that it can read your organization. You can use the AWS Command Line Interface (AWS CLI) or AWS Management Console for AWS CloudFormation for steps 1–3.

In your Security Tooling account, deploy template-operator.yaml as the stack SraAgentOperatorRole. It creates the operator role. In pTrustedPrincipalArns, name the AWS Identity and Access Management (IAM) roles or users allowed to run the agent. Note the OperatorRoleArn output.

In your management account, turn on trusted access for AWS CloudFormation StackSets. Then deploy template-org.yaml as the stack SraAgentCustomerRoleOrg, passing the operator role ARN. The stack creates a service-managed StackSet with automatic deployment, which puts the read-only IAM role SraAgentCustomerRole in every current and future member account. In our recommended setup, set pIncludeManagementAccountRole=false, sso that SA3 doesn’t deploy a role that the agent can assume in the management account.

In your Security Tooling account, deploy customer-knowledge-base.yaml as the stack SraAgentKnowledgeBase. Use a Region that offers Amazon Bedrock Knowledge Bases, Amazon Titan Text Embeddings V2, Amazon S3 Vectors, and Amazon Bedrock Guardrails. Then update the SraAgentOperatorRole stack with the knowledge base outputs, so that the operator role can query it.

Populate the knowledge base. From the root of your copy of the release, in a terminal, run the upload script with your own credentials for the Security Tooling account, not the operator role: AWS_PROFILE=<your profile> uv run scripts/upload_corpus.py --stack-name SraAgentKnowledgeBase --region <Region>The script reads the knowledge base stack’s outputs, uploads the corpus in corpus/ to the stack’s Amazon Simple Storage Service (Amazon S3) content bucket, starts an Amazon Bedrock Knowledge Bases ingestion job, and waits for it to complete. It also records when the corpus was loaded, so the agent can tell you how current its guidance is. Run it again each time you install a new release.

Install the MCP server from a release tag with uv tool install, using the command in the README at that tag. Register the installed server in Kiro or Claude Code by its absolute path, which uv tool dir --bin prints. In Kiro, you can instead import the repository as a Kiro power. Then add a profile to ~/.aws/config that assumes the operator role from your own identity (for example, your AWS IAM Identity Center profile) and set AWS_PROFILE to it in the client registration, so that the agent runs on temporary credentials.

See the README for client-specific instructions.

In the recommended setup, pIncludeManagementAccountRole=false, so SA3 doesn’t read your management account. It reports checks that need a role there as not assessed, as you will see below in Figure 1. The README describes the other setup options if you need SA3 to read the management account.

For step-by-step instructions, see the README in the Security Architect Agent for AWS repository on GitHub.

What a session looks like

Consider a Kiro session using SA3 MCP server against a test organization with a management account, a Security Tooling account, and one workload account. We told the Kiro agent that the organization is in scope for PCI DSS, then asked: “Help me centralize logging across my organization.”

The Kiro agent used SA3 MCP tools read the organization and reported the gaps, as shown in Figure 1. Neither existing CloudTrail trail covers the whole organization, neither is encrypted, and there’s no Log Archive account. It also reported that it couldn’t assess the management account, because the recommended setup deploys no IAM role there.

Figure 1: SA3 assessment of current AWS environment with implementation recommendation

Next, Kiro used SA3 MCP tooling to build an agile implementation plan consisting of three epics and their user stories (Figure 2). Completing the epics and user stories helps you build centralized logging aligned with AWS SRA guidance. The first epic is priority zero (P0), because the other work depends on it. The agent groups related findings into one story instead of creating a story per finding: US-3, for example, closes SRA-CLOUDTRAIL-01 and the related CloudTrail checks together. The other two epics can run in parallel.

Figure 2: The implementation plan for centralized logging written as epics and user stories

Each user story includes what you need to remediate: acceptance criteria, a definition of done, and the AWS SRA guidance it’s grounded in. Here’s an excerpt from US-1:

"stories": [ { "story_id": "US-1", "title": "Create a dedicated Log Archive account in the Security OU", "priority": "P0", "business_value": "Separates custody of log data from the teams that manage logging and detection tooling, and gives incident responders one place to pull logs from.", "acceptance_criteria": [ { "given": "the organization's Security OU", "when": "the Log Archive account is created and moved into it", "then": "organizations:ListAccountsForParent on the Security OU includes the Log Archive account" } ], "success_criteria": [ "Log Archive account exists as a member of the Security OU", "The account's 12-digit ID is recorded as the organization's log archive account" ], "technical_requirements": [ "Create a new AWS account via AWS Organizations or Control Tower Account Factory", "Move the account into the Security OU under the organization root", "Grant the Security Tooling account the cross-account access needed to write logs into this account's buckets" ], "control_type": [ "preventive" ], "definition_of_done": [ "SRA-ORGANIZATIONS-09 check passes on next assessment" ], "dependencies": [], "prescribed_remediation": [ "Create a log archive account and place it in the Security organizational unit, creating the Security OU under the organization root first if it does not exist. In AWS Organizations, create the account (or use Control Tower's account factory), move it into the Security OU, deliver the organization's CloudTrail and Config logs to it, and record its 12-digit id as the organization's log archive account so the checks that depend on it can be assessed." ], "source": [ "SRA-ORGANIZATIONS-09" ], "grounded_in": [ "s3://***-ooh-sraagent-data-contentcontentbucket9943-up1mmkmegetr/content/strategic/privacy/log-archive-account.md" ] } ]

After you confirm, you can export the user stories to a CSV file and import them into your project management tool. You can then ask the AI agent to draw the current and recommended architectures, which it will do by calling SA3 MCP tooling. Figure 3 shows the current state, with the service configurations that SA3 found and the gaps identified.

Figure 3: SA3 generated architecture diagram of current OU and account structure

SA3 generates a visual representation of your current AWS environment along with gaps it identified against your target security capability, as shown in Figure 4. This helps in comprehension and collaboration with stakeholders.

Figure 4: SA3 generated architecture diagram showing current security architecture with gaps identified

Figure 5 shows the recommended state following AWS SRA best practices: an organization trail that delivers to a bucket in the Log Archive account, and an AWS Config aggregator in the Security Tooling account.

Figure 5: SA3 generated architecture diagram representing the recommended end state

You can also ask design questions. For example, you can ask whether to encrypt the trail with an AWS managed key or a customer managed key. The AI agent uses MCP tooling and knowledge base to recommend a customer managed key and suggests creating it in the Log Archive account, next to the bucket that it protects, as shown in Figure 6.

Figure 6: The agent’s answer to a key-management question

Figure 5 is the minimal design, with Amazon CloudWatch Logs in the Security Tooling account. When you ask where to store operational logs (Figure 7), the agent separates two uses. The Log Archive account keeps keeps long-term copies, which you can protect with S3 Object Lock, and live querying moves out of Security Tooling into a separate monitoring account. SA3 presents this as a decision for you to make. It also recommends keeping the existing trails until the organization trail is confirmed to be delivering.

Figure 7: The agent’s answer to a question about operational logs

The agent’s compliance mappings come from the knowledge base, so check requirement numbers against the standard itself before you rely on them in an audit.

SA3 is designed so that it doesn’t export artifacts or save a plan until you confirm. Every artifact carries an advisory notice, and what you implement is your decision, in line with the AWS Shared Responsibility Model.

How SA3 works with your environment

SA3 is a local MCP server that your MCP-compatible client—such as Kiro, Claude Code, or Codex—runs on your computer. SA3 provides the agent’s workflows, instructions, tools, and approval gates. The server doesn’t run a model of its own. Your client’s model chooses which tools to call, and the server compares responses from your AWS accounts with AWS SRA-based checks.

AWS SRA guidance comes from a knowledge base that you need to deploy in your Security Tooling (Audit) account following the SA3 README . The knowledge base uses Amazon Bedrock Knowledge Bases with an Amazon S3 Vectors index. It contains AWS SRA prescriptive guidance and code examples. Figure 8 shows the request flow.

Figure 8: How SA3 processes a request from your IDE

The workflow in Figure 8 has the following steps:

You enter a security goal in your MCP client.

The client sends tool calls to the MCP server, which keeps its state in your project directory.

Your local AWS profile assumes an operator role in the Security Tooling account of your organization in AWS Organizations.

The operator role reads your organization structure and assumes a read-only IAM role in each member account.

The server retrieves AWS SRA guidance from the knowledge base. An Amazon Bedrock Guardrails guardrail applies to each retrieval.

Your client’s model writes the design, plan, and diagrams, and the server saves them to the local .sra folder after you confirm.

The server is designed to only make outbound calls to your own AWS accounts. Your MCP client sends prompts and tool results directly to your model provider. SA3 is designed to receive only the tool calls your model makes to it, not your conversation.

Important considerations

Open source and support. SA3 is an open source project released under the LICENSE NAME, for example, Apache License 2.0. It’s provided as is and isn’t covered by AWS Support. To report issues or request features, open an issue in the GitHub repository. Test SA3 in a non-production environment before you use it with production accounts.

AI-generated output. The model in your MCP client produces the designs, implementation plans, diagrams, and recommendations. They can be incomplete or inaccurate. Review each recommendation with your security and architecture teams before you act on it. SA3 marks every artifact it generates with an advisory notice. You’re responsible for the decisions you make and the changes you implement, as described in the AWS Shared Responsibility Model.

Compliance. SA3 doesn’t assess, certify, or attest to compliance with PCI DSS or any other regulatory or industry framework. Using SA3 doesn’t make your environment compliant. The compliance mappings SA3 provides come from its knowledge base and are for reference only. Before you rely on a mapping in an audit, check its requirement numbers against the published standard, and work with your qualified assessor to validate compliance.

Third-party MCP clients and model providers. SA3 works with MCP-compatible clients. Kiro, Claude Code, and Codex are named as examples; naming them doesn’t mean AWS endorses any third-party product. Your MCP client sends prompts and tool results, including information about your organization structure and security service configuration, directly to the model provider you choose. That data is subject to the provider’s terms of service and privacy policy, so review them and your organization’s data handling policies before you use SA3 with AWS account data.

Permissions and access. The SA3 templates deploy a read-only IAM role in each member account and an operator role in your Security Tooling account. Review the IAM policies in the templates before you deploy. Limit pTrustedPrincipalArns to the smallest set of principals that need to run the agent, and follow your organization’s least-privilege practices.

To clean up

To remove the agent, delete SraAgentCustomerRoleOrg in the management account, which also removes the StackSet and the role in each member account. Then delete SraAgentKnowledgeBase, and finally SraAgentOperatorRole, both in the Security Tooling account. The knowledge base stack deliberately keeps its two S3 buckets and three AWS Key Management Service (AWS KMS) keys when deleted, so that deleting the stack doesn’t remove uploaded documents. The README explains how to remove them.

Most of the fixed cost is the three AWS KMS keys; see AWS KMS pricing for current rates. Costs for knowledge base ingestion and retrieval depend on usage; see Amazon Bedrock pricing. Model costs from your MCP client’s provider are separate. See the README for details.

Conclusion

SA3 turns a security goal into an AWS SRA-aligned design and implementation plan scoped to your actual environment. To get started, visit the repository on GitHub to install and configure the agent and then try asking the agent how your AWS environment aligns with AWS SRA. Review the agent’s findings and the implementation plan it generates. To learn more, see the AWS Security Reference Architecture in AWS Prescriptive Guidance. To implement the plan, start from the AWS SRA code examples on GitHub. If your workloads are in scope for PCI DSS, see AWS Security Reference Architecture: A deep dive into PCI DSS compliance.

Open an issue in the GitHub repository or use the Discussions to share your feedback and questions.

If you have feedback about this blog post, contact the lead author at @mukavik in AWS re:Post. You can also start a new thread on AWS Security to get answers from the community.

Avik Mukherjee

Avik is a Senior Security Solutions Architect at AWS, helping large enterprises adopt cloud technology securely. He builds multi-year security strategies and product go-to-market plans that make security an enabler for innovation. A former QSA for PCI DSS and P2PE, Avik is lead author for AWS SRA and a frequent cybersecurity speaker. In his free time, he enjoys traveling and cooking.

Ievgeniia Ieromenko

Ievgeniia is a Software Development Engineer at AWS, where she builds tooling and agentic AI systems designed to strengthen security posture without slowing delivery. Outside of work, she enjoys traveling, volunteering, and outdoor adventures with her very good dog, Pickle.

Justin Kontny

Justin is a Senior Software Engineer, Security, at AWS who blends a passion for software development with deep expertise in cloud security. He focuses on building agentic security solutions using AI-Driven Development Lifecycle (AIDLC) practices, transforming security from a barrier into a business enabler. Outside of work, Justin enjoys spending time with his children and staying active outdoors.

Nidhi Ramakant

Nidhi is a Software Development Manager at AWS with two decades of experience in security and enterprise architecture. She’s obsessed with helping customers secure their environments and building creative solutions that make security decisions easier. She’s equally invested in developing the talent around her. Outside work, she’s either binging shows or vibe coding apps for secure local LLMs so her kids can explore and learn safely.

Pavan Kumar Vooturi

Pavan is a Software Development Engineer at amazon with background in AWS, Amazon Stores and Amazon Security, where he builds Security Architect Agent, billing tools and Agentic solutions. Currently he works on the agent’s assessment tools, its guardrails for untrusted data and human approval, and the release pipeline that publishes it to GitHub. Outside work, he is passionate about Brazilian Jiu-jitsu for 7+ years.

Nathaniel White

Nathan is a Senior Software Development Engineer specializing in event-driven and streaming cloud services. After two Amazon internships, he spent seven years building these services for Alexa, then worked at Amazon AGI before joining AWS Security in 2025. Outside work, he reads, plays video games, and spends time with his wife and one-year-old son.

Eric Rose

Eric is a Principal on the AWS Security Customer Outcomes Engineering Team. He helps global customers design and build security architectures aligned to their security needs. Prior to AWS, Eric helped customers build systems for anti-money laundering and counter terrorist financing.

Kartik Gandhi

Kartik is a Senior Technical Program Manager in AWS Security, leading programs that help AWS customers build securely. He leads the launch of Security Architect Agent for AWS (SA3), helping customers apply AWS Security Reference Architecture (SRA) best practices. He aligns engineering, security, and business teams to deliver solutions. In his free time, he enjoys traveling and tennis.

### [Introducing Cloud Workload Security: A policy check before cloud changes](https://blog.cloudflare.com/introducing-cloud-workload-security/)
2026-12-10 · Cloudflare Blog · Cloudflare
Evidence: first-party · single source · full text

> While detection still has an important role in a layered security model, CWS reduces alert and remediation toil by preventing the misconfiguration in the first place

Most cloud security tools detect misconfigurations after deployment. Whether it is a database left public or an overly permissive IAM policy, by the time an alert fires, the risky resource is already live — adding to a backlog of issues for security teams to investigate, and developers to fix retroactively. Beyond the operational drag, this reactive approach leaves a window of exposure, and particularly for teams under strict compliance requirements, that window of exposure is simply not acceptable.

Cloud Workload Security (CWS) takes a different approach by moving the security check directly into the API request path. Today, we are introducing CWS in beta with support for AWS, Google Cloud, and Cloudflare APIs.

Bringing Kivera’s technology to Cloudflare, CWS operates as a proxy deployed locally within your environment, ensuring you maintain full ownership of your data and logs. It evaluates the API calls made by developers, CI/CD pipelines, or workloads against your defined guardrails. If a request breaks policy, it is blocked inline, returning actionable feedback to the caller. Developers get immediate feedback to fix their deployment code before the infrastructure is ever created, stopping misconfigurations at the source. Meanwhile, security teams can forward all event data directly to SIEMs like Splunk for centralized auditing.

Different tools, the same cloud APIs

There are countless ways a developer can deploy to the cloud. They might run a set of CLI commands, apply a Terraform template, write code with a cloud SDK, or deploy through an enterprise CI/CD pipeline. Whatever the tooling choice, each deployment results in many API calls being executed by the cloud provider.

An API call can pass every native authorization check and still create an unsafe resource. An unencrypted database, a publicly accessible function, or missing resource tags are just a few common examples of the thousands of possible misconfigurations. CWS introduces a control point into the API call path to ensure the resource being created or modified complies with policy.

Stop risky deployments before they take effect

Take a cluster in Amazon Redshift, a popular data warehousing service. If a developer accidentally sets the PubliclyAccessible parameter to true, the cloud provider will create the cluster exactly as requested, potentially making the company’s data warehouse publicly reachable. A later security scan may detect the misconfiguration as a breach of policy, but only after the risky resource is already live. CWS moves that decision into the request path instead. It checks the API calls before they reach the cloud provider, blocks the risky create request, and returns feedback so the developer can correct the parameter and redeploy. The misconfigured cluster is never deployed publicly, so there’s no exposed resource to remediate.

The diagram below shows this example with CWS in the workflow. On the first attempt, CWS identifies that the request enables public access — a breach of policy. It blocks the create request and tells the developer why. The developer now updates their deployment code and redeploys. The corrected request passes CWS’s policy evaluation and continues to AWS for execution. The cluster is created without any public exposure, in line with policy.

While detection still has an important role in a layered security model, CWS reduces alert and remediation toil by preventing the misconfiguration in the first place. Developers receive immediate feedback so they can fix the problem in their deployment code. Those fixes carry forward into future deployments, improving security posture beyond the initial blocked request.

Apply policy to the request, not the tool

Permission to change a resource doesn’t necessarily constrain how it can be configured. An AWS identity and access management (IAM) policy can grant a deployment pipeline permission to add security group rules without restricting the ports or source IP ranges those rules allow.

The diagram below shows the same change made through Terraform and Boto3, the AWS SDK for Python. Both attempt to open Secure Shell (SSH) access on port 22 from any IPv4 address (0.0.0.0/0). CWS maps both attempts to the same AWS operation, ec2:AuthorizeSecurityGroupIngress, and evaluates the request parameters against the same policy. It blocks both requests containing the public range. If the private range 10.0.0.0/8 were specified instead, the request would pass the CWS policy check and continue to AWS, where AWS’s own permissions still apply.

The same policy could be extended to block the IPv6 equivalent range (::/0) and protect against later changes through ec2:ModifySecurityGroupRules. With the checks applied at the API request level, developers can use the tools that fit their workflows without security teams having to reimplement the guardrails for each one.

The same approach applies to Cloudflare APIs. For example, a team with EU data residency requirements can configure a CWS policy to block R2 bucket-creation requests that do not specify the EU jurisdiction. CWS checks that setting in requests made through the Cloudflare REST API, before the bucket is created.

Check the destination, not just the endpoint

The same checks extend beyond deployments to the API calls workloads make at run time. An application running on an Amazon EC2 instance might send customer records to an AWS Lambda function for processing. If the application is compromised, an attacker could try to send those records to a function in their own AWS account, using their own credentials. A network rule that allows access to the Lambda API endpoint does not distinguish between trusted and untrusted destination accounts.

With CWS in the request path, a policy checks the destination account against a list of approved corporate accounts. As shown in the diagram below, a request to a function in a corporate account is allowed, while a request to a function in an unapproved account is blocked before the records are sent.

This risk isn’t unique to any particular cloud provider. A core principle of Cloud Workload Security is that allowing access to a cloud service doesn’t mean every account or tenant for that service is a trusted destination.

Define the policy, choose how it applies

Different applications and teams have different risk profiles. You might require sensitive production workloads to remain private while allowing public access for your public website. CWS uses filters to apply the right policies to each, rather than imposing the same restrictions on every request.

Filters can match customizable identities, known as “workloads" in CWS, built from the caller’s cloud account, credentials, source network, or other request attributes. These identities let you apply controls to particular individuals, teams, or workloads. CWS also uses an operation map (discussed below) to let you target specific cloud services and API operations, so a policy can cover a single action or a broader set of related changes.

When a request matches a policy’s filters, Rego determines whether it’s allowed. Rego is the powerful policy language used by Open Policy Agent, with a wide range of built-in functions. You can combine these functions into reusable rules that express your organization’s security requirements, from checking a single parameter to evaluating complex combinations of request values.

package policy.redshift_public_access default valid := false # CreateCluster must explicitly disable public access. valid if { input.application.operation == "CreateCluster" input.http.request.body.PubliclyAccessible == false } # ModifyCluster must not enable public access. valid if { input.application.operation == "ModifyCluster" not input.http.request.body.PubliclyAccessible }

The policy above enforces the Redshift guardrail from our earlier example. It only allows requests for Redshift CreateCluster when PubliclyAccessible is explicitly set to false. Any subsequent ModifyCluster requests can update other settings or reapply false, but cannot change it to true. This prevents public access from being enabled both during creation and through later updates all within a single policy.

The same approach applies to Cloudflare APIs. For workloads that must store data in the European Union, CWS can require R2 bucket-creation requests to explicitly select the EU jurisdiction. Requests that omit the jurisdiction or select another value are blocked before the bucket is created. This check is particularly useful at creation time because an R2 bucket’s jurisdiction cannot be changed later.

package policy.cloudflare_r2_jurisdiction default valid := false # Require new R2 buckets to use the EU jurisdiction. valid if { input.http.request.headers["cf-r2-jurisdiction"] == "eu" }

How Cloud Workload Security works

Because CWS runs in your own cloud account, you control where it sits and which traffic passes through it. You may start by routing requests from deployment tools through CWS, extend enforcement to cloud API calls made by workloads, or make it the required path for cloud API traffic leaving your environments. The choice is yours.

When a request reaches the proxy, CWS maps it to a recognizable cloud-provider operation, such as the AWS IAM action redshift:CreateCluster from our earlier example. You can scope policies using familiar actions rather than matching HTTP methods, hosts, and paths yourself. Together with workload scoping, these mappings help CWS select the relevant policies for each request, avoiding unnecessary policy evaluation.

When cloud providers introduce new features and services, they update their SDKs to support the corresponding API changes. Those SDK releases automatically trigger updates to CWS’s operation map, keeping coverage closely in step with provider releases so you can apply guardrails to new capabilities as you adopt them. Mapping updates are distributed independently of the proxy software, so extending coverage does not require redeploying the proxy.

The proxy pulls configuration, policies, and the latest operation mappings from the Cloudflare control plane, then uses those local copies to evaluate requests within your environment. Policy decisions happen on the proxy, directly in the request path.

Get started with Cloud Workload Security

Cloud Workload Security is available in open beta to all Cloudflare customers. Set up a Cloudflare One account, deploy the CWS proxy, and start applying policies.

### [EY announces next-gen AI-powered smart contract review tool | EY - Netherlands](https://news.google.com/rss/articles/CBMiowFBVV95cUxNTTh6YmVWRmZCR0NQOU41dS1JemNsdmo0Z3Jmd2x2LVVJWkpMQ1IweHprRnNaSXF2MndQaTJzSUdtWERsMk5xM2lWa1cxczNmeVdzeDUyQ1NKeXVoamNZSE43X3RmMmY0eUVDcENWeDFuaWhjWU5md1BlS1pyZ0R4SEpncHRyS1p6VTlYMzgwNTZhV3BnTGRDV3RWZlFZR2Rkc2hN?oc=5)
2026-12-10 · Google News: EY · EY
Evidence: aggregator · aggregator only · no text

### [npm Adds Batch Approval for Staged Packages, but Large Monorepos Hit Limits](https://socket.dev/blog/npm-batch-approval?utm_medium=feed)
2026-12-09 · Socket
Evidence: first-party · single source · full text

> Released November 30, the feature makes coordinated releases easier for projects that previously had to approve every staged package individually

GitHub has begun rolling out batch approvals for npm staged publishing, allowing maintainers to approve up to 100 package versions with a single two-factor authentication (2FA) challenge. Released November 30, the feature makes coordinated releases easier for projects that previously had to approve every staged package individually.

Early feedback from maintainers of large JavaScript monorepos, including Babel and thi.ng/umbrella, has identified some limitations. Within a week of the release, maintainers reported problems with the 100-package limit, cumbersome manual selection, and an approval interface that stalled during publication.

Although multiple packages can now be approved together, publication is not atomic. Individual packages may become available at different times, and a failed publication does not roll back packages that have already been released.

Babel and thi.ng Maintainers Hit the 100-Package Limit #

On December 7, Karsten Schmidt, creator of the thi.ng library collection, reported several problems with npm's new batch approval workflow.

Schmidt maintains thi.ng/umbrella, a TypeScript monorepo containing more than 200 packages. He reported having to select packages individually for approval, hitting the 100-package limit, and watching the approval process stall at 96 of 100 packages.

"There's so much wrong with this entire workflow and the design, all of which would have been obvious within the first two minutes of someone actually using it in earnest," Schmidt said. "For, example, instead of choosing whatever random order, list the packages in dependency order to at least minimize the risk of temporary version breakage (as described above). What's the purpose of an arbitrary limit of 100 packages per batch in the first place? It was a nice round number?"

The complaint drew a response from Babel contributor Nicolò Ribaudo, who confirmed that Babel had encountered the same restriction.

Babel sometimes publishes approximately 150 packages as part of a coordinated monorepo release. Ribaudo said that "as soon as we enabled staged publishing we stumbled upon this limit."

He suggested increasing the maximum batch size to 256 packages, acknowledging that some upper limit would still be necessary.

The feedback comes from projects whose publishing workflows depend on coordinating releases across large numbers of interconnected packages, one of the scenarios GitHub specifically intended to support with batch approval.

Batch Approval Does Not Guarantee Atomic Publishing #

Although maintainers can approve multiple staged packages with a single 2FA challenge, npm's documentation confirms that each package is published independently. If one publication fails, the others can succeed, and successfully published packages are not automatically rolled back.

For monorepos releasing interdependent packages, a partially successful batch can leave consumers with mismatched dependency versions and potentially cause installation errors.

GitHub had anticipated some of these challenges. In a September 17 roadmap discussion, npm product manager Leo Balter acknowledged that requiring maintainer approval would introduce friction for nightly builds and large monorepos. He identified batch approvals and publishing plans as ways to accommodate those workflows, adding that "we'd rather find out now if we have the shape wrong."

npm's January Publishing Deadline Adds Pressure #

GitHub is targeting January 2027 to eliminate direct publishing privileges for granular access tokens that bypass 2FA. Projects relying on those credentials will need to migrate to Trusted Publishing or stage-only tokens requiring human approval. The changes follow the rocky retirement of classic npm tokens and supply chain attacks that have repeatedly exploited legitimate publishing infrastructure, including the May compromise of TanStack's npm packages.

Maintainers are already questioning some of the restrictions. In a December 1 GitHub discussion, one developer challenged npm's 90-day expiration limit for staging-only tokens, arguing that credentials incapable of publishing without human approval should not require such frequent rotation. For projects using self-hosted CI without supported OIDC integrations, that means regularly replacing credentials while retaining the manual approval process.

Maintainers had been asking for relief from individual package approvals well before batch publishing arrived. In August, Middy maintainer Will Farrell described approving its roughly 40 packages individually as "extremely time consuming," while another developer reported that staged publishing added 30 steps to an existing release workflow.

npm product manager Leo Balter responded in September that the team was working on a solution for projects releasing multiple packages together. Batch approval has since addressed the repeated 2FA challenges, although maintainers must still select packages individually, and larger releases face the 100-package limit.

With January's token restrictions approaching, more maintainers who cannot or choose not to use Trusted Publishing for direct publication may turn to staged releases. Babel and thi.ng/umbrella are early examples of the friction they'll encounter, and the complaints suggest npm's current workflow could prove cumbersome for projects well below the 100-package limit.

### [Simplify MSP Operations with the Bitdefender GravityZone Integration for Datto Autotask PSA](https://businessinsights.bitdefender.com/simplify-msp-operations-bitdefender-gravityzone-integration-datto-autotask-psa)
2026-12-09 · Bitdefender Business Insights · Microsoft Security
Evidence: first-party · single source · full text

> The integration automatically creates Autotask tickets from supported GravityZone security alerts, bringing those notifications into the service desk’s existing workflow

For managed service providers (MSPs), delivering effective cybersecurity involves more than protecting endpoints. It also requires keeping customer information aligned, translating security alerts into actionable tickets, and ensuring that billing reflects service usage. When these activities depend on manual work across separate platforms, they take valuable time away from supporting customers.

The new Bitdefender GravityZone integration with Datto Autotask PSA brings these workflows together. By connecting GravityZone with the PSA platform MSPs use to manage their service operations, the integration simplifies customer mapping, automates billing synchronization, and turns security notifications into service tickets.

The result is less administrative work, more consistent processes, and easier management of security services across customers.

How Can MSPs Connect Customers with Less Manual Effort?

Customer mapping provides the foundation for billing and ticketing automation. The integration lets MSPs associate Autotask accounts with their corresponding GravityZone companies, helping ensure usage and security notifications reach the correct customer records.

To simplify setup, Automapping suggests matches based on similarities between account and company names. MSPs can review and approve these suggestions, reducing the repetitive work involved in connecting an existing customer portfolio.

When onboarding a customer who does not yet have a GravityZone company, MSPs can create one directly through the integration. License management settings also help simplify provisioning and establish a consistent starting point for new customers. Together, these capabilities make it easier to get started and extend the integration as the MSP’s customer base grows.

How Does the Integration Streamline and Automate Billing?

The GravityZone–Autotask integration automates usage synchronization with Autotask contracts, helping MSPs keep their billing workflows aligned with the security services they deliver. MSPs can apply global billing settings across customers to simplify configuration or use custom settings for individual mappings when a customer requires a different arrangement.

A configurable billing day adds flexibility, letting MSPs choose when monthly usage syncs to support their billing process. By reducing manual data entry and repeated configuration, the integration helps teams spend less time preparing billing information and more time managing customer relationships.

Bring Security Alerts into Established Service Workflows

Security notifications are most useful when they reach the people responsible for taking action. The integration automatically creates Autotask tickets from supported GravityZone security alerts, bringing those notifications into the service desk’s existing workflow.

MSPs can configure ticket settings such as status, ticket category, source, and work type. Settings for individual alert types provide further control over ticket priority, queue, and issue classification, helping route notifications to the appropriate teams.

Configurable ticket update behavior allows MSPs to choose how related detections update existing tickets. Teams can group notifications more broadly by endpoint and detection module or use more detailed matching criteria, depending on their operational needs.

For supported blocked-threat notifications, MSPs can also configure tickets to close automatically after creation. This reduces manual handling of notifications where the threat has already been blocked while retaining a record in Autotask.

Configure Once, Adapt as Needed

The integration supports both consistent service delivery and customer-specific requirements. Global settings reduce repeated configuration, while controls for individual customer mappings provide flexibility where needed.

An Events view gives administrators visibility into integration activity and helps them investigate synchronization issues. Additional mapping actions make ongoing administration easier as customer requirements change.

Whether connecting an existing customer portfolio or onboarding new accounts, MSPs can establish the integration around their service processes and adjust it over time.

How Does the Integration Make Security Services Easier to Manage?

The Bitdefender GravityZone integration with Datto Autotask PSA connects customer management, security ticketing, and billing in a more efficient operational workflow. By automating routine tasks and giving MSPs control over how customer usage and security notifications are handled, it helps reduce administrative effort and supports consistent service delivery at scale.

Where Can We Learn More About the GravityZone–Autotask Integration?

Explore the GravityZone–Autotask integration documentation to learn how to configure the integration and get started.

### [docs: update cf CLI references for 1.0 GA](https://github.com/cloudflare/skills/commit/d1b6ab277bdf0f94aceec27d697b67a1df4a2e4d)
2026-12-09 · Cloudflare skills (commits/main)
Evidence: first-party · single source · full text

> Run `cf migrate` only with the user's approval

- **Existing project with `wrangler.jsonc`, `wrangler.json`, or `wrangler.toml` (and no `cloudflare.config.ts`):** advise the user to attempt migrating to `cf` 1.0 with `cf migrate` for a better experience — typed `cloudflare.config.ts` with inferred binding types, one CLI for the entire Cloudflare platform, Vite + Rolldown builds (while keeping Wrangler's `esbuild` bundler if the project does not use Vite), and Build Output v1 (`--prebuilt`) for faster CI. Run `cf migrate` only with the user's approval. Until migrated, keep Wrangler for `dev`, `build`, and `deploy` (`cf init .`, `cf dev`, `cf build`, and `cf deploy` stop without modifying files in non-interactive sessions when an unmigrated Wrangler configuration file is present); `cf` resource commands (DNS, zones, storage) work alongside Wrangler.

### [Okta launches in-line blocking of known malicious infrastructure](https://sec.okta.com/articles/okta-launches-blocking-of-known-phishing-infrastructure/)
2026-12-09 · Okta Blog · Okta
Evidence: first-party · single source · full text

> This free feature within Okta Identity Engine decreases exposure to phishing attacks

Okta is on a mission to defeat phishing attacks. Starting December 7, 2026, Okta will evaluate inbound authentication traffic and automatically deny requests from adversary infrastructure. This free feature within Okta Identity Engine decreases exposure to phishing attacks. For more information, see this post on the Okta Threat Intelligence blog.

### [UK Government Unveils National Cyber Action Plan with Urgent Call to Action](https://www.infosecurity-magazine.com/news/government-unveils-national-cyber/)
2026-12-09 · Infosecurity Magazine
Evidence: press · single source · full text

> “This means they need to know how they can launch their ‘lifeboats,' keep essential operations running, and recover safely if their critical systems go down,” he added

The UK government has called on UK businesses to take urgent action against AI-enabled threats as it unveiled a series of 40 measures including legislative reforms and new funding.

The National Cyber Action Plan, to be launched on December 9, was developed with input from intelligence agencies, law enforcement and hundreds of UK businesses.

Many of its measures have been trailed for months. They include a headline ban on ransomware payments for critical infrastructure (CNI) and public sector organizations, and mandatory ransomware reporting for medium and large businesses.

Security minister Dan Jarvis is expected to describe this as a “time of national reckoning” when he launches the plan in East London.

“Cybersecurity is the responsibility of every individual, every organization and every business in the UK – as well as our responsibility as central government. One that should be top of the agenda in every boardroom, as well as being at the top of our agenda in government,” he will say.

“AI is exposing chronic vulnerabilities that have existed for far too long. Those vulnerabilities are not fixed through greater guardrails on AI alone. They are fixed through driving up our collective cyber standards, across government and industry, to make us a much harder target for those who seek to do us harm.”

Read more on government cyber measures: UK Government Announces Sweeping New AI Security Plans

Among the other measures included in the National Cyber Action Plan are:

Reform of the Computer Misuse Act to introduce a statutory defence, so researchers can test organizations’ defenses without fear of prosecution

More powers for law enforcers including making it easier for officers to obtain evidence during investigations

A new Cyber Risk Order to provide “robust controls” on the actions of cyber actors who pose a serious threat

A £2.5bn ($3.3bn) four-year investment to scale the UK’s offensive cyber capability

The government also mentioned the following initiatives in the same announcement, although it’s unclear whether they’re technically part of the action plan:

A £60m ($78m) national Cyber Shield that will use agentic AI to tackle inbound threats

An AI Cyber Security Centre of Excellence to develop expertise

The appointment of a Cyber Growth Leader to help grow the cybersecurity sector in all parts of the country

A Time of Mounting Risk

The government’s announcement comes at a time when senior industry figures are intensifying their calls for AI regulation.

Prime Minister Andy Burnham is expected to use the UK’s presidency of the G20 next year to push world leaders for safeguards, after warning AI is reaching a “tipping point” where it could cause “significant harm.”

On December 8, Microsoft president Brad Smith issued an urgent plea to ensure AI remains under human control, including new safety regulation.

Accenture managing director for cybersecurity in the UK, Oliver Neuberger, urged organizations to adopt an “operational resilience mindset,” that goes beyond trying to keep attackers out.

“This means they need to know how they can launch their ‘lifeboats,' keep essential operations running, and recover safely if their critical systems go down,” he added.

“A cyber incident can quickly become a major business crisis, halting production, disrupting supply chains and leaving businesses unable to serve their customers. The consequences are no longer confined to the IT department, and neither is the responsibility for managing them.”

### [Former Optiv cybersecurity consulting business launches AI implementation services](https://news.google.com/rss/articles/CBMivgFBVV95cUxQUHhpZ0hXTWw3Z3BLTlZuT3Nud1lzZTlNSGdtMHBDeTJUMjdRaUVIUjJNWjFXYnRzX2ZDVGRMT0pVNXU1VHN1MXB0VGJQQkJxd1pxa3l3VjNJNVp4UEJVZVBYQUhCVGRya3RoSXNxNC1US2g1cWlTeUFpYzNhMy1LNFNpQXowUWhPTVNJbUZsOGhqa0loRzJIVEFRaXZUb0Frb2M0dkVGNjhOdDVuZFYtWDV2MUdzUmpqSXlzQzlB?oc=5)
2026-12-09 · Google News: Optiv · Optiv
Evidence: aggregator · aggregator only · no text

### [NCC Group Announces Chris Stone To Retire As Chair](https://news.google.com/rss/articles/CBMivAFBVV95cUxNVkJ5NTJEQ2FkWFVKaV9XV2dOYmJGbUJwbjA5WFJYb2x0OTN0c3lIN0dDS2Q4ZDlaajhxOVYzTms4REQteEJINHV1WUkxQk5nb3hHVXg1VWZJTGtZRlpnSlZzd1lDaGlUWXJYZ0lMTmZjYTRpa3hFUk1jc0xIRVFTZzE2NXpwVXlJNXVPOGRINktSejlFODhFOTg2b2hkRWU4ZEFoeG82M2NNMGJOcnpQSDMtRExlRDhOOTJUcA?oc=5)
2026-12-09 · Google News: NCC Group · NCC Group
Evidence: aggregator · aggregator only · no text

### [HFI expands managed security services through SonicWall collaboration | ChannelPro](https://news.google.com/rss/articles/CBMixwFBVV95cUxOZUFxdnhqNUxPZV91anB4ZnNLRTF3TTEwa1RSM1FEYXNBWHh1dGFSZ1dqcFNMN3lFbVNkNU5udlRVdzVac3M5MURwRGRtWEJiUFVjRVFzaUtRSnpTczRucHdwSUxlcnMxSUZyNVluWmc2SzJiU1E1QWlVOGVORk1PRWJWNmwtRkNrREY5YXJJd0dLRHE0eFhScGc3VDhQQ0d4NEJmRHAyNmVXM1JqcTRfWjBOTWg1UkxLX0M4aTBwZnhwdkFvMjZB?oc=5)
2026-12-09 · Google News: SonicWall · SonicWall
Evidence: aggregator · aggregator only · no text

### [AWS Organizations adds one-time passcode verification for accepting organization invitations](https://aws.amazon.com/blogs/security/aws-organizations-adds-one-time-verification-code-to-organization-invitations/)
2026-12-08 · AWS Security Blog
Evidence: first-party · single source · full text

> How account invitations worked before this launch Three roles take part when an account moves into an organization: The inviter, an administrator in the organization’s...

Amazon Web Services (AWS) now supports one-time passcode (OTP) verification for accepting invitations in AWS Organizations. This helps protect your accounts from unauthorized transfers between organizations. When an invitation requires an OTP, Organizations sends it to the invited account’s primary email address, and nobody can accept the invitation until the OTP is entered. For these invitations, an AWS Identity and Access Management (IAM) permission in the invited account is no longer enough on its own to move the account into another organization. Whoever controls the account’s primary email address now takes part in the approval.

As organizations grow to hundreds or thousands of AWS accounts, moving accounts between organizations becomes routine. Each move puts an account’s resources, billing, and governance under a different management account, so many customers want assurance that a transfer reflects the account owner’s intent. Under the AWS Shared Responsibility Model, you remain responsible for keeping that email address current and controlling who can access it.

How account invitations worked before this launch

Three roles take part when an account moves into an organization:

The inviter, an administrator in the organization’s management account, sends the invitation from the AWS Management Console or with the InviteAccountToOrganization API.

The acceptor, an IAM user or role in the invited account, accepts the invitation. The acceptor needs the organizations:AcceptHandshake permission.

The account owner is whoever has access to the invited account’s primary email address.

Before this launch, the inviter and the acceptor were enough. Organizations records the invitation as a handshake, with an ID like h-examplehandshakeid111, and sends a notification email to the primary email address. That email only points to the console, and the invitation appears there whether or not anyone reads it. The acceptor accepts it and the account joins, with no further check and no approval from the account owner. If the invited account already belongs to another organization, the acceptor also needs organizations:LeaveOrganization, because accepting removes the account from its current organization. For the full flow, see Managing account invitations with AWS Organizations.

From that moment, the account belongs to the new organization. Its management account pays the bills, and the organization’s policies, such as service control policies (SCPs), apply to the account.

If you don’t want accounts to leave your organization at all, you can block it with an SCP that denies organizations:LeaveOrganization for member accounts. An account that can’t leave your organization can’t accept an invitation from another one. For new organizations created in the console, Organizations already applies a default SCP that denies organizations:LeaveOrganization and account:CloseAccount for member accounts in US East (N. Virginia), AWS GovCloud (US-East), AWS GovCloud (US-West), China (Beijing), and China (Ningxia). For details, see AWS Organizations now applies account departure security controls by default and Essential security controls to prevent unauthorized account removal in AWS Organizations.

What changes with this launch

With this launch, AWS may ask for an OTP when an invitation is accepted. AWS sends the OTP to the invited account’s primary email address, not to the management account that sent the invitation. The acceptor enters the OTP in the console, or passes it with the handshake ID when calling AcceptHandshake from the AWS Command Line Interface (AWS CLI) or an AWS SDK. When an OTP is required, this step can’t be bypassed, and the account stays where it is until the correct OTP has been entered. You need to enter an OTP only if the invitation requires one.

Each OTP is valid for 15 minutes. The invitation itself stays open for 15 days, so if an OTP expires, you can request a new one, as described in When the OTP doesn’t arrive later in this post. For other OTP problems, see Troubleshooting one-time passcode (OTP) verification for invitations.

Before you begin

One-time passcode verification is available in the US East (N. Virginia) Region. To pass an OTP from the AWS CLI, you need AWS CLI version 2.43.4 or later.

If you own an account that might be invited to another organization, first check its primary email address, because that’s where the OTP is sent. We recommend using a mailbox or distribution list that your cloud or security team owns. Individual addresses can go unmonitored when people change roles or leave, and an OTP sent to a former employee’s address could reach someone who shouldn’t approve the transfer. When an OTP is required, the account’s primary inbox takes part in authorizing membership changes, so limit who can read it and who can change the address. To change the primary email address of a member account, see Updating the root user email address.

Next, check who can accept invitations. The acceptor needs organizations:AcceptHandshake, as before. To request a new OTP through the new ResendOneTimePasscode API operation, a principal also needs the new organizations:ResendOneTimePasscode permission.

Accepting an invitation

You can accept an invitation from the invitation email, from the Organizations console, or with the AWS CLI.

From the invitation email

The invitation email (shown in Figure 1) contains the OTP and a link to the Invitations page in the Organizations console.

Figure 1: Invitation email with the one-time passcode

To accept an invitation from the email

In the invitation email, copy the OTP.

Choose Accept Invitation in the email.

If prompted, sign in to the invited account.

Review the management account name, management account email address, and organization ID.

Enter the OTP.

Choose Accept invitation to confirm the transfer.

The console then opens the Organization overview page for your new organization. If anything on the review page looks wrong, choose Decline invitation. If you don’t recognize the invitation, don’t enter the OTP, and report it to AWS Support.

From the AWS Organizations console

The invitation often appears in the console before anyone has opened the email. On the Invitations page (shown in Figure 2), Accept invitation stays unavailable until you enter the OTP.

Figure 2: Invitations page with the OTP field and Resend option

To accept an invitation from the console

Open the AWS Organizations console.

Choose Invitations.

Review the invitation details.

Open the inbox of the invited account’s primary email address and copy the most recent OTP.

Enter the OTP.

Choose Accept invitation.

If the OTP has expired or hasn’t arrived, see When the OTP doesn’t arrive later in this post. For the full procedure and the required permissions, see Accepting or declining account invitations with AWS Organizations.

With the AWS CLI

If you already automate account moves, update those scripts. A script that calls AcceptHandshake without an OTP still works for invitations that don’t require one, but it can’t complete an invitation that does. The script needs to check whether the invitation requires an OTP, get the OTP from the primary email inbox within 15 minutes, and pass it to AcceptHandshake.

The commands are short. The harder part is deciding how the OTP gets from the inbox to the job. If you move accounts only occasionally, we recommend keeping a person in that loop: the pipeline pauses, someone reads the OTP and enters it, and that person can check which organization the account is joining before completing the process. If you onboard accounts in volume, a mailbox that your team owns and can read programmatically lets the pipeline fetch the OTP itself, provided access to that mailbox is restricted as tightly as the permission to accept invitations. In both setups, the VERIFICATION_METHOD field in the handshake tells you whether an invitation requires one. Each invitation is tracked as a handshake, and its ID is the input for every command below.

To accept an invitation with the AWS CLI

Run aws organizations list-handshakes-for-account and note the handshake ID.

In the output, check whether the handshake resources include VERIFICATION_METHOD with the value ONE_TIME_PASSCODE.

If VERIFICATION_METHOD is present, open the primary email inbox of the invited account and immediately copy the most recent OTP, because it expires after 15 minutes. If there’s no OTP, the invitation doesn’t need one, so leave --one-time-passcode out of the command in the next step. If you pass it for an invitation that doesn’t need one, the call fails with the reason ONE_TIME_PASSCODE_NOT_APPLICABLE.

Run the following command, replacing the example values with your own:

aws organizations accept-handshake \ --handshake-id h-examplehandshakeid111 \ --one-time-passcode a1b2c3

If the call succeeds, the handshake State in the response is ACCEPTED. If the OTP has expired, request a new one as described in When the OTP doesn’t arrive. The following excerpt shows the parts of the response that confirm the acceptance:

{ "Handshake": { "Id": "h-examplehandshakeid111", "State": "ACCEPTED", "Resources": [ ... { "Type": "VERIFICATION_METHOD", "Value": "ONE_TIME_PASSCODE" } ] } }

When the OTP doesn’t arrive

You might not be able to use an OTP if it expired or if the email landed in a spam or junk folder. You can request a new one up to three times for each invitation, which makes four OTPs in total, counting the one in the invitation email. Each new OTP replaces the previous one. The new OTP arrives in a separate email (shown in Figure 3) and is again valid for 15 minutes. If several people can read the primary mailbox, agree on one person to request and enter the OTP, because each new request replaces the OTP that someone else might be entering. For other cases, such as signing in through IAM Identity Center, a partner that manages your migration, or email filtering that delays messages from AWS, see Troubleshooting one-time passcode (OTP) verification for invitations.

Figure 3: Email with a new one-time passcode after a resend request

Troubleshooting a missing or expired OTP

Check the spam and junk folders of the primary email inbox.

On the Invitations page, choose Resend to request a new OTP. After each request, the option can take a few minutes to become available again.

If the primary email address on the invited account is wrong, update it, and then ask the management account administrator to cancel the invitation and send a new one.

If you’ve used all three resends, ask the management account administrator to cancel the invitation, for example with aws organizations cancel-handshake, and send a new one.

In automation, the new ResendOneTimePasscode API operation does the same as step 2. Pass the handshake ID as the resource ID. The response includes PasscodesRemaining, so a script can tell how many requests it has left before it needs a new invitation. If a script requests a new OTP too soon after the previous one, the call fails with OneTimePasscodeResendCooldownException, and NextPasscodeAvailableAt in the error tells the script when it can try again. To request a new OTP with the AWS CLI, run the following command from the invited account:

aws organizations resend-one-time-passcode \ --resource-id h-examplehandshakeid111

Conclusion

One-time passcode verification gives you added assurance that an account joins a new organization only when its owner intends it to. When an invitation requires an OTP, IAM permissions in the invited account aren’t enough to accept it. Acceptance also depends on access to the account’s primary email address, which acts as an out-of-band second factor for the transfer.

We recommend the following:

Update any personal or out-of-date primary email address before a transfer depends on it. An inactive inbox turns a quick step into a canceled invitation and a second attempt.

Update scripts that call AcceptHandshake to read VERIFICATION_METHOD from the handshake.

Grant organizations:ResendOneTimePasscode to scripts that should request a new OTP on their own when one expires.

Check the Invitations page of the AWS Organizations console for invitations waiting for your accounts.

For the full procedure, see Accepting or declining account invitations with AWS Organizations.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Nivedita Tripathi

Nivedita is a Senior Product Manager for AWS Organizations. She helps customers build and scale multi-account environments using security and governance best practices. Outside of work, she enjoys music, travel, and time with her family.

Matej Macek

Matej is a Senior Solutions Architect at AWS based in Munich. He helps organizations across industries solve cloud operations and governance challenges, designing solutions that simplify processes and improve operational efficiency.

### [2026 ISO and CSA STAR certificates now available with two additional services](https://aws.amazon.com/blogs/security/2026-iso-and-csa-star-certificates-now-available-with-two-additional-services/)
2026-12-08 · AWS Security Blog · SentinelOne
Evidence: first-party · single source · full text

> The objective of the audit was to enable AWS to expand their ISO and CSA STAR certifications to include two additional services

Amazon Web Services (AWS) successfully completed an onboarding audit with no findings for ISO 9001:2015, 27001:2022, 27017:2015, 27018:2019, 27701:2019, 20000-1:2018, and 22301:2019, and Cloud Security Alliance (CSA) STAR Cloud Controls Matrix (CCM) v4.0.

EY Certify Point auditors conducted the audit and reissued the certificates on August 24, 2026. The objective of the audit was to enable AWS to expand their ISO and CSA STAR certifications to include two additional services. The ISO standards cover areas including quality management, information security, cloud security, privacy protection, service management, and business continuity. The certifications demonstrate AWS’s commitment to maintaining robust security controls and protecting customer data across our services.

During this onboarding audit, we added two additional AWS services to the scope since the last certification issued on May 31, 2026.

Following are the two additional services:

AWS DevOps Agent

Kiro

For a full list of AWS services that are certified under ISO and CSA Star, see the AWS ISO and CSA STAR Certified page. Customers can also access the certifications in the AWS Management Console through AWS Artifact.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Shalini Mishra

Shalini is a Compliance Program Manager at AWS. She has over 8 years of experience leading end-to-end compliance programs across ISO, SOC, and cloud security frameworks, with deep expertise in third-party risk management and enterprise governance, driving measurable improvements in security posture and audit readiness. Shalini holds a Master of Science degree in Information Systems, CRISC and ISO 27001 lead auditor certification.

Chinmaee Parulekar

Chinmaee is a Compliance Program Manager at AWS. She has 6 years of experience in information security. Chinmaee holds a Master of Science degree in Management Information Systems and professional certifications such as CISA, HITRUST CCSF.

### [Millennium expands access to OpenAI models and expertise](https://openai.com/index/millennium-expands-openai-access)
2026-12-08 · OpenAI Blog
Evidence: first-party · single source · full text

> Millennium, a global alternative investment firm, is deepening its collaboration with OpenAI through a multiyear agreement to expand access to ChatGPT, Codex and OpenAI expertise

Millennium, a global alternative investment firm, is deepening its collaboration with OpenAI through a multiyear agreement to expand access to ChatGPT, Codex and OpenAI expertise. The agreement arrives amid accelerating adoption of OpenAI models like GPT‑6 Astra and GPT‑6.2 Sol among financial institutions, banks, and hedge funds.

### [Claude Tag is now generally available in Slack](https://claude.com/resources/articles/claude-tag-generally-available-in-slack)
2026-12-08 · Claude Blog · Anthropic
Evidence: first-party · single source · full text

> Claude Tag is now generally available in Slack, so you can tag @Claude in a thread and hand it work where your team already chats

Claude Tag is now generally available in Slack, so you can tag @Claude in a thread and hand it work where your team already chats.

When you invite Claude to a channel, it can understand conversations and threads, so it can jump in or take on work without needing anyone to explain the larger context. Claude participates like another member of the team and adapts as new messages come in, so your team can steer it together or it can pick up where somebody left off.

Today, more than 20,000 organizations in over 100 countries use Claude Tag each week, and they have new capabilities and admin controls we've added since its initial beta (opens in new tab) release in June. Users can let Claude use their personal connectors (opens in new tab) for their own requests and add it to group DMs. Admins can now turn Claude Tag on in Slack Connect channels (opens in new tab). On Enterprise, admins also get delegated administration and the Claude Tag API (opens in new tab), in beta, to manage Claude Tag and its access.

What teams get done in a thread

Claude decides when to step in based on the channel's recent messages, its memory, and the instructions your team gives it. It keeps notes for each channel that members can correct, so over time it builds up context on how your team works and draws on it to decide whether to join in untagged (opens in new tab). To turn that off, set the channel to Only when @-mentioned.

With specific instructions, given simply by talking to it, Claude can take on more behaviors and roles unique to your organization. An engineering team with GitHub connected can report a bug and get a draft pull request back (opens in new tab). With a warehouse like Snowflake connected, anyone in the channel can ask a data question in plain language and get a query and a chart (opens in new tab), the way our own teams do.

Many teams have set up Claude to be their first responders for triaging and investigating on-call alerts, bug reports, and support requests. About four in five of its incident investigations start without anyone tagging it.

Once you set it up to watch your alerts (opens in new tab), Claude can investigate with the tools you’ve connected, and when it picks up an alert it typically replies in under a minute.

“Our teams are using Claude Tag to move from a production alert in Slack to investigation, a pull request, human review, and ultimately resolution,” said Alex Devkar, SVP of Engineering and Analytics at Carvana. Alert volume in its retail science channel dropped 56% (opens in new tab) as Claude helped teams address recurring root causes rather than clear the same alerts over and over.

When roughly 44 tests on one of our own new services at Anthropic stopped running, Claude traced it to a feature flag (opens in new tab) turned on that morning and confirmed the error rate was back to baseline once the team reverted it.

Roll it out with control and visibility

Claude starts with no access of its own to your external systems, and admins choose which channels share each connector they add. The first credential saved for a service on the connectors tab applies across all of Slack. Each member can also connect their own accounts, like a calendar, drive, or a CRM, so Claude can do more for them. Claude can be set up to work in channels under its own service accounts (opens in new tab) that show in each tool's audit log, and anything it does with a member's own connectors is recorded under that member's name.

Anthropic-hosted channel sessions run in a sandbox, and the credentials admins add aren't placed in it. By default, Claude can search public channels it isn't in. An Owner can limit that search access, and search doesn't include private channels.

Anyone in the paired workspace can tag Claude until an Owner limits it (opens in new tab), and it stays off in guest and Slack Connect channels until an admin turns it on. A permission checker in channels can also flag or stop an action Claude is about to take.

Adding Claude to Slack has no per-seat charge, and work in channels and group DMs bills by usage under spend limits (opens in new tab) where available. One-to-one DMs from a connected account bill to that person's seat, outside those limits.

Getting started

Claude Tag is available on Team and Enterprise plans. An Owner sets up Claude Tag and turns it on (opens in new tab) by pairing your workspace and setting a spend limit. Team plans buy usage credits first.

Claude Tag isn't available to organizations with zero data retention, customer-managed encryption keys, or the HIPAA configuration for Claude Code and Cowork, and it doesn't support data residency. It isn't covered by the BAA, so it's only for work that doesn't involve protected health information. The Help Center (opens in new tab) and security and data docs (opens in new tab) cover the details.

Start with a busy triage or on-call channel: add Claude there and tag it on the next request.

### [Same Playbooks, Greater Scale: Introducing the Insikt Group Agent](https://www.recordedfuture.com/blog/insikt-group-agent)
2026-12-08 · Recorded Future · Recorded Future
Evidence: first-party · single source · full text

> Defenders need to understand what’s happening quickly enough to act on it, and a rapid summary of a threat can make a big difference

The moment we’re in

Vulnerabilities are disclosed, adversaries shift techniques, and new sources and leads surface every day. Defenders need to understand what’s happening quickly enough to act on it, and a rapid summary of a threat can make a big difference. Given how fast things are moving, Recorded Future developed the Insikt Group Agent to better support defenders and help close that gap.

Agents alongside analysts

Insikt Group® analysts and the Insikt Group Agent now work side by side, so you get more timely notes on more of what’s happening. The agent is developed by Insikt and used where rapid summarization is required, with a human in the loop for validation as needed. It’s not generally used for deep technical analysis, which remains the work of Insikt analysts.

Together, they give you the speed of the agent for rapid summaries and the depth of Insikt analysts where deep technical analysis matters. Every note the Agent creates is clearly labeled and follows the same rigor and quality you expect from Insikt Group.

What is the Insikt Group Agent?

It uses the same methodologies Insikt analysts use to collect, analyze, and describe intelligence events, and its notes follow a proven process that involves periodic reporting built on a defined procedure.

Insikt analysts continue to write notes where human judgment matters most: interpretation, attribution, strategic analysis, original research, and deep technical analysis, with the language skills, regional expertise, and adversary knowledge that automated systems can’t replicate.

Many of these notes follow a recipe we know works. The Agent runs that recipe at scale, summarizing data like Validated Intelligence Events (VIEs) and Tactics, Techniques, and Procedures (TTP) instances, so our analysts can spend their time on new research. It is not producing new intelligence and is reviewed by an analyst.

Tj Nelson,

AVP of Insikt Group

How it works

Think of the agent as a recipe Insikt already trusts, run at a larger scale. For a note that follows a proven process, the Agent gathers the relevant data, follows the Insikt playbook for that kind of note, and drafts the summary. The result reads like the Insikt Group notes you already use. It also reaches you faster and covers more ground.

When AI does most of the summarization for a note, the note carries the label AI-Generated by Insikt Group Agent. The label can appear on some notes about vulnerabilities, validated intelligence events, sources, research leads, and adversary tactics, techniques, and procedures. Not every note of these types is labeled. Notes without the label are written by Insikt analysts.

You’ll see the label wherever an agent-written note appears in the Platform, including Alerts, Intelligence Cards™, and query results as well as in the Analyst Notes API. On the News & Research page, the Content filter lets you view analyst-written notes, AI-generated notes, or both.

We’re adding the label for two reasons. First, you should know how a note was produced. Labeled notes are published without substantial human editorial review, so use the cited sources to verify key facts before you act on them. Second, the label supports transparency and regulatory requirements.

The threat landscape changes at machine speed, so defenses have to respond at machine speed, too. We have codified Insikt tradecraft into the Insikt Group Agent, which extends that analysis to a larger scale, and we are clear with customers about where it is used.

Jamie Zajac,

Chief Product Officer

Why we think this approach works

Insikt Group has spent the past year helping defenders distinguish real AI-driven threats from hype. We hold our own use of AI to the same standard: Say what the evidence shows, and no more. A defined scope for the agent, a clear label on its notes, and analysts focused on the work only they can do is how we put that into practice.

Threats will keep moving at machine speed. The Insikt Group Agent gives defenders more timely notes across more topics, while Insikt analysts keep doing the deep work you rely on and the label keeps you informed throughout.

Frequently Asked Questions

What is the Insikt Group Agent?

The Insikt Group Agent is developed by Insikt Group to support rapid summarization and analyst note creation where applicable. Recorded Future developed the Insikt Group Agent to better support defenders when intelligence is needed rapidly.

What is the label being applied?

When a note was created using the Insikt Group Agent will have the label “AI-Generated by Insikt Group Agent.”

Where will the label appear?

Note previews, including previews in Alerts, Intelligence Cards™, query results, the News & Research page, Analyst Notes API, full note view and note slideout, PDF preview, and downloaded PDFs.

Where can I find more information?

To learn more about the Insikt Group Agent and labels, visit our support documentation.

### [Recorded Future Announces Agentic Offensive Framework Risk Lists, Identifying the Servers Behind AI Pentesting Tools](https://www.recordedfuture.com/blog/agentic-offensive-framework-risk-lists)
2026-12-08 · Recorded Future · Recorded Future
Evidence: first-party · single source · full text

> AI is speeding up familiar attacks As part of its AI threat trends research, Insikt Group reviewed 103 real-world AI-enabled incidents from July 2025 to July 2026

Today, Recorded Future is announcing Agentic Offensive Framework Risk Lists, a set of daily-updated lists of IP addresses that Recorded Future's threat research team, Insikt Group®, has validated as the control servers behind AI penetration testing tools. The lists include infrastructure running ARTEX, an open-source tool the FBI recently warned about.

These tools, known as Agentic Offensive Frameworks (AOF), use large language models to automate stages of an intrusion, from reconnaissance to exploitation, and are run from a web management panel. In the wrong hands, they can enable attackers, even those with limited technical expertise, to carry out complex intrusions much faster.

The Agentic Offensive Framework Risk Lists give security teams something concrete to act on: validated server addresses they can block or alert on in the firewall, SIEM, SOAR, or other controls they already use. The lists extend Recorded Future's AI infrastructure intelligence from the AI your organization uses to the AI being used against it. Risk Lists are included for all Recorded Future customers with a Cyber Operations license.

AI is speeding up familiar attacks

As part of its AI threat trends research, Insikt Group reviewed 103 real-world AI-enabled incidents from July 2025 to July 2026. It found that, in most incidents, AI sped up familiar attack types, and it also found that fully autonomous attacks remained rare. People still appear to be needed for reliable results, and the cost of running agents at scale is a limit as well. The same research expects that limitation to fade as these techniques mature and spread. It also expects a growing volume of low-level automated intrusion attempts that make serious threats harder to identify.

That review looked back over a year. Insikt Group now analyzes this activity as it unfolds, validating the management panels behind these tools constantly, and what it sees is tools that are widely deployed, with ARTEX being the most common.

ARTEX shows how quickly this is happening

The FBI warned on November 13 that a variety of malicious actors have used the open-source framework since at least August, targeting organizations across sectors including financial services, government, and healthcare. The alert called out a few key things defenders should know:

Under three hours is how fast some intrusions went from first contact to privileged access.

About 67,000 people had their personal information exposed in one campaign against South Korean financial institutions.

More than 1,600 ARTEX control panels were found exposed to the internet in early November, even after the original developer pulled the code in October. Copies and a paid version, ARTEX PRO, remain in circulation.

Overlooked targets are a concern. ARTEX excels at finding and exploiting peripheral systems that get less security attention, such as partner portals, legacy services, and third-party integrations. The FBI's alert includes steps for reducing that exposure, starting with an inventory of everything your organization exposes to the internet.

Insikt Group's tracking shows ARTEX is also the framework it sees most. In November, it accounted for about two in three hosts with a validated framework panel.

The challenge: Knowing what you're looking at

From the network, an AI pentesting tool looks like any other scan. These tools are dual-use, so a security team running an authorized test can generate the same traffic as an attacker, and the logs alone often can’t distinguish between what is authorized versus malicious traffic.

The servers behind them also keep changing. IP addresses get reassigned, so a fixed list goes stale, and blocking blindly risks catching legitimate traffic.

The Agentic Offensive Framework Risk Lists provide validated lists of the servers behind these tools to help close that gap.

What's in the Agentic Offensive Framework Risk Lists

Recorded Future publishes four daily lists. Each list contains IP addresses that the Insikt Group has validated as administrative servers for malicious infrastructure. These are the servers Insikt Group has assessed the attackers use to manage their operations, such as command-and-control panels. Two of the lists focus on AI offensive frameworks, and two cover admin servers for every malware family.

The AI framework lists cover ARTEX, CyberStrikeAI, PentAGI, and others, and new frameworks are added as Insikt Group identifies them. Each of the four lists is delivered as a downloadable file and refreshes daily, and each currently includes more than 10,000 IP addresses.

Each entry carries the details that assist an analyst to decide what to do next:

Figure 1: Fields in each entry of the Agentic Offensive Framework Risk Lists

### [Introducing Splunk SecOps on AWS: Agentic SecOps, built for AWS](https://aws.amazon.com/blogs/security/introducing-splunk-secops-on-aws-agentic-secops-built-for-aws/)
2026-12-07 · AWS Security Blog · Splunk
Evidence: first-party · single source · full text

> Together, these services cover threat detection, compliance, and incident investigation across a wide range of workloads

AWS customers already have strong security tooling. Amazon GuardDuty watches for threats, AWS Security Hub centralizes findings and posture, AWS CloudTrail records API activity across your accounts, and Amazon CloudWatch tracks operational health. Together, these services cover threat detection, compliance, and incident investigation across a wide range of workloads.

The problem is what happens next. As cloud environments grow, these services produce more data than any team can triage by hand. Traditional security information and event management (SIEM) tools are supposed to help, but they come with their own costs: they’re complex to deploy, expensive to run, and often take months of custom configuration and dedicated staff before they return anything useful.

This has the greatest impact for teams that run most or all of their infrastructure on Amazon Web Services (AWS), such as new cloud adopters, lean teams standing up their first security operations center (SOC), and organizations without the budget or headcount to staff a full SOC. They need real detection and response, but the traditional path to get there is too slow and too expensive.

Introducing Splunk SecOps on AWS

Today, we’re introducing Splunk SecOps on AWS, an agentic security operations solution that combines AWS security services with Splunk’s security analytics, more than 20 years of security operations experience, ready-to-use detections informed by Splunk Threat Research, agent-assisted workflows, and an open ecosystem.

Splunk in collaboration with AWS built a cloud-focused security solution that turns the security data you already collect into investigated incidents. Splunk SecOps on AWS pairs Splunk’s analytics with AWS scale so alerts are triaged, investigated, and resolved faster than manual triage allows.

Unlike approaches that require extensive setup and manual triage and investigation, Splunk SecOps on AWS brings these capabilities into the AWS environment you already use. The solution connects directly to AWS Security Hub, Amazon GuardDuty, and Amazon CloudWatch through guided onboarding, with no custom integration work. It integrates with the security services you already run, so there’s no migration step and no new data silo. If you have existing tools, third-party data sources, or hybrid environments, Splunk SecOps on AWS integrates with them.

Findings arrive through a continuous sync with Security Hub, so triage starts as soon as a finding is created. When a potential threat is detected, Splunk SecOps on AWS triages and investigates it in real time rather than adding it to a queue for an analyst to pick up hours later. AI agents handle the repetitive work of correlating alerts, pulling context, and recommending next steps, which frees analysts to focus on decisions that require human judgment.

Splunk SecOps on AWS is available today in beta through the early adopter program, with AWS Marketplace availability planned for the first half of 2027. Guided provisioning is designed to take a team from subscription to first useful output the same day.

How do the agents work?

When an alert fires, the Splunk SecOps on AWS Triage agent picks it up, pulls related context from across your AWS environment, investigates, and either resolves the issue using response actions that an analyst approves or escalates it with a full briefing attached. Analysts don’t script each step. They tell the product what outcome they want, and the agents figure out how to get there.

The agents learn from context and analyst feedback over time, but people stay in control of strategy, guardrails, and oversight. By default, agents recommend response actions and an analyst approves them. You can let specific low-risk actions—such as enriching a finding or opening a ticket—run automatically, while containment actions such as isolating an instance or disabling an access key require approval. Every agent action is logged to a Splunk audit index, so you can review what was done and why.

Splunk SecOps on AWS agents run on Amazon Bedrock. When an investigation points to an operational cause—such as a failed deployment or a misconfiguration—Splunk SecOps on AWS can hand context to AWS DevOps Agent, an AWS frontier agent for operational investigations, so security and operations teams work from the same timeline.

How does it connects to AWS?

Figure 1: Splunk SecOps on AWS Architecture

Splunk SecOps on AWS meets your AWS data where it lives. During on-boarding, it connects to Security Hub, GuardDuty, and CloudWatch in your account using AWS IAM temporary delegation. You approve a time-limited, scoped set of permissions, so there are no long-lived credentials to manage.

Your data stays in your AWS account. AWS and third-party logs are stored in CloudWatch, where the CloudWatch unified data store can normalize them to the Open Cybersecurity Schema Framework (OCSF) and make them available in Amazon S3 Tables. Splunk SecOps on AWS keeps a two-way sync with Security Hub, ingesting findings and writing status updates back so both stay current. If you don’t use Security Hub, it can ingest findings directly from GuardDuty.

With federated search, you can search and run detections on AWS and third-party data in CloudWatch, Splunk, and third-party data lakes without moving it, so you can detect, investigate, and respond in one place. SPL2-based detections, AI-assisted triage, and automated response complete the pipeline from raw signal to resolved incident.

Where does it fit in the Shared Responsibility Model

In the AWS Shared Responsibility Model, AWS secures the infrastructure: the global network, AWS Regions, and the managed services your workloads run on. You’re responsible for what runs inside that infrastructure, including your data, identities, configurations, and the detection and response that protects them.

With Splunk SecOps on AWS, AWS continues to own the infrastructure and the managed detections in GuardDuty and Security Hub. Splunk owns the detection content, agent logic, and tenant operations. You still own the autonomy level and guardrails you set for the agents, the permissions you approve during onboarding, approval of disruptive response actions, data retention choices in CloudWatch and Splunk Cloud Services, and coverage for any logs you don’t send.

Who is it for?

Splunk SecOps on AWS is designed first for lean security teams that run mostly on AWS, including smaller organizations standing up their first SOC. In the beta, teams reached their first triaged finding in under 10 minutes. It also fits enterprises that want AI-driven triage without more operational overhead, existing Splunk Cloud customers who want deeper visibility across AWS, and managed security service providers (MSSPs) that deliver SOC services at scale.

Why Splunk and AWS?

Gartner named Splunk a Leader in the 2026 Gartner Magic Quadrant for Security Information and Event Management, its twelfth consecutive placement. AWS brings the security services, scale, and global reach that customers already build on. Splunk and AWS have worked together for 14 years, and Splunk SecOps on AWS puts that combined experience into a solution you can activate and start using the same day. The agents handle detection, investigation, and response so your team spends less time on manual triage. Security Hub, GuardDuty, and CloudWatch data come together in one view.

Get started: scale your security operations expertise with AWS and Splunk

Splunk SecOps on AWS connects to the AWS security services you already run, puts agents to work on triage and investigation, and keeps your analysts in control of response. To try it, join the Splunk SecOps on AWS early adopter program and help shape the experience around real AWS security needs.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Ranjit Kalidasan

Ranjit is a Principal Solutions Architect working for the AWS Partner Organization team. Ranjit supports AWS strategic ISV partners in building complex cloud architectures and helps them integrate their solutions with AWS products and services.

Marshall Jones

Marshall is a Worldwide Security Specialist Solutions Architect at AWS. His background is in AWS consulting and security architecture and focused on a variety of security domains including edge, threat detection, and compliance. Today, he’s focused on helping enterprise AWS customers adopt and operationalize AWS security services to increase security effectiveness and reduce risk.

### [Introducing AWS Credential Daemon](https://aws.amazon.com/blogs/security/introducing-aws-credential-daemon/)
2026-12-04 · AWS Security Blog
Evidence: first-party · single source · full text

> Today, we’re announcing the open source release of AWS Credential Daemon (credsd), along with preview integration in the AWS Command Line Interface (AWS CLI), bringing hardware-...

Developer workstations have quietly become one of the hardest and most overlooked places in the enterprise to secure. Unlike tightly secured production environments, a developer’s laptop is built for speed and broad reach. To get work done, developers and their coding agents hold standing access across code repositories, build pipelines, and cloud accounts. Today, we’re announcing the open source release of AWS Credential Daemon (credsd), along with preview integration in the AWS Command Line Interface (AWS CLI), bringing hardware-backed local credential custody to the AWS CLI, local AI coding agents, and Strands Box.

Historically, the AWS CLI and AWS SDKs wrote static access keys, single sign-on (SSO) tokens, and session caches into plaintext files on disk under ~/.aws/. That approach prioritized simplicity and portability, relying only on OS file permissions to separate local users, leaving same-user credential isolation unaddressed if a human at the keyboard was deciding what code to run.

That model breaks down when developers run local AI coding agents alongside extended sign-in sessions. An AI agent running on your laptop inherits everything your user account can reach, because OS file permissions and discretionary access control (DAC) can’t tell the difference between you typing in a terminal and an agent running under your user ID (uid). Without that distinction, agents automatically inherit extended sign-in sessions, now configurable up to 90 days for individual AWS Identity and Access Management (IAM) users and roles, allowing developers and tools to remain signed in through AWS Sign-In without daily re-authentication.

These shifts expose three risks on the workstation:

Ambient authority beyond the task: Agents and local tools inherit reusable credentials carrying a developer’s full permissions, with no access decision made at the time of use or ability to audit who did what. The agent’s reach goes far beyond its current task, and its tokens keep working until they expire or are revoked.

Prompt injection through untrusted inputs: While traditional tools ran fixed code, AI agents can read untrusted content and decide what to run next. Because the agent holds direct access to the developer’s keys, an external attacker can trick it into misusing permissions or leaking credentials directly from disk.

Portable session files: When long-lived static keys or refresh tokens sit in readable plaintext files, even a well-meaning agent trying to unblock a task might copy or export them somewhere credentials do not belong. A single leaked or copied file from ~/.aws/ can give an attacker persistent cloud access they can replay.

When we started work to reduce these risks, we focused on two goals. First, we wanted plaintext long-lived and cached credential material completely off the disk and replaced with hardware-backed, on-demand session vending, without changing how developers sign in. Second, for teams running local AI agents that need stronger containment, we wanted a way they could pair credsd with an execution sandbox and inline session scoping, so agents never touch raw credentials or inherit full developer permissions.

How AWS Credential Daemon works

Figure 1: AWS Credential Daemon local custody and vending

We designed credsd around a simple principle: securing local credentials shouldn’t require developers to learn new AWS CLI commands or rewrite application code. Integrated directly with the AWS CLI (in preview) and Strands Box, credsd gives developers the same command-line experience they rely on today while sealing sign-in sessions and static secrets away from local processes and AI agents, as shown in Figure 2:

For developers: You continue to use aws login, aws sso login (coming soon), and aws configure exactly as you did before. The first time you sign in, the AWS CLI asks once whether to let credsd seal your session using your machine’s secure hardware, covering standard sign-ins and extended sign-in sessions of up to 90 days. From that point on, credsd refreshes sessions in the background and vends short-lived credentials on demand to the AWS CLI (during preview, AWS SDKs and tools can connect using a credential_process profile). For every AWS credential source, what comes back from the daemon is a session, never long-term credentials.

For security teams: Long-lived refresh tokens, signing keys, and static IAM access keys are encrypted at rest under a key held by the machine’s secure hardware or keychain, so a copied file is no longer a usable credential. Every credential request is recorded locally with the kernel-reported uid, process ID, and executable path of the caller. When paired with Strands Box, AI agents can reach AWS and third-party APIs from inside a contained sandbox without the credential being placed in the agent’s environment.

Securing everyday AWS CLI workflows (preview)

Moving an existing macOS or Linux workstation off plaintext files takes only a few minutes inside the AWS CLI. Some AWS CLI commands are available in today’s preview (aws login and aws configure for new profiles), while others are coming soon. See preview scope and limitations for the full list.

Step 1: Install the daemon through the AWS CLI

Update to the latest AWS CLI version that supports the credential daemon, then run aws configure credential-daemon install to download the signed platform package and register the background service:

$ aws configure credential-daemon install Installed aws-credential-daemon for this user. Linked ~/.aws/credential-daemon.sock to /Users/alice/.../credential-daemon.sock. Your next sign-in will ask whether to store its session here.

Installing the daemon doesn’t change your profiles. On Linux, running the same command installs aws-credential-daemon as a system service with sudo so it works across multiple users (other users on the machine run aws configure credential-daemon link).

Step 2: Seal your sign-in sessions automatically

The next time you sign in with aws login or aws sso login (coming soon), the CLI detects credsd and asks once whether to move that profile into the daemon:

$ aws login --profile dev The credentials daemon is installed on this machine. Store this profile's session there instead of in ~/.aws? [Y/n] y Signed in as arn:aws:sts::123456789012:assumed-role/Dev/alice Credentials are stored in the credential daemon. Use "--profile dev" to use the new credentials, such as "aws sts get-caller-identity --profile dev"

Your answer is saved to the profile in ~/.aws/config, any plaintext session file in ~/.aws/login/cache/ is deleted, and future sign-ins for dev go straight to credsd without prompting again. The profile is left holding only the storage choice and the name of its credential in the daemon, credential_storage = daemon and credential_daemon = <name>, neither of which is a secret.

Step 3: Migrate existing static IAM access keys

For new profiles, you can seal IAM access keys directly in the daemon using aws configure. To move an existing profile’s IAM access keys out of ~/.aws/credentials during the initial preview, seal the key using the creds CLI:

$ creds bootstrap --credential ci aws-iam-user \ --access-key-id AKIAIOSFODNN7EXAMPLE \ --region us-east-1

Creds prompts for the secret access key and seals the key in credsd, which exchanges it for temporary AWS Security Token Service (AWS STS) GetSessionToken credentials on demand. After you configure your ci profile to the daemon using credential_process in ~/.aws/config and delete the plaintext entry from ~/.aws/credentials, consider rotating the key in IAM, because old copies in backups or dotfiles remain usable until you do.

Coming soon in a later preview update, you will also be able to run aws configure migrate-credentials --all --dry-run to preview which existing profiles would be included in a bulk move and migrate them in one step through the AWS CLI. Even so, a long-term credential that’s never created in the first place is more secure, so use aws login or aws sso login whenever possible.

Running AI agents safely with isolation

Sealing credentials in credsd stops an AI agent or a malicious script from reading long-lived tokens and static keys off your hard drive. However, if an AI coding agent runs directly as your OS user without containment, it can still ask the CLI or SDK for a short-lived credential and act with your full developer permissions.

To give AI agents access to AWS and third-party services without exposing credentials to the agent process, Strands Box integrates with credsd, fetching credentials directly from the daemon with no AWS CLI profile or credential_process in between.

First, store the agent’s credential in credsd using the creds client:

$ creds bootstrap --credential oncall aws-idc-sso \ --start-url https://d-1234567890.awsapps.com/start --sso-region us-west-2 \ --account-id 123456789012 --role-name OncallAgent \ --identity-type agent

creds bootstrap declares a new credential configuration in the daemon, where --credential sets the name (oncall in this example) used to reference it. aws-idc-sso is one of the credential sources credsd supports, alongside AWS Sign-In sessions, IAM access keys, IAWS IAM Roles Anywhere certificates, and non-AWS token sources. --identity-type agent marks the credential as belonging to an agent rather than a person, which governs which environments and callers can use it. Run creds list anytime to see the credential names currently sealed in your daemon.

Next, name that credential in the box’s egress route instead of passing AWS keys into the agent’s environment variables:

# box.toml [egress.aws] destinations = ["*.amazonaws.com"] secret.ref = "credsd://oncall"

Allow the same destinations in the box’s Dogwood policy (policy.dw), then start the box:

$ box run --config box.toml

When the agent calls AWS, the Strands Box egress gateway asks credsd over its local Unix socket for a short-lived session for oncall and SigV4-signs the request as it leaves the box. Inside the sandbox, the agent only ever sees placeholder keys, while credsd keeps the sign-in sealed on the device, refreshes it in the background, and records each request in its local audit log.

The same pattern extends to third-party tokens. A sandboxed coding agent can call GitHub using an [egress.github] route. By sealing your GitHub token in credsd with creds bootstrap instead of exporting it in your shell, Strands Box injects the token into outbound requests as an Authorization: Bearer <token> header at the egress gateway without the secret ever sitting in your shell history, on disk, or in the agent’s sandbox:

[egress.github] destinations = ["github.com"] secret.ref = "credsd://github" secret.type = "token" secret.placement = "header" secret.inject = "always"

Bounding what the agent can do

While isolation keeps the credential out of the agent’s reach, a scope-down ceiling bounds what that credential can do if the agent is directed to somewhere you didn’t intend.

When credsd issues credentials for an agent’s environment, it applies an inline scope-down policy at issuance through sts:GetScopedCredentials, so the session AWS returns is already narrower than the role behind it. Because the limit is applied by AWS when the credential is created rather than enforced locally, it travels with the credential, and nothing holding that session can widen it.

Combining a dedicated IAM role for the agent with an inline sts:GetScopedCredentials policy gives you two independent guardrails, a role scoped to agent tasks, and an individual session narrowed to the specific run.

What this means for your security posture

Zero credential visibility: Strands Box fetches the credential and signs requests at the egress boundary, so it’s never placed in the agent’s environment variables or written into the sandbox file system. Even if the agent is compromised by a prompt injection, there’s no credential file or environment variable inside the sandbox to exfiltrate.

Unified custody across AWS and third-party APIs: In addition to AWS credentials, credsd can seal OAuth tokens, bearer JSON Web Tokens (JWTs), and static API keys for third-party services. A workstation then keeps one local custody boundary across every service it authenticates to, rather than a separate solution per provider.

Things to consider

Keep these design points in mind as you migrate your teams.

Clean up leftover plaintext keys: If static keys remain in ~/.aws/credentials or shell profiles (.bashrc, .zshrc), AWS SDKs resolve them first and local agents can still read them off disk. Move existing static keys into credsd and remove exported shell keys during setup.

Verify your OS storage tier: credsd seals the master key in the data protection keychain on macOS and in a TPM 2.0 on Linux, and credsd status reports the backend the installed service uses. On a host without the hardware TPM, installation fails rather than downgrading. When that happens, an administrator can explicitly choose the file backend, which keeps the master key in a 0600 file and therefore depends on full-disk encryption (such as LUKS or FileVault) for protection at rest. Treat that as a deliberate exception, not a default.

Use dedicated roles for CloudTrail attribution: credsd logs caller process details and tags known agents locally, but this best-effort telemetry stays on the host. To reliably separate agent and developer actions in AWS CloudTrail, assign the agent a dedicated IAM role paired with sts:GetScopedCredentials.

Preview limitations for AWS SDKs: AWS CLI integration with credsd is currently in preview on macOS and Linux. Because moving a profile into credsd removes plaintext files that AWS SDKs currently expect to read, local SDK applications must use a credential_process profile workaround during preview. See Installing AWS Credential Daemon for the configuration snippet and recovery steps.

Conclusion

AWS Credential Daemon (credsd) takes long-lived secrets out of readable files on the workstation without changing how developers work. By partnering directly with the AWS CLI, credsd moves developers off plaintext storage with a single question per profile and provides hardware-sealed validation for agentic and CLI workloads alike.

AWS Credential Daemon is open source under the Apache 2.0 license. Download it or contribute to the project at the AWS Credential Daemon GitHub repository.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Abhi Yadav

Abhi is a Principal Product Manager at Amazon Web Services. His work centers on giving customers practical controls to govern what AI agents can access and do in the cloud. He’s spent 20 years in identity and access management, spanning workforce identity, access governance and, more recently, agentic identity. Prior to AWS, he led product efforts at Google to shape controls for AI security. Abhi is an active contributor to security standards and to the development of the broader IAM community.

Khaled Sinno

Khaled is a Principal Engineer at Amazon Web Services. His current focus is on identity and access management in AWS and more generally on providing identity and security controls for customers in the cloud. In the past, he’s worked on availability and security within AWS RDS (databases) while also contributing more broadly to the security space of database and search services. Prior to AWS, Khaled led large engineering teams in the FinTech industry, working on distributed systems in finance and trading platforms.

Jeff Lombardo

Jeff is a Solutions Architect expert in identity and access managment, application security, and data protection. Through 17 years as a security consultant for enterprises of all sizes and business verticals, he delivered innovative solutions with respect to standards and governance frameworks. Today at AWS, he helps organizations enforce best practices and defense in depth for secure cloud adoption.

### [Preparing For The Quantum Era: An Executive Roadmap For Post-Quantum Cryptography](https://www.zscaler.com/blogs/security-research/preparing-quantum-era-executive-roadmap-post-quantum-cryptography)
2026-12-04 · Zscaler ThreatLabz · Zscaler
Evidence: first-party · single source · full text

> Organizations must not introduce new security blind spots that threat actors can exploit for malware delivery and data exfiltration

IntroductionPost-quantum cryptography (PQC) has been on the radar of enterprise security leaders for the past several years but has largely been treated as a multi-year compliance horizon. However, recent advances in AI-assisted cryptographic research have heightened the urgency of transitioning to quantum-resistant cryptography, turning PQC readiness from a long-term planning exercise into an immediate architectural priority. It is critical for security leaders and boards to separate signals from noise. While recent advances in the math solving abilities of Frontier AI models is putting pressure on current encryption standards that secures digital communication, there is no immediate security threat and current PQC standards remain secure. Here’s a roundup of recent updates: On December 2, 2026, the National Security Agency (NSA) issued an advisory calling for an accelerated transition to PQC to protect national security systems. That same day, the UK’s National Cyber Security Centre (NCSC) reinforced the need for urgent migration efforts. These developments build on broader global efforts, including the European Commission's recommendation for a coordinated PQC transition roadmap, published in April 2024.Industry trust anchors are moving just as decisively. Today, Google Chrome announced that they are moving to distrust elliptic curve cryptography (ECC) P-256 certificate authority (CA) keys beginning in March 2027, giving organizations months, not years, to adapt affected certificate hierarchies. Whether enforced by national security directives or browser-enforced root cutoffs, the signal to CISOs is unmistakable: widely deployed cryptographic baselines can shift on compressed, externally dictated timelines, making continuous visibility and architectural agility non-negotiable. What Zscaler RecommendsAt Zscaler, we strongly support the accelerated transition to PQC and recommend that enterprise security leaders focus on the following:Maintain continuous cryptographic visibility and discovery. Security teams must retain detailed inventories of algorithm deployments, operational cryptographic footprints, and legacy systems that present modernization challenges.Adopt PQC compliant algorithms for secure communications to protect against harvest now, decrypt later (HNDL) attacks.Embed cryptographic agility into enterprise architectures. Enterprise leaders should assess emerging technology investments based on their structural capability to adapt to future cryptographic developments rather than static algorithm support, enabling algorithm replacement while minimizing disruption to underlying infrastructure.Avoid blind spots by deploying comprehensive data and cyber protection. Perform real-time, wire-speed TLS inspection using quantum-safe key exchange algorithms. How To Establish An Enterprise Quantum Readiness ProgramStep zero is to designate an executive sponsor and migration lead for the program, consistent with the federal guidance outlined in the Office of Management and Budget (OMB) Memorandum M-26-15. A durable enterprise PQC program starts with empirical discovery on the wire, replaces static spreadsheets and vendor questionnaires with continuous visibility, and sequences remediation based on data longevity and business risk. We recommend structuring enterprise PQC execution across three prioritized tiers:Tier 1: Crown-jewel applications and long-lived sensitive data: Inventory cryptographic usage and prioritize systems handling regulated financial records, patient health data, national security or sovereign data, core intellectual property, and authentication/identity infrastructure. Sequence internet-facing applications and remote access entry points first, where untrusted network paths can increase the risk of passive packet capture easiest by adversaries, before progressing to internal east-west private application traffic.Tier 2: Critical third-party vendors, SaaS platforms, and API ecosystems: Your data's quantum resilience is bounded by the weakest link in your digital supply chain. Continuously audit actual TLS versions and key exchange groups negotiated with SaaS providers, payment processors, and B2B API endpoints, and incorporate formal PQC roadmap milestones and crypto-agility service-level agreements (SLAs) into third-party procurement and governance.Tier 3: Remaining enterprise workloads, legacy infrastructure, and IoT/OT: Establish a phased modernization schedule tied to software lifecycle refreshes. Where legacy mainframes, medical devices, or industrial OT controllers cannot natively support TLS 1.3 with hybrid key exchange using ML-KEM, implement Zero Trust compensating controls to minimize public network exposure via Zscaler Private Access (ZPA) user-to-app segmentation. Operationalizing NSA Guidance For PQC MigrationThe NSA’s December 2026 advisory outlines six immediate actions to accelerate the transition to PQC. The following table maps these recommendations to best practices and highlights how Zscaler can help organizations operationalize them.NSA GuidanceBest PracticeHow Zscaler Can HelpInventory where cryptography is currently usedBuild and maintain a cryptographic inventory that identifies where cryptography is used, which algorithms and certificates are in place, and which systems should be prioritized for PQC migration.The PQC Visibility Report and Logging feature in the Zscaler Zero Trust Exchange (ZTE) can help organizations gain visibility into cryptographic usage and identify where classical or weak cryptography remains in use. Move TLS services to TLS 1.3 with approved crypto profilesUpgrade TLS services to TLS 1.3 using approved cryptographic profiles, and prioritize internet-facing, high-value, and sensitive data applications first.Zscaler’s quantum-ready Zero Trust Security Access Service Edge (SASE) supports hybrid PQC key exchange. Additionally, TLS version requirements can be prescribed as part of inspection policies. Crypto agility can help set TLS cipher suites, protocol versions, and key-exchange groups, providing flexibility in crypto usage. Stand up PQC Certificate Authorities (CA) and roots of trustPQC-ready CAs and roots of trust to support quantum-safe authentication, certificate issuance, and future migration of PKI-dependent systems.Enterprises can leverage Zscaler to bring their own trusted certificates or distrust existing certificates from truststore for TLS inspection.Organizations should modernize their PKI for PQC-signed certificates by selecting providers that support standardized PQC signature algorithms and the establishment, governance, and lifecycle management of enterprise root and intermediate CAs.Replace or reconfigure certificates, PKI, and codesigningReplace or reconfigure certificates, PKI, and code signing processes to use approved, PQC-ready algorithms and support crypto-agile certificate management.Zscaler can provide the visibility as well as cryptographic agility through Zscaler and custom CA trust updates and configurable TLS policies, while enterprise PKI and software supply-chain teams manage certificate replacement, certificate lifecycle, and migration to PQC code signing.Update and upgrade software and firmware to enablePQCUpdate software, firmware, and cryptographic libraries to versions that support PQC or hybrid cryptography, prioritizing systems that protect sensitive or long-lived data.ZTE provides a cloud-delivered control point that can help organizations adopt new cryptographic capabilities centrally. This supports crypto agility by reducing reliance on device-by-device upgrades for some traffic paths, while organizations continue updating applications, software, and firmware.Triage non-upgradable systems and add live detection for residual weak cryptographyIdentify systems that cannot be upgraded, assess their risk, apply compensating controls, and monitor for residual weak cryptography until they can be replaced or retired.The PQC Visibility Report and Logging feature in ZTE can help identify residual weak cryptography, while Zscaler Internet Access (ZIA) and Zscaler Private Access (ZPA) can help reduce exposure. Table 1: NSA guidance for PQC migration, corresponding best practices, and supporting Zscaler capabilities. How Zscaler Can HelpZscaler has invested in building post-quantum cryptography capabilities that address core requirements. Establishing cryptographic postureZscaler's inline architecture provides automated, continuous cryptographic discovery based on actual traffic, giving organizations ground-truth visibility into cryptographic capabilities across users, devices, and specific transactions. The Zscaler PQC Visibility Report is a dedicated dashboard within the Zscaler Zero Trust Exchange (ZTE) that gives security teams a real-time view of:Enterprise-wide cryptographic traffic segmentation: Granular analytical metrics designed to assist security teams in sequencing phased modernization priorities across corporate workloads.PQC-compliant user activity: Real-time identification of specific users and sessions active in negotiating post-quantum key exchange mechanisms across TLS traffic.Outdated cryptographic protocol dependencies: Identification of legacy TLS implementations incapable of supporting modern post-quantum cipher suites or hybrid algorithms.Vulnerable legacy key exchange exposure: Ground-truth discovery mapping where classical, quantum-vulnerable key exchanges persist and may present high operational risk.The following figure shows how the Zscaler PQC visibility report provides visibility into post-quantum key exchange adoption and TLS protocol use across enterprise traffic.Figure 1: Zscaler PQC Visibility Report (Analytics > Interactive Reports > Web Activity > Post Quantum Cryptography Visibility). Relevant cryptographic information is readily available in the detailed transaction logs and can be streamed through Zscaler's Nanolog Streaming Service (NSS) at enterprise scale. This enables organizations to support the development of a Cryptographic Bill of Materials (CryptoBOM), a structured inventory of all cryptographic dependencies across the enterprise. The following figure shows transaction level visibility into client-side and server-side key exchange algorithms.Figure 2: Transaction-level cryptographic visibility.Enabling quantum-safe TLS inspection for cyber & data protectionBy leveraging hybrid post-quantum key exchange mechanisms, Zscaler’s inline architecture pairs classical Elliptic-Curve Diffie-Hellman Ephemeral (ECDHE) algorithms with ML-KEM, standardized under FIPS 203. This hybrid strategy is widely recommended as a resilient transition path over sole reliance on post-quantum ciphers, providing robust Defense-in-Depth (DiD) where adversaries must break both classical mathematical problems and PQC primitives to compromise traffic.The following figure illustrates how the Zscaler Zero Trust Exchange (ZTE) supports quantum-safe communications across enterprise traffic ensuring comprehensive cyber and data protection with TLS inspection.Figure 3: Quantum-safe connectivity through the ZTE.Delivering cryptographic agility at scale Zscaler enables enterprise security teams to establish fine-grained control over algorithm enforcement across diverse operational contexts. Security administrators can construct targeted policies mandating hybrid key exchange mechanisms across standard enterprise traffic paths while strictly requiring standalone ML-KEM algorithms for environments subject to regional compliance requirements and mandates. These governance controls can be tailored dynamically across specific user groups, data sensitivity tiers, or regulatory frameworks. Zscaler Cloud Telemetry: PQC Adoption in 2026Because the Zscaler Zero Trust Exchange (ZTE) sits inline across global enterprises and critical infrastructure providers, our cloud telemetry offers a unique view of the adoption of PQC across real enterprise traffic and reveals where gaps remain.Across the Zscaler cloud, client adoption of quantum-safe algorithms is progressing, with quantum-safe key exchange algorithms offered in more than half of observed transactions each month from January through November 2026, as shown in the figure below. Figure 4: PQC vs. non-PQC transactions from January through November 2026.From January through November 2026, more than 50% of observed transactions offered PQC each month, peaking at nearly 56% in June. This trend is consistent with broader PQC adoption in browsers such as Chrome, Firefox and others. The following figure shows the monthly volume of PQC-secured transactions across the Zscaler cloud from June through November 2026.Figure 5: Monthly volume of PQC-secured transactions from June through November 2026With the recent developments pointing out potential risks with existing cryptographic standards, we expect the PQC adoption to increase rapidly over the coming months. ConclusionWhile PQC readiness is not a new enterprise security priority, recent developments have increased the urgency of migration. Migrating to quantum-safe algorithms is only part of the equation. As advances in AI-assisted cryptographic research continue to reshape the cryptographic landscape, enterprises must approach this transition with agility to adapt to evolving security and compliance requirements while maintaining business continuity. Equally important, organizations must ensure that their security stack is engineered to inspect post-quantum traffic at hyperscale. Organizations must not introduce new security blind spots that threat actors can exploit for malware delivery and data exfiltration. By unifying continuous cryptographic discovery, wire-speed TLS inspection with quantum-safe algorithms, sovereign key control, and Zero Trust segmentation on a single cloud-native platform, Zscaler empowers security leaders to secure their organizations for the quantum era while strengthening their defenses in the present.To explore how Zscaler can accelerate your organization's PQC roadmap, visit Zscaler Quantum Security, or speak with your account team to review the PQC Visibility Report in your environment today.

### [Fast, Governed Cloud Response: Wiz Cloud Remediation and Response Is Now Generally Available](https://www.wiz.io/blog/wiz-cloud-remediation-and-response-generally-available)
2026-12-04 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> Wiz Cloud Remediation and Response, now generally available, gives teams a fast, governed way to break attack paths before a patch exists or a permanent fix ships

Security teams are closing out the year with more to protect against and fix than ever before. Attackers are using AI to find and weaponize vulnerabilities faster than vendors can patch them, while agentic frameworks like ARTEX turn exposures into cloud access in hours. Wiz Research has watched them spray credentials, abuse workload identities, and pivot from CI into production the way an administrator would.

When an attack runs through the cloud control plane, the response can too. Revoking a role, isolating a workload, or blocking public access can break an attack path long before a patch ships. Yet most teams still make those changes through custom scripts and console clicks, with no shared playbook, no guardrails, and no record of who changed what.

Wiz Cloud Remediation and Response, now generally available, gives teams a fast, governed way to break attack paths before a patch exists or a permanent fix ships. Teams deploy least-privilege actions in their own cloud, pre-approved and recorded on every run, with revertible options to roll back a change if something breaks or once the permanent fix is live. Whether an analyst triggers an action from an Issue, Green Agent recommends it in a remediation plan, or Wiz Workflows picks it up automatically, containment and mitigation are ready to run the moment the risk appears.

How Cloud Remediation and Response Works: Execution in the cloud, orchestration in Wiz

Breaking an attack path fast sometimes takes just a single change in the cloud. Wiz Cloud Remediation lets teams make that change without disrupting the business or going beyond pre-approved containment measures.

Execution stays inside their own cloud. Teams deploy only the actions they select from Wiz’s pre-built actions catalog or can create custom ones. Each runs in its own lightweight container with strictly the permissions that single task requires. When a fix is triggered, the in-cloud container executes it locally and the result streams back to Wiz.

That design gives teams control at every stage of a change:

Before it runs: Teams can build and version their own custom Python Remediation Actions or leverage pre-built Wiz Actions, inspecting each action's code, required permissions, and revert support upfront. Before updating to any new version, custom or built-in, they can compare code and permission changes against what is deployed. To protect critical environments, role-based access governs who can trigger which actions, with disruptive changes restricted to privileged roles.

While it runs: Every execution streams real-time status to the Run History tab in Wiz, capturing what ran, where, who triggered it, and the outcome, along with a side-by-side view of the cloud resource before and after the change. If an action fails, teams can ask Mika AI to troubleshoot what went wrong

After it runs: For revertible actions, a snapshot of the resource is captured first, so teams can roll it back to its previous state if it affects a live workload.

Every change is scoped, traced, and built for safe recovery, which is what gives teams the confidence to automate more of their containment or mitigation measures over time.

Self-improvement with Green Agent, Workflows, and Cloud Remediation

Deployed actions give teams the tools to act safely in their cloud. Pairing them with Green Agent’s remediation guidance and Wiz Workflows is what lets teams respond at the speed required for these agentic attacks.

Take this critical Issue: an internet-exposed compute instance running a vulnerable workload with an overly permissive IAM role attached, creating a direct path to production data. When the Issue opens, Green Agent investigates the environment to determine a verdict, identify the owner, and build Remediation Plans to break the attack path fast.

Based on the guidance in each Remediation Plan, Green Agent surfaces the matching Wiz Cloud Remediation actions already deployed in the environment, like detaching the over-privileged role or isolating the instance, giving teams an immediate way to execute the plan and reduce the risk.

Now to respond as fast as it's discovered, teams can put that plan straight into a Wiz Workflow. When the Issue triggers, the Workflow evaluates Green Agent’s recommended Remediation Plan and lets teams decide how each action in the plan is handled - pausing for human approval before running a Wiz Cloud Remediation action, or automatically opening a pull request/triggering a coding agent handoff when a code change is recommended. Once the cloud action runs and Wiz verifies the change on rescan, the Issue closes automatically.

More ways teams use Wiz Cloud Remediation

Breaking urgent attack paths is a priority in this landscape. However, for general security, cost, and hygiene, teams can use the same governed model:

Incident containment: Isolate compromised VMs from the network, suspend instances, stop suspicious container tasks, or disable serverless functions during an active Threat.

Posture and exposure fixes: Close 0.0.0.0/0 network rules, remove public access from databases and storage buckets, enforce bucket protections like versioning, and deactivate stale IAM access keys.

Cloud cost and custom standards: Cut wasted spend by removing stale unattached volumes, upgrading legacy storage types, or enforcing S3 lifecycle rules. Teams can also upload custom Python actions to enforce internal standards like tagging and encryption, or to automatically deploy the Wiz Runtime Sensor on uncovered EC2 instances.

Respond at attack speed with trusted autonomy

Attackers are already moving at machine speed inside the cloud control plane. Wiz Cloud Remediation, paired with Green Agent and Wiz Workflows, gives security teams the speed to break attack paths just as fast, while keeping permissions, approvals, and execution inside their own cloud.

Wiz Cloud Remediation is generally available today across all major clouds. Check out the documentation (login required) to get started, or request a demo.

### [Introducing Wiz for SaaS: Protect Critical Business Platforms with the Security Graph](https://www.wiz.io/blog/introducing-wiz-for-saas-security)
2026-12-02 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> Find Sensitive Data and Secrets in SaaS In August 2025, attackers used OAuth tokens stolen from the Salesloft Drift integration to pull data from Salesforce orgs, then searched...

SaaS applications like Salesforce, Microsoft 365, Slack, Claude Platform and Databricks now run as production infrastructure. They hold companies’ customer records, files and conversations. They are also platforms in their own right, with their own connected application ecosystems and toolkits for building and running AI agents. The risks that apply to the cloud also apply to SaaS, and attackers are increasingly targeting these platforms, leveraging credentials to move laterally from cloud to SaaS or vice versa.

To secure SaaS applications in the AI era, teams need to treat them as part of the broader enterprise attack surface. This means going beyond checklist reviews of app configurations to understand interconnected risk across SaaS apps, cloud, identities, and data. Teams should evaluate SaaS risk the same way they evaluate cloud risk, based on the exposures and attack paths that lead to their crown jewels.

That's why we built Wiz for SaaS Security. We add your SaaS apps and the AI agents built inside them to the Wiz Security Graph, where your cloud, code and runtime already live. Wiz secures 60+ SaaS platforms as a new part of your enterprise stack, covering posture management, data security, AI security, threat detection and exposure management with Red Agent. Because it all sits in one graph, Wiz finds the toxic combinations that cross between SaaS and cloud, including attack paths in both directions, so teams can prioritize real exploitable risk in the workflows they already use.

Find Toxic Combinations Across SaaS and Cloud

The riskiest SaaS exposures are the ones no single team can see, because each piece sits in a different tool. For example, your service team runs a customer portal on the Salesforce Experience Cloud, and its guest settings let visitors who never log in read support cases. A file attached to one of those cases holds an access key that an engineer shared while troubleshooting. Anyone on the internet could open the case, copy the key and use it to read data in a production cloud bucket.

The Salesforce admin sees a guest access setting, the data team sees a secret in a file, and the cloud team sees an IAM identity with read access to a bucket. Wiz connects them into one critical issue that shows the full path, from the public portals to the production data, and Red Agent confirms from the outside that guest users can reach the portal's data.

Paths run the other way too. A publicly readable cloud bucket that holds a Salesforce or Databricks secret gives anyone who finds it a way into those apps, and Wiz flags it as critical.

Salesforce powers our core revenue operations, but ensuring it is properly configured and mapping all of its cloud and third-party connections was complex and time consuming. With Wiz bringing Salesforce into the Security Graph, our team finally has single-pane-of-glass visibility into identities, data paths, and cross-environment risks.

Chris Wooding, Head of Security, PayPoint

Manage SaaS Posture by What each Finding Exposes

Most SaaS exposure starts with a setting that looks routine on its own, such as an admin account without MFA or a service account with permissions no one has reviewed. Service accounts, API tokens and third-party apps often hold the broadest permissions and get the least review.

Wiz checks SaaS configurations, identities and third-party apps against built-in rules and CIS and vendor benchmarks. Because Wiz has full graph context, it prioritizes these findings by checking which ones lead to sensitive data, or to secrets that open your cloud so your team knows what to prioritize.

Prove What's Exploitable with Red Agent

SaaS apps often have components that are public by design, such as Salesforce sites, ServiceNow portals and public knowledge bases. If the platform is configured incorrectly, these public entry points can expose sensitive data that was never meant to be public. Red Agent tests your SaaS apps the way an attacker would, probing platform misconfigurations and leveraging custom logic, and confirms which exposures can be exploited.

Picture a partner portal built on Salesforce experience cloud. Guests can open its public pages, and signed-in partners see their deals, contracts and support threads. Red Agent attacks the portal as a guest, and if it reaches partner-only records, the portal owner gets proof of exactly what's exposed and how to reproduce it.

Secure the AI Agents Built in Your SaaS Apps

Sales, service and IT teams now build agents inside the platforms they already use, and each agent is an identity with access to company data and tools that can act on it.

Wiz brings the agents built in Agentforce, Microsoft 365 Copilot, Copilot Studio, Claude Enterprise, Claude Platform, ChatGPT Enterprise, OpenAI Platform, ServiceNow Assist and Slack into one inventory with the AI you run in the cloud. For each agent, Wiz shows the identity it runs as, the data it can reach and the tools it can call, and flags the combinations that put your data and cloud at risk.

Take an agent built in a SaaS app that anyone in the company can use, with an AWS access key sitting in the data it draws on. A single prompt injection could get the agent to hand over that key, and the person who sent it could use the key to reach the AWS resources it protects. Wiz flags the combination as one issue, and Green Agent recommends limiting who can use the agent and rotating the key, which closes the path from the agent into your cloud.

Find Sensitive Data and Secrets in SaaS

In August 2025, attackers used OAuth tokens stolen from the Salesloft Drift integration to pull data from Salesforce orgs, then searched that data for AWS keys and other credentials, according to Google Threat Intelligence Group.

People paste credentials into tickets, records and chat messages while they work, and the Drift attackers went looking for exactly that. A sensitive file is only part of the risk. The rest is who can read it and what a secret inside it opens.

Wiz scans files and records in SaaS apps for personal, health and payment data and for secrets, using the same classifiers it runs on your cloud storage. For each finding, Wiz shows which users, service accounts and AI agents can reach it, and what each secret opens in your cloud or another SaaS app.

Democratize SaaS Security in the Workflows You Already Use

SaaS security findings are typically siloed in a tool that only the app admin checks, disconnected from the rest of your infrastructure context and outside of the security team’s workflows. With Wiz, they show up in the same issues queue as your cloud security findings, prioritized alongside everything else based on actual risk. Green Agent analyzes each issue and generates a remediation plan, and Workflows can send it to whoever owns the app in their preferred tools so a Salesforce misconfiguration goes to the Salesforce admin as a Jira or ServiceNow ticket while the security team keeps the full picture.

Get Started

Wiz for SaaS Security goes beyond SSPM. Every SaaS finding comes with Security Graph context. Red Agent confirms which exposures on your public Salesforce sites can be exploited. Wiz also scans the files and records inside your SaaS apps for sensitive data and secrets.

Wiz for SaaS Security supports your major platforms including Microsoft 365, Google Workspace, Atlassian, ServiceNow, Salesforce, Slack, Databricks, Copilot Studio and Claude. While already supporting 60+ platforms, we’re continuing to bring more business apps, data platforms and AI agent builders into the Wiz Security Graph.

If you're a Wiz customer, visit the SaaS Security documentation (login required) to connect your first app and see your SaaS findings next to your cloud issues. If you're new to Wiz, request a demo and see the paths that run between your SaaS apps and your cloud.

### [Google Adds New Security Features to Android Advanced Protection](https://www.infosecurity-magazine.com/news/google-updates-android-advanced/)
2026-12-02 · Infosecurity Magazine
Evidence: press · 2 sources · full text

> Android now blocks access to Developer Options during calls with unknown contacts, helping prevent attackers from exploiting these settings during social engineering attempts

Other changes in Advanced Protection include the ability for its users to temporarily disable the mode for up to three hours and automatically switch back on afterwards.

It will also be integrated into Android Enterprise support, meaning that organizations can now enforce Advanced Protection across managed Android devices through security policies.

Additional Android Security and AI Features

Beyond these updates, Google has introduced additional security and call protection features to Android.

Android now blocks access to Developer Options during calls with unknown contacts, helping prevent attackers from exploiting these settings during social engineering attempts.

Google is also bringing Gemini Nano-powered Call Screen to Pixel 11 and newer devices in the US. The feature uses on-device AI to handle conversations with unknown callers more naturally, asking follow-up questions when callers are vague. It supports automatic and manual call screening, provides live conversation transcripts and helps identify spam, scams and robocalls. The feature is also available on paired Pixel Watches.

Additionally, Android users can now require authentication before accessing specific Quick Settings tiles while their device is locked, providing an extra layer of protection against unauthorised access.

Expanded Android Scam and Fraud Protection

Finally, Google has expanded support of several of its scam and fraud protection controls to new countries:

Fake Call Detection has expanded to India, making the feature available worldwide

Google Messages Scam Detection has expanded to India and Japan

Phone by Google Scam Detection has been made available on eligible Pixel devices across 15 markets, including India, Japan, Singapore, Indonesia and Poland, with additional availability on selected Samsung Galaxy devices in the US, Canada, India and Japan

Take a Message scam detection has expanded to India (in English and Hindi), Japan, Germany, France, Spain, Italy, Canada (in French)

Image credits: Eza_Nanda / Peace-loving / Shutterstock.com

Read now: Google Introduces New AI-Powered Scam Detection Features for Android

### [Claude Managed Agents for Amazon Bedrock is now available in public preview](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock)
2026-12-02 · Claude Blog · Anthropic
Evidence: first-party · single source · full text

> Manage incidents, patch vulnerabilities, and write detection rules to protect against threats

Claude Managed Agents for Amazon Bedrock is now available in public preview. Bedrock customers can build autonomous agents with the infrastructure and data processing managed by AWS.

This release gives AWS customers another way to build with Claude Managed Agents, alongside Claude Platform on AWS (opens in new tab).

Building agents with Claude on Amazon Bedrock

Claude Managed Agents (opens in new tab) is a suite of composable APIs for building and deploying agents at scale, with the harness, security controls, and infrastructure to get long-running agents into production. The harness is tuned to Claude, so tool calls, context handling, and retries match how the model behaves. Teams on Amazon Bedrock can now build with Claude Managed Agents under the governance and infrastructure they already use.

Bedrock governance

AWS operates Claude Managed Agents for Amazon Bedrock. Your prompts, outputs, agent memory, and session history stay within AWS, and the tools and environment your agents use to run code stay in your own AWS account. Security and compliance teams can govern agents through their usual Bedrock reviews and policies. Encryption at rest, IAM policies, and CloudTrail are included.

AWS infrastructure

Claude Managed Agents for Amazon Bedrock inherits the same AWS primitives your teams build on today, enabling them to add agents to existing workflows:

Agent tools run in AgentCore Runtime sandboxes in your own AWS account, with one container per session.

Agents can use files mounted from your Amazon S3 bucket, and reach MCP tools and internal systems through AgentCore Gateway, which holds credentials and applies the IAM roles you define.

Ways to use Claude Managed Agents for Amazon Bedrock

Claude Managed Agents is ideal for long-running, complex work that spans many systems.

Developers can build agents to:

Rewrite codebases in a new language, refactor logic, or replace outdated APIs to modernize legacy systems.

Manage incidents, patch vulnerabilities, and write detection rules to protect against threats.

Run experiments, analyze the results, and iterate until they reach the target to speed up research.

Gather evidence, test controls, and report what needs to be fixed when running audits.

While Claude Managed Agents for Amazon Bedrock can serve any industry, public sector teams in particular will find it effective at putting agents to work on tasks like preparing benefits cases for staff review, document processing, or IT modernization, all under the AWS security controls they already run.

Early access customers include Above Security, Ripple, Nomura Research Institute, and KnowBe4, and they have been building and testing agents for complex, long-running work, including tasks with approval steps.

### [Announcing the general availability of AWS Assurance](https://aws.amazon.com/blogs/security/announcing-the-general-availability-of-aws-assurance/)
2026-12-01 · AWS Security Blog
Evidence: first-party · single source · full text

> As organizations adopt AI in more critical workloads, new governance requirements are emerging and the pace of regulatory change will only accelerate

Compliance teams are being asked to do more than ever. The number of regulatory frameworks they must satisfy keeps growing: SOC 2, PCI DSS, NIST 800-53, and increasingly AI-specific custom frameworks. Meanwhile, the infrastructure they must assess changes by the minute. Cloud environments are dynamic. Resources spin up and down, new services are adopted continuously, and AI agents now operate with a speed and autonomy that can cause environments to drift out of compliance faster than manual processes can detect. Yet, most compliance programs are still anchored to periodic, manual evidence collection and custom tooling. Governance, risk, and compliance (GRC) teams spend weeks gathering screenshots, spreadsheets, and configuration exports, only to repeat the entire exercise months later for the next audit cycle.

At Amazon Web Services (AWS), we’ve listened to hundreds of customers describe this gap. A compliance leader at a Fortune 500 healthcare company told us her team spends nearly three months per year collecting evidence, time that could be spent on proactive governance to stay ahead of risk. A financial services CISO described the frustration of passing one audit only to discover, weeks later, that a newly deployed resource had introduced compliance drift no one caught. These organizations aren’t lacking capability or intent. They’re held back by tooling that hasn’t kept pace with the environments they govern, tooling that focuses almost exclusively on technical checks while ignoring the non-technical controls like policy documentation, training records, and procedural evidence that most frameworks also require.

We built AWS Assurance to help close that gap. Today, I’m excited to announce the general availability of AWS Assurance, an AI-powered compliance service that is designed to replace the manual toil of periodic audit preparation with always-on audit readiness.

Introducing AWS Assurance

AWS Assurance continuously discovers resources in your AWS infrastructure across accounts and AWS Regions, collects evidence, and maps it to more than 15 built-in regulatory frameworks, with the ability to bring any other regulatory standard or your own company-specific requirements as a custom framework. But AWS Assurance goes beyond visibility. It’s built to close the loop. Every gap it identifies comes with priority-ranked, prescriptive remediation recommendations, helping your team understand what to fix and how to fix it. Compliance readiness becomes a continuous property of your environment rather than a point-in-time exercise. Here’s how it works.

Discovering what you have

You can’t comply with what you can’t see. In dynamic cloud environments, this is a real problem. Resources are provisioned through automation, teams deploy independently, and infrastructure changes constantly. Compliance programs that rely on static inventories inevitably develop blind spots. AWS Assurance continuously scans your environment and discovers new resources, starting with agents built on Amazon Bedrock AgentCore. Each resource is discovered and mapped to the controls it affects, without requiring your team to manually maintain an inventory. When something new appears in your environment, AWS Assurance discovers it.

Handling non-technical controls

AWS Assurance automates the evaluation of technical controls, such as encryption at rest, network access restrictions, and key rotation, scanning resources, and collecting evidence. For non-technical controls that require customer-specific artifacts such as documentation, AWS Assurance guides teams on what evidence to provide and evaluates whether the evidence meets the control requirement. This helps your team stay informed about what’s needed, whether the control is automated or requires human input.

Tailoring frameworks

Not every control in a framework applies to every organization. For example, a compliance framework might include controls for protecting data in on-premises storage, but if your organization operates entirely in the cloud, that control is irrelevant to your compliance posture. Without a way to account for this, teams waste time gathering evidence and remediating gaps for controls that don’t apply to them.

AWS Assurance provides managed frameworks to help you get started quickly, but you’re not limited to what’s already available. You can customize managed frameworks by marking controls or specific requirements as not applicable, so your assessments reflect only what’s relevant. When your needs go further, you can create custom frameworks to help your organization stay compliance-ready.

Prioritizing what matters

Not every finding demands the same urgency. A misconfigured IAM policy in a production account carrying sensitive health data is fundamentally different from a tagging inconsistency in a development sandbox. Yet most compliance tools present findings as flat lists, leaving teams to triage manually. AWS Assurance uses AI-powered evaluation to rank every finding by priority and pair it with prescriptive remediation recommendations, including step-by-step instructions and CLI commands that are ready to apply, so you know what to fix and how to fix it. Each finding includes the specific resource, account, and Region affected, eliminating the guesswork of tracking where the gap lives. This means your team can focus their limited time on the issues that carry the greatest risk across the broadest regulatory surface.

Collect evidence once, map it everywhere

Customers operating under multiple regulatory frameworks know the pain of duplicate work. The same encryption policy that satisfies a SOC 2 control might also apply to PCI DSS, and NIST 800-53, but traditional compliance programs require teams to collect and submit that evidence separately for each framework.

AWS Assurance helps address that duplication. It covers more than 15 regulatory frameworks spanning more than 4,000 controls, and evidence collected for one framework is automatically mapped to every other framework where it applies. For non-technical evidence like policy documents, certifications, and training records, evidence auto linking takes this a step further. You can bulk-upload your documentation and AWS Assurance maps each document to the controls it satisfies across all your active frameworks. You upload once and the coverage follows.

Built for the AI era

The speed and autonomy of AI agents can cause environments to drift out of compliance faster than traditional processes can detect. AWS Assurance helps organizations keep pace by running framework assessments continuously, so when a resource change happens, the assessment runs automatically, identifying any drift in compliance readiness. As organizations adopt agentic workloads, compliance programs need to keep pace. AWS Assurance scans AI agents alongside the rest of your infrastructure, starting with those built on Amazon Bedrock AgentCore, automatically collecting evidence and surfacing compliance drift in near real time. Your AI workloads are assessed against the same frameworks and held to the same standard as everything else in your environment.

Integrate with your existing workflows

AWS Assurance also provides a Model Context Protocol (MCP) server that lets you connect AI assistants and agents to your Assurance environment. You can use it to query compliance posture, review assessment results and evidence, and bring Assurance findings into your existing GRC, security, or developer workflows. Whether your team uses a centralized security operations platform or custom automation, the MCP server lets you embed compliance insights directly into your existing workflows.

Built on AWS, designed for trust

Trust is critical. We know that compliance evidence is sensitive. It describes your security architecture, your gaps, and your controls. AWS Assurance is built to earn trust by delivering reliable accuracy and control. The AI that powers AWS Assurance provides not just pattern-matching confidence, but provable, verifiable assessments of your compliance readiness state. It combines large language models purpose-trained on over 500,000 compliance-specific samples with automated reasoning, which acts as a built-in check to verify that outputs are accurate and complete. It decomposes each control into atomic criteria, evaluates evidence independently, and produces the same outcome every time, with human-readable explanations when there are gaps. And because AWS Assurance collects evidence directly from AWS CloudTrail, AWS Config, AWS Identity and Access Management (IAM), and AWS Organizations at the control-plane level, it automatically keeps pace with AWS launches and new infrastructure deployments. To store your evidence, you can choose between an AWS-managed immutable store or your own Amazon Simple Storage Service (Amazon S3) bucket with full control over encryption, residency, and retention.

What customers are telling us

The response from customers has reinforced our conviction that this approach is right. They’re telling us that what used to take months now takes weeks. Teams that were buried in evidence collection are instead working with stakeholders to improve their compliance posture. That’s the shift we set out to create, removing the manual toil from compliance and replacing it with an always-on approach to audit readiness.

Here’s what partners and customers are telling us:

“Compliance has historically been one of the most resource-intensive, manual disciplines in enterprise IT and one of the most consequential. AWS Assurance fundamentally changes that equation. By bringing AI-powered automation and continuous visibility to governance, risk and compliance, AWS is enabling organizations to move from periodic checkboxes to real-time confidence. Accenture is proud to partner with AWS on a solution that meets enterprises where they are – across frameworks, across stakeholders and across the entire compliance lifecycle.”—Tony Harris, Managing Director, Accenture Cybersecurity

“At Moeve, governance, security, and compliance are essential enablers of our cloud and AI strategy. AWS Assurance helps us gain continuous visibility into our compliance posture, replacing periodic manual evidence collection with streamlined, automated control validation. This reduces operational overhead while increasing confidence in our regulatory readiness.” —Rayco Martinez Hernandez, Head of Cloud Center of Excellence, Moeve

Looking ahead

The regulatory landscape isn’t getting simpler. As organizations adopt AI in more critical workloads, new governance requirements are emerging and the pace of regulatory change will only accelerate.

Today, AWS Assurance supports over 15 regulatory frameworks including SOC 2, FedRAMP, PCI DSS, and NIST 800-53, across more than 4,000 controls. We built AWS Assurance to be extensible across frameworks, adaptable to new compliance domains, and designed to evolve alongside the challenges you face. By automating evidence collection, continuously monitoring your environment, and delivering prescriptive remediation recommendations, it compresses audit preparation from months to weeks, freeing your GRC team to focus on strategic risk management.

AWS Assurance is available today with a 60-day free trial. Visit our website for pricing and demos, and documentation to explore setup, supported frameworks, and integration guides.

If you have questions about this post, contact AWS Support or start a new thread on AWS re:Post.

Rudra Mitra

Rudra is a Vice President at Amazon Web Services (AWS), where he leads product incubation, development, and commercial scaling for the company’s Security Services portfolio.

### [CrowdStrike Expands Strategic Collaboration with AWS Through Multi-Billion-Dollar Commitment to Secure AI at Global Scale](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-expands-strategic-collaboration-aws-through-multi)
2026-12-01 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 1, 2026-- AWS re:Invent 2026 – CrowdStrike (NASDAQ: CRWD) today announced an expansion of its collaboration with Amazon Web Services (AWS), backed by a

Aligning technology, investment, and go-to-market to make security foundational for the AI era AUSTIN, Texas & LAS VEGAS --(BUSINESS WIRE)--Dec. 1, 2026-- AWS re:Invent 2026 – CrowdStrike (NASDAQ: CRWD) today announced an expansion of its collaboration with Amazon Web Services (AWS), backed by a

### [Wiz Green Agent is now generally available: Remediate risks at AI speed](https://www.wiz.io/blog/wiz-green-agent-generally-available)
2026-12-01 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> Now, autonomous attack software can read that patch, deduce the flaw it fixes, and launch a working exploit without human intervention, as Google Threat Intelligence Group...

A security patch used to buy defenders time. Now, autonomous attack software can read that patch, deduce the flaw it fixes, and launch a working exploit without human intervention, as Google Threat Intelligence Group recently documented in the wild. In cloud intrusions like the Storm-0940 campaign tracked by Wiz Research, AI agents using the ARTEX framework handled the hands-on work and reached privileged cloud access in under three hours.

These attacks chain small exposures, such as a leaked credential, an over-permissive pod token, or an exposed CI secret, into a direct path to critical cloud assets. Remediation has to work in reverse. Breaking those chains of risk requires knowing which link is safest to cut, who owns it, and how to make the change without disrupting production. Manual triage struggles to keep pace with that clock.

Wiz Green Agent, now generally available, helps teams make that call and act on it right away. It investigates Issues across cloud and code, reaches a verdict, finds the owner, and builds remediation plans that break the risks in the toxic combination. With Green Agent in Wiz Workflows, teams can go from detected risk to verified risk reduction in minutes, guiding and automating their response at their chosen level of autonomy.

AI has enhanced coding velocity for engineers; the Green Agent from Wiz offers a similar increase in velocity for security engineering work.

Matthew Blackert Security Operations Manager, project44

Investigating Issues like a security expert

When attackers can reach privileged access so quickly, defenders can't afford to lose time in investigation: confirming whether a risk is exploitable and urgent, finding the right owner and figuring out a safe fix. Green Agent uses the full context of the Wiz Security Graph to run this investigation in minutes across five pillars:

Ownership Discovery: Correlates commit history, resource tags, cloud logs, CMDB integrations, Service Catalog mappings, and Projects to identify who owns the resource and who's best placed to fix it.

Verdict Analysis: Evaluates the attack path for mitigating controls, environment context, and past resolution history to decide whether an Issue requires remediation, warrants a severity adjustment, or can be ignored.

Code to Cloud Mapping: Traces the affected cloud resource back to the repository, IaC file, and commit that created it to pinpoint the root cause in code.

Remediation Plan Creation: Builds tailored plans to break the links in the toxic combination across contain, mitigate, fix, and harden strategies, plus security orchestration when runtime validation or additional connections are needed for better analysis. To execute plans or when fixes take time to apply, it suggests quick mitigation and containment actions via Cloud Remediation.

Code Fix Generation: Leverages deep code analysis to create Pull Requests and code fix guidance for coding agents.

The Green Agent that surfaces the most suited owner has been really helpful. We'd typically have to get the Wiz Issue and then go to our SIEM to look up changes to our cloud resources to find the right owner. With the Green Agent it's surfaced automatically in the Wiz Issue and is incredibly valuable in finding the right person so our developers can quickly remediate.

Eric Tu, Product Security Engineer, Rogo AI

This single investigation gives both security and development teams clear guidance to work from. Security teams can triage the risk and act immediately if needed, and developers know exactly what to change and where.

Introducing Remediation Plans: The right response for every type of risk

The investigation helps teams determine what needs fixing and where, but business context decides what can actually ship. A service that’s intentionally public, a team in the middle of a release, or a CVE with no patch yet can each rule out the obvious fix, at least for today.

Remediation Plans are built for those moments - reflecting how remediation actually happens, continuously and in context. Sometimes a team can fix the root cause right away; other times they need to contain an exposure now while a permanent fix rolls out. Green Agent shapes each plan around exploitability and the business impact of the Projects the workloads sit in, giving security and development teams the flexibility to respond without taking down a live service the business relies on.

For security teams:

Contain: Immediate actions to stop exposure right away, such as isolating a workload or revoking an over-permissive role.

Mitigate: Compensating controls to reduce exploitability when a patch doesn’t exist yet or a permanent fix is in progress, such as adding a WAF rule or restricting the network.

Security orchestration: Connections needed to close visibility gaps to enhance Green Agent’s plans, such as deploying the Wiz Runtime Sensor for runtime validation.

To put these plans into action, Green Agent surfaces any Remediation action deployed in the environment, so teams can contain or mitigate directly from Wiz.

For development teams:

Fix: Remediate at the root cause, whether that means upgrading a dependency, applying a patch, or changing the IaC that defined the resource.

Harden: Keep the same risk from returning by strengthening pipelines, implementing CI/CD checks, or adopting hardened images such as WizOS.

Developers can open a pull request with the code change in one click or send the fix to a coding agent to implement the code changes.

An attack only works if every link in the chain holds, and breaking one is enough to stop it. Instead of waiting on the one perfect fix, teams can choose the path that fits the moment, whether that's containing a resource in the interim or shipping a code change with the next release.

Fixing as fast as it’s discovered with Wiz Workflows

Let’s take a critical Issue that an agentic attacker could hunt for: a publicly exposed vulnerable VM with access to sensitive data. Green Agent investigates, confirms the workload is exploitable, finds the owners and builds the remediation plans.

To respond as soon as the risk is discovered, at a chosen level of autonomy, and at scale across every Issue of this type, we can leverage Wiz Workflows:

For fix and harden plans, we can take a human-on-the-loop approach. The Workflow executes the actions in the plan, whether that's opening a PR to patch the vulnerability or sending the fix to a coding agent. The owner is notified of each step after its execution, and every outcome is logged.

For contain and mitigate plans, we keep a human in the loop. The owner approves the remediation plan generated by Green Agent before a Remediation action such as removing public access or revoking the VM's access to sensitive data is performed.

Once a change lands, Wiz rescans the workload to confirm the attack path is broken and closes the Issue only when the risk is gone. The VM is fixed, and every Issue like it now follows the same path from detection to verified fix. Attackers no longer wait for a patch window, and with discovery and response in the same motion, defenders don't have to either. Workflows enables closed-loop remediation and the start towards self-improving loops.

Put Green Agent to work in your environment

Offensive AI frameworks like ARTEX have shown what intrusions at machine speed look like in practice, probing cloud environments around the clock and chaining small exposures before a traditional ticket even reaches the right team. Defending against that pace does not mean rushing risky changes into production. With Green Agent investigating priority Issues, generating tailored Remediation Plans, and connecting into Wiz Workflows, security and development teams can shut down attack paths in the way that makes sense in their environment as soon as risk appears.

Green Agent is now generally available to Wiz customers. To see it in action, request a demo or explore our guided tour.

### [Nebius Expands Enterprise AI Cloud Access, Secures Multiyear GPU Capacity Deal Through Partners](https://news.google.com/rss/articles/CBMi6wFBVV95cUxOSEZTZGxxSG9UaFNMb1I2Z21LS3VEUTd1bUdFMzM4Tk01N1NEcFRIV2ZxVnM1bnlRVS0yTDlwQ09pelI2VWRieWhPUTIydXYyT2E1SDRvN1d1NFBpdHZzb0dsZjZLR29MOHp2MkFYSnk0dVMyTXBIMFQwa1RpTndDMkFCRk50b3h3WGdERGJSRkpXOG1SRlRWMzlfelBUYy1wRzhEak1KUF8xdFFtTjFZUkd1YzNLVzIwejNPbDRHSFdYYW9VTWoyZVhUWTNWcGRqY0FoMU95eFBFSmRMUlBLZUc4d3dtZWJOVkhB?oc=5)
2026-12-01 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [Nebius expands enterprise access to its AI Cloud through global partner ecosystem](https://news.google.com/rss/articles/CBMi1AFBVV95cUxPMWFRSVMzaTRmUm5pbjB1V0p1ZThmWld1MF84LUJHUTVtSlN2WVVUcWNWZFJRa1lWbTdKcF9FLXFVeFk0SklnOVpVZXBiNTNFNXd6M2N5SWVKQjBsMG5aMF9LeTRxUU0yaXF5S2JjRk4wMEdkS0thcUtPQWYyeG4wTU9zcjEzZUpCZTA1cXZxYXQ2RklSZWVCRlNERjBXdk9INlVUc3ExemF5Qm02eUJ6WERNcnZCX21DSTdlU19LODV4MmxYRFBlNDJVX2RqR3FlN3dyVg?oc=5)
2026-12-01 · Google News: WWT · WWT
Evidence: aggregator · aggregator only · no text

### [Securing the Agentic Endpoint: Wiz Workstation Sensor Enters Public Preview](https://www.wiz.io/blog/wiz-workstation-sensor-public-preview)
2026-11-30 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> Why Agentic Endpoints Break Traditional Security Boundaries Traditional endpoint detection and response (EDR) tools remain essential for catching binary malware, ransomware, and...

Local AI agents have turned everyday employee laptops into agentic endpoints. Beyond engineering, product managers, analysts, marketers, and finance teams now use tools like Claude Code and Cursor to build apps, pull open-source packages, and query company data and cloud environments. Because those agents act autonomously on machines holding cloud keys and repository tokens, a rogue agent or malicious package on a laptop can quickly become a production cloud incident.

Today, the Wiz Workstation Sensor enters Public Preview, giving security teams visibility into local AI and supply chain exposure, mapping what each machine can reach in the cloud, and stopping threats on the workstation before they hit production.

Why Agentic Endpoints Break Traditional Security Boundaries

Traditional endpoint detection and response (EDR) tools remain essential for catching binary malware, ransomware, and OS exploits inside laptops. Where traditional EDR falls short on agentic endpoints is intent. An EDR looks for malicious processes and can detect standard binaries like authorized or unauthorized python and node processes, but it cannot tell whether an OS action was actually intended by the user, such as an agent scraping .env files or pushing unauthorized changes to production.

That matters because modern workstation threats run entirely through legitimate tools above the OS. Coding agents and MCP servers execute with the user's full privileges, while supply chain attacks like Axios and Shai-Hulud run secret-scraping scripts in seconds during a routine package install without ever dropping a traditional malware binary.

Mapping Workstation-to-Cloud Blast Radius

The biggest surprise for teams during our Private Preview wasn’t just how many local AI tools were running on employee laptops. It was what those machines could already reach. Across Private Preview deployments, over 80% of monitored workstations held local secrets with lateral-movement paths into the cloud, from long-lived cloud keys and .env files to repository tokens sitting in plaintext on disk.

Finding a secret string on a laptop is only half the story. Without cloud context, security teams can’t tell an expired test token from a key that unlocks production. By scanning workstations for exposed secrets and validating them against live cloud and repository permissions, the Wiz Workstation Sensor shows the exact blast radius of every machine, including which IAM roles, production data stores, and repos a compromised laptop could reach. Teams can clean up high-risk keys before an agent or malicious package ever touches these workstations.

Governing Coding Agents and Catching Intent Drift on Agentic Endpoints

On an agentic endpoint, not every cloud incident starts with an external attacker. When an employee runs a local coding agent in bypass-permissions mode to push a routine update, a blocked deployment can quickly spiral into autonomous privilege escalation and production data loss.

Securing agentic endpoints means knowing which agents are running, what cloud access they can touch, and whether their runtime execution matches user intent:

Full AI visibility across every workstation: The Wiz Workstation Sensor continuously discovers local coding agents, MCP servers, skills, and models across both engineering and business laptops, giving teams a live inventory of every agentic endpoint.

Proactive posture for risky agent setups: Wiz flags dangerous toxic combinations on the machine, such as an agent running with bypassed permissions alongside local cloud admin keys, and uses Wiz Green Agent to guide teams through locking down configs and removing exposed credentials before an incident happens.

Runtime AI session visibility: Separating legitimate work from a rogue agent takes more than process telemetry. The Wiz Workstation Sensor streams coding agent session logs into Wiz AIDR, building a timestamped timeline of user prompts, reasoning, tool calls, and token usage with sensitive values automatically redacted. Teams can also validate which MCP servers, skills, and AI models are actually invoked at runtime, rather than relying solely on static configurations.

Automated intent-drift verdicts with Wiz Blue Agent Analysis: Streaming session logs into Wiz AIDR is only half the equation. Wiz Blue Agent correlates local workstation AI activity with cloud audit logs like AWS CloudTrail to automatically classify threats and deliver a high-confidence verdict. Instead of forcing analysts to piece together raw logs manually, Blue Agent confirms when destructive actions were agent-initiated rather than human-directed, highlights recurring patterns across the fleet, and pinpoints the exact credentials that require immediate rotation.

Defending Workstations Against Supply Chain Attacks

Agentic workflows also widen the software supply chain attack surface. Every day, employees and coding agents install open-source packages and IDE plugins on machines where cloud credentials and Git repository tokens sit in plaintext.

Connecting workstation telemetry to Wiz’s existing cloud context lets security teams catch supply chain compromises at the earliest point of control and see exactly what is at stake in production:

Continuous package and extension inventory: Wiz catalogs every npm and PyPI package alongside IDE and browser extensions across Windows and macOS, so teams can pinpoint affected workstations in seconds when a new campaign surfaces.

Pre-install prevention with Wiz Supply Chain Gateway: Rather than waiting for a malicious package to run, teams can enable the Supply Chain Gateway directly through the Workstation Sensor to enforce audit or block policies before a human or coding agent downloads a package. Starting with npm and PyPI, it stops known malicious packages, risky postinstall scripts, and brand-new unvetted releases using configurable cooldown windows.

Known and zero-day supply chain detection: Wiz Research feeds newly identified malicious packages into the Wiz Reputation Database within minutes to alert the moment a human or coding agent installs one. For emerging threats, the sensor catches suspicious runtime behavior on the machine, such as a package manager spawning an unexpected process, suspicious scanning .env and credential files, or an anomalous outbound connection.

Targeted response before attacks spread: Because Wiz maps every local secret to its cloud and repository permissions, responders can see immediately whether a compromised machine holds a GitHub token with repo-write or npm publish rights, or an AWS key tied to production data. Teams can kill the local process and revoke the exact exposed credentials before a worm self-propagates or pivots into the cloud.

Start Securing Your Workstations Today

Rolling out protection starts with knowing which laptops across your organization need it. Through agentless connectors with MDMs like Microsoft Intune, Jamf Pro, and Kandji, Wiz gives you immediate visibility into managed workstations across both engineering and business teams. Combined with repository commit context in Wiz Code, you can pinpoint high-priority builder workstations and see exactly where the Workstation Sensor is active or missing.

From there, security and IT teams can strategize a phased rollout by team or risk level and operationalize the Wiz Workstation Sensor silently at scale across Windows and macOS using existing MDM deployment workflows.

The Wiz Workstation Sensor is available today in Public Preview for Windows and macOS. Check out the documentation to start a rollout with your existing MDM, or request a live demo to see how Wiz protects agentic endpoints from laptop to production.

### [TrendAI™ Announces TrendAI™ 2027 Security Forecast at AWS re:Invent 2026](https://newsroom.trendmicro.com/2026-11-30-TrendAI-TM-Announces-TrendAI-TM-2027-Security-Forecast-at-AWS-re-Invent-2026)
2026-11-30 · Trend Micro Newsroom · TrendAI
Evidence: first-party · single source · no text

### [Cisco Launches Security Operations Solution with AWS for the Agentic Era](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2026/m11/cisco-launches-security-operations-solution-with-aws-for-the-agentic-era.html?source=rss)
2026-11-30 · Cisco Newsroom · Cisco Security
Evidence: first-party · single source · full text

> " Built in collaboration with AWS to reduce setup work and expand security visibility Splunk SecOps on AWS helps teams use the telemetry they already have through guided setup,...

News Summary:

Democratizing security operations for the Agentic Era: Developed by Cisco leveraging AWS services, Splunk SecOps on AWS delivers machine speed security for organizations of various sizes.

Defense at machine speed: Autonomous AI agents accelerate detection and investigation workflows, while analysts retain comprehensive governance and decision-making control.

Unlocking time to value: Native AWS integrations, prebuilt detections, and federated search accelerate deployment and improve visibility.

SAN JOSE, Calif., November 30, 2026 – Today, Cisco, in partnership with Amazon Web Services (AWS), is announcing Splunk SecOps on AWS to put enterprise-grade defenses within reach for more organizations. Splunk SecOps on AWS is designed to meet the distinct security operations needs for the AI era, where defenders and agents collaborate seamlessly, and deep out of the box integrations and detections reduce time to value.

In the era of frontier AI models, the organizations that defend at machine speed will have an advantage. Finding vulnerabilities is no longer the bottleneck. Fixing them at machine speed is. Splunk SecOps on AWS makes enterprise-grade protection accessible to more organizations by putting AI agents to work alongside analysts within their existing AWS environment. Built natively on Amazon Bedrock, it brings the power of AWS’s AI capabilities, privacy protections, and responsible AI safeguards to protect customers’ most critical workloads.

"We are at a defining inflection point where defending against machine-speed attacks requires a fundamental rethink of security operations," said Jeetu Patel, President and Chief Product Officer, Cisco. "For more than two decades, Splunk has helped defenders see what adversaries are doing. Now, through our collaboration with AWS, we’re combining Splunk’s deep threat context natively with Amazon Bedrock to democratize proactive, autonomous SecOps and give every defender the superpowers to stop drowning in alerts and start outpacing adversaries."

"Security teams increasingly need the ability to respond at machine speed to keep pace with evolving threats," said Chet Kapoor, Vice President of Security Services and Observability at AWS. "That requires both deep security intelligence and the scale to act on it. By expanding our long-standing work with Splunk, we plan to help enterprises move toward agentic security operations that operate with the governance and analyst control they require."

AI agents advance investigations while analysts retain control

Splunk SecOps on AWS applies more than two decades of Splunk’s security expertise to agent-driven workflows that evaluate risk, investigate threats, and recommend actions.

Continuous risk evaluation and investigation: Purpose-built agents continuously evaluate activity and identify risk. Developed using large language models hosted on Amazon Bedrock, they autonomously triage signals, correlate activity, gather and analyze evidence, act within established guardrails, and verify outcomes. Threat intelligence enrichment, and attack-path correlation provide additional context for investigations.

Analyst authority and auditable actions: Agents advance investigations, share insights, and recommend actions with supporting context and rationale, while analysts retain decision authority, governance, and control. The solution makes the agents, skills, tools, and orchestration behind each agentic action visible and auditable to support governance and compliance requirements.

Connected security and operational workflows: Splunk agents work with AWS frontier agents such as AWS DevOps Agent to connect workflows, helping teams move from detecting suspicious activity to investigating and responding to threats.

"Our cybersecurity team faces sophisticated threats that demand enterprise-grade defense," said Todd Beebe, ISO, Freeport LNG. "What drew me to Splunk SecOps on AWS was the opportunity to bring mature detection and investigation to our existing team, with AI agents gathering evidence and advancing investigations while our analysts still make the decisions. I'm excited that Cisco is building a product that can give more security teams the confidence, decision-level data and visibility they need to significantly enhance their resilience against evolving threats."

Built in collaboration with AWS to reduce setup work and expand security visibility

Splunk SecOps on AWS helps teams use the telemetry they already have through guided setup, prebuilt integrations, and ready-to-use detections.

Unified security data: Out-of-the-box integrations bring Amazon CloudWatch and Splunk ecosystem data together through the Open Cybersecurity Schema Framework (OCSF). Streaming analytics for Amazon CloudWatch telemetry add context for investigations.

Ready-to-use detections: Splunk’s ready-to-use detections help security teams expand coverage while reducing the need to build and tune detections from scratch.

Guided deployment: Guided setup and prebuilt integrations with services including Amazon GuardDuty and AWS Security Hub help teams deploy the solution and begin using their existing security telemetry.

Broader access to telemetry: Splunk’s federated search reduces the need to move or duplicate data by bringing analytics directly to distributed data, helping teams investigate across more telemetry while limiting data movement and duplication costs.

Splunk SecOps on AWS enters beta preview at AWS re:Invent 2026 in Las Vegas (Nov. 30 – Dec. 4), with general availability planned for 2027.

Recognized for partner excellence and customer impact

Highlighting the strength of this collaboration, AWS recognized Splunk with two 2026 Partner Awards: Collaboration Partner of the Year - EMEA and Public Sector State or Local Government Technology Partner of the Year - United States. In addition, Cisco was named a finalist in the categories of AI Applications Partner of the Year – Global and Technology Partner of the Year – Global, demonstrating the expanded reach and impact of the joint technology portfolio. These honors reflect Cisco and Splunk's continued focus on delivering unified security and observability at scale, giving customers the speed, visibility, and confidence needed to navigate the agentic AI era.

Additional resources

Meet SecOps on AWS

AWS and Splunk Building Digital Resilience for an Agentic Future

About Cisco

Cisco (NASDAQ: CSCO) is the worldwide technology leader that is revolutionizing the way organizations connect and protect in the AI era. For more than 40 years, Cisco has securely connected the world. With its industry leading AI-powered solutions and services, Cisco enables its customers, partners and communities to unlock innovation, enhance productivity and strengthen digital resilience. With purpose at its core, Cisco remains committed to creating a more connected and inclusive future for all. Discover more on The Newsroom and follow us on X at @Cisco.

Cisco and the Cisco logo are trademarks or registered trademarks of Cisco and/or its affiliates in the U.S. and other countries. A listing of Cisco’s trademarks can be found at http://www.cisco.com/go/trademarks. Third-party trademarks mentioned are the property of their respective owners. The use of the word ‘partner’ does not imply a partnership relationship between Cisco and any other company.

### [CrowdStrike Cloud Security Surpasses $1 Billion Ending ARR, Introduces New Innovations to Secure AI Across the Cloud](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-cloud-security-surpasses-1-billion-ending-arr)
2026-11-30 · CrowdStrike IR News · CrowdStrike
Evidence: first-party · single source · excerpt only

> 30, 2026-- AWS re:Invent 2026 -- CrowdStrike (NASDAQ: CRWD) today announced new Falcon Cloud

As runtime becomes the standard for cloud security, CrowdStrike extends unified proactive and runtime protection across hybrid and multicloud environments AUSTIN, Texas & LAS VEGAS --(BUSINESS WIRE)--Nov. 30, 2026-- AWS re:Invent 2026 -- CrowdStrike (NASDAQ: CRWD) today announced new Falcon Cloud

### [Anthropic’s Claude expands cyber defense reach to U.S. public sector security teams](https://news.google.com/rss/articles/CBMi3gFBVV95cUxPVzg3N3ktQ0Y0Zi0zRC0tTi1NMkI4NS10dXAyNjFkQlpLWFk4cmZGdnM0bnFEZGZrZ25rMHpDdTVyeDlqZVRpTFV0ZUdCVmJ4UUdOT3JfNW81WFJuZ240YVJsLXNjYmZ5NHo1SHNXMkhVUFFvS3RvcllXRHhUX24xcXRHSDF2U0JlRldnUFRLSnNUcUZ4YkZhSGJhMUZNZmZYRnhxaWFDbHhGSjFGcjM0R3EyTGREVW9VT1hGWThUMHZaT2xoYUM4M01wNzlCeXp4dzZNQ1E0anFSQVNJOEE?oc=5)
2026-11-30 · Google News: Booz Allen Hamilton · Anthropic
Evidence: aggregator · aggregator only · no text

### [Claude projects are now in beta on Team and Enterprise plans](https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise)
2026-11-30 · Claude Blog · Anthropic
Evidence: first-party · single source · full text

> Upgrading a classic project is optional and only the member who created it can do so, though shared projects and some others can't be upgraded, and organizations with custom...

We're bringing the redesigned projects experience (opens in new tab) to Team and Enterprise plans. Each project gives you one conversation for work that would otherwise take several chats, from research and documents to code.

Send Claude every ask and fix as it comes to you, and it sorts each one into its own thread (opens in new tab) and runs them in parallel. New work builds on what the project already knows, so decisions you've made carry forward. You see what's finished and what needs you in one place.

Claude projects work on the web and in the desktop and mobile apps, so you can steer any thread from your computer or phone.

What changes for Team and Enterprise members

Until now, projects were folders that grouped your chats with files and instructions, and you started each chat yourself. Now each new project has a main chat, called the coordinator, where you describe the work and Claude helps manage and guide it to completion by creating threads.

You can follow progress in that chat or open any thread to direct the details. Every new thread gets a head start from the project's instructions, and cloud threads also draw on its memory, so they already know what you've decided and keep working after you close your laptop. Each new project opens from both the Chat and Code tabs and isn't shared with other members.

Your existing projects are now called classic projects and keep working as they do today, so members can still create them and see both kinds in one list.

Upgrading a classic project is optional and only the member who created it can do so, though shared projects and some others can't be upgraded, and organizations with custom data retention can't upgrade at launch. An upgrade archives the original, which you can restore later, though work done in the new project doesn't move back to it.

What you can do with a project

A project fits any job you'd otherwise split across several chats. A few ways to use one:

Get ready for a launch: ask Claude to prepare for a launch, and it builds the launch page, writes the support FAQ, and drafts the announcement email in separate threads.

Find patterns in support tickets: upload a ticket export and ask for the 10 most common integration mistakes, and Claude writes them up in the project so later threads can build on them.

Change every repository at once: ask Claude to bring every service up to a new lint config, and it runs a thread for each repository, each with its own pull request.

Work through a migration: ask Claude to move an app off a deprecated library, and it splits the work into threads that follow the project's instructions, while new bugs go into the same conversation.

What admins control

Projects aren't available to some organizations, including those with the HIPAA-ready configuration, zero data retention (Claude Code included), customer-managed encryption keys, some custom data retention settings, or access through a third-party provider, such as Amazon Bedrock.

As the Project coordinator setting rolls out, Owners can turn on projects in Organization settings > Projects (opens in new tab). For eligible Team organizations, projects start turning on by default December 9 unless an Owner selects Keep disabled. On Enterprise, projects stay off until an Owner turns them on.

A project uses plan limits faster than a single chat does. Use is billed by where the project was created (as Cowork from the Chat tab or as Claude Code from the Code tab), and prices don't change on either plan. On Enterprise, project tags (in beta), like cost codes, can be added to new projects by the member who created them, with some limits, and projects upgraded after November 30 keep their tags.

Getting started

Once an Owner turns projects on (opens in new tab) for your organization, open Projects in the sidebar on the web or in the Claude desktop or mobile app, and select New project. The Projects documentation (opens in new tab) covers setup and limits.

### [KPMG rolls out three new AI cybersecurity offerings](https://news.google.com/rss/articles/CBMikgFBVV95cUxPbzhJdW9URDVnWU9KczRTN1BIRUdLb3FUZFdBOFhJRklZV2ZNMlRhek1RZmxrUzVfZWZIeDJqUktLZm9lU2g2SFVDX1B0dFNYQWU5blFFVkl3UmJCeWZ0QzNLdkYtUjVIQTZRdV9xRUFMRzNHVmRSaUFRWkRaUXJBRGN5YWtIOHFXTlVJUEV6c2stZ9IBlwFBVV95cUxOcG1kTmczSmh3SFZ0RzJLNjVxNU8ycG1jRGhnd0EtMnF6dmhETWwtUTEtd1dnUkwzQWNTNkotY2F2ZlJSb0VTYnluRk1zMHBZdzNZX1R6VzQwRktaSVIwR3VybVI1Um5uNExzNWl4UUdTWWdvQi05bU8teDR4NGQ5U1JGVDN0Z2NHVGtjaEdlY0o3clpJNXZZ?oc=5)
2026-11-27 · Google News: KPMG · KPMG
Evidence: aggregator · aggregator only · no text

### [Introducing Wiz ADR: Strengthening Cloud and AI Detection and Response with Application Context](https://www.wiz.io/blog/introducing-wiz-adr)
2026-11-26 · Wiz Blog · Wiz
Evidence: first-party · single source · full text

> AI-assisted attacks have dramatically compressed the time from vulnerability disclosure to active exploitation–meaning attackers routinely reach execution faster than...

The security tools SecOps teams rely on have gotten exceptionally good at detecting infrastructure-level events: subprocess spawns, outbound network connections, and system calls. However, what has historically been missing is visibility into the application layer sitting directly above those events: which specific function executed the call, how code execution reached that point, and whether the observed runtime behavior represents expected application logic or an active exploit in progress.

This visibility gap is becoming increasingly critical to address. AI-assisted attacks have dramatically compressed the time from vulnerability disclosure to active exploitation–meaning attackers routinely reach execution faster than engineering teams can patch. At the same time, modern threats like compromised dependencies and prompt-injected AI agents execute entirely inside legitimate application processes without a CVE at all. When every minute counts, deep application context lets SecOps teams immediately separate real attacks from benign app behavior, pinpoint how execution happened, and respond without delay.

Today, we are excited to announce Wiz ADR (Application Detection and Response). Built directly into the Wiz Runtime Sensor, Wiz ADR brings application-layer visibility into threat detection–pairing application call stacks with OS and process telemetry, with no extra agents or code changes required. Rather than only alerting on suspicious events at the system layer, Wiz ADR reveals the exact functions that triggered them–helping SecOps cut false positives by seeing the application’s true intent, and simplifying the handoff to engineering by pinpointing the exact line of code to fix.

Wiz ADR: Turning Runtime Alerts into Clear Intent and Fast Fixes

Whenever a runtime detection fires across your workloads, the Wiz Runtime Sensor doesn’t stop at the OS process–it reaches into the application layer to capture what your code was doing at the exact moment the event occurred.

Wiz ADR reconstructs the application call stack both inside the process that triggered the alert and across parent-to-child spawns–so even when a web service launches a child shell command, analysts see the exact application function that kicked it off. Along the way, it flags meaningful execution patterns with application context tags (such as Request Handler, Dynamic Code Execution, or Unsafe Deserialization), translating raw function calls into plain-English security signals so SecOps can spot the root cause immediately, even without knowing the underlying codebase. When those context tags appear on a runtime event, the Sensor also uses them directly to trigger high-fidelity application detections and elevate the severity of existing alerts.

Paired with the broader Wiz Platform, that application context turns ambiguous alerts into confirmed verdicts and code-level fixes across two everyday scenarios.

Confirming a Real Exploit with Wiz Blue Agent

Consider a containerized Python FastAPI service that unexpectedly spawns /usr/bin/id as root. On its own, /user/bin/id is too common across Linux workloads for standard OS-level rules to alert on without flooding the SOC–meaning early post-exploitation reconnaissance routinely slips by unnoticed.

With Wiz ADR, the Sensor sees where execution started. It reconstructs the call stack across the process spawn–tracing /user/bin/id back to the import_spellbook HTTP endpoint and into PyYAML’s UnsafeConstructor, attaches context tags like Request Handler, Python Request Handler Descendant, and Unsafe Deserialization, and fires a High-severity alert immediately.

Bringing that stack-trace analysis together with process ancestry and cloud risk gives the Wiz Blue Agent the context to classify the alert as Malicious with high confidence, connecting the application context to root execution inside a privileged production container and pointing teams directly to the import_spellbook endpoint. From there, Wiz Workflows can notify the right teams with full context and trigger response actions to contain the threat immediately.

Eliminating False Positives and Tracing Threats Straight to Code

Now consider the flip side: internal services whose legitimate code triggers scary OS alerts. When repohygiene–a containerized Go service on CI runners–runs find /data -name .git-credentials -type f during post-build audits, OS-level rules flag it as potential credential harvesting.

Pairing Wiz ADR with Wiz Code unlocks Threat to Code correlation, tracing the Go call stack (Scanner.findGitCredentials) straight back to the exact repository, file (scanner.go, line 55) and code owner in GitHub, surfacing the developer’s own code and comments right inside the alert inside of handing engineering a bare container ID and PID.

And with Blue Agent, no human has to triage it manually. Wiz Blue Agent synthesizes the stack trace, clean process ancestry (systemd -> containerd -> runc -> repohygine -> find), and sensor forensics to confirm the activity matches intended application logic, automatically classifying the alert as Not Malicious and deprioritizing it before it burns SecOps hours.

Start Defending Your Environment with Application Context

Wiz ADR is available now through the Wiz Runtime Sensor–giving SecOps and Engineering teams deep application context on runtime detections with no code changes or extra agents required.

Existing Wiz customers can learn more about Wiz ADR in our documentation, and if you are not a customer and want to see it in action please request a demo.

### [Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents/)
2026-11-25 · Cloudflare Blog · Cloudflare
Evidence: first-party · single source · full text

> Still, setting up an AI Search instance for your website requires manually creating and configuring it initially, and then doing all the integration work to get the search...

AI Search, our service that indexes your content and lets you add search to any application or agent without having to build an entire retrieval infrastructure, has supported adding your website as a data source for a while now, automatically crawling, converting and indexing its pages.

Still, setting up an AI Search instance for your website requires manually creating and configuring it initially, and then doing all the integration work to get the search endpoints available from your domain and to make sure that agents know where to find the index and know how to use it.

Today we're introducing Search for Agents, which puts that setup behind a toggle in your Cloudflare dashboard. Turn it on for your zone, and our service will create your AI Search instance, start indexing your content, and make search discoverable and available from your own domain.

How it works

The idea follows naturally from Markdown for Agents, where Cloudflare's network converts any HTML page to Markdown in real time for enabled zones using content negotiation headers. Similarly, Search for Agents leverages the power of AI Search by automatically creating an index for your zone and exposing APIs that any AI agent can discover and use to search your website, under your domain, all done at the network level.

You can enable Search for Agents using the API, or by going to the dashboard in your zone page, under Quick Actions:

Search for Agents is available to all customers, including Free (with limits). Once it’s enabled, Cloudflare will automatically create an AI Search instance, start crawling and indexing the content in your zone. Refer to our developer documentation to understand how the crawling process works.

You can access your instance directly from this page, or by going to directly to your account’s AI > AI Search instances view:

The AI Search instance for your zone is created with default settings, but you can enable reranking or change configuration options like cache settings at any time. Refer to our documentation for the full list of options.

Once AI Search indexes your content, you or any agent on the Internet can start using Search for Agents, subject to your domain settings (e.g. your bot management settings, AI Crawl Control and web application firewall (WAF) configurations).

Discoverability

Search isn't much use if the agents don’t know it's there. To facilitate discoverability, Search for Agents automatically advertises the search endpoint on every page of your site.

For example, for HTML responses, we add metadata to the page's <head>:

<meta name="agent:instructions" content="Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown."> <meta name="agent:endpoint" content="https://developers.cloudflare.com/.well-known/search?q={query}"> <meta name="agent:method" content="GET"> <meta name="agent:documentation" content="https://developers.cloudflare.com/ai-search/how-to/search-for-agents/">

If you also have Markdown for Agents enabled, an agent requesting a page with Accept: text/markdown receives the same information in YAML front matter:

--- agent: instructions: "Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown." endpoint: "https://developers.cloudflare.com/.well-known/search?q={query}" method: "GET" documentation: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/" ---

The agent will easily pick up these instructions and know what to do next to search your site.

Searching content

Once the agent knows that your site has a search endpoint, it can start using it:

$ curl "https://developers.cloudflare.com/.well-known/search?q=cloudflare+artifacts" # Search results for: "cloudflare artifacts" ## docs/artifacts/api/workers-binding/index.md (score: 1.000) # Workers binding · Artifacts · Cloudflare Artifacts docs Call Artifacts from a Worker binding. --- ## docs/artifacts/index.md (score: 0.951) # Artifacts · Cloudflare Artifacts docs Store, version, and share filesystem artifacts across Workers, APIs, and Git-compatible tools. ...

Depending on your AI Search configuration, the agent can also use natural language and ask questions to the search endpoint:

$ curl --get "https://developers.cloudflare.com/.well-known/search" --data-urlencode "q=What is the maximum push size for Cloudflare Artifacts?" # Search results for: "What is the maximum push size for Cloudflare Artifacts?" ## docs/artifacts/platform/limits/index.limits-cloudflare-artifacts-docs.md (score: 1.000) # Limits · Cloudflare Artifacts docs Section: Limits · Cloudflare Artifacts docs title: Limits description: Review Artifacts platform limits. pcx_content_type: reference products: - artifacts Limits that apply to creating, importing, cloning, and pushing Artifacts are detailed below. These limits cover naming rules, storage, request rates for control-plane and Git operations, and the size of each push. FeatureLimitControl-plane request rate2,000 requests per 10 seconds per Artifacts namespaceGit request rate, per artifact2,000 requests per 10 seconds per artifactMaximum storage per repository1 GB for repos created on or after 2026-09-29. Repos created earlier have a 10 GB limit. See size limit change.Maximum storage per account1 TB (can be raised on request)Maximum number of repositoriesUnlimitedMaximum number of namespacesUnlimitedNamespace name length2–63 charactersNamespace and repo namesStart with a letter or digit. Remaining characters may include letters, digits, ., _, and -.Maximum push size64 MiB per push. Includes all data sent in the push. Split larger work into several smaller pushes.Maximum objects per push50,000 objects, such as file versions, folders, and commits.Maximum file size32 MiB per file. Already-compressed files, like images, video, or zip archives, may be rejected slightly below 32 MiB.Maximum ref updates per push1 MiB of branch and tag updates per push.Maximum entries per folder100,000 files and subfolders in a single folder. ...

Note that this search endpoint returns retrieved content, in Markdown, not a generated answer. The agent already has an AI model and a conversation with the user; all it needs is the relevant information from your site, not another AI model's attempt to answer on its behalf.

Supporting a new HTTP method: QUERY

The new HTTP QUERY method is an IETF Proposed Standard, incidentally coauthored by our own James Snell, published in June 2026 as RFC 10008. A QUERY allows a client to send search criteria in a request body safely and idempotently without modifying server state. This makes it a good fit for AI search.

The adoption of QUERY is underway with major browser vendors discussing the RFC and multiple frameworks and clients either adopting (curl and undici, for example), or discussing adoption.

Search for Agents supports QUERY natively either using a plain text or JSON request body:

# Plain text curl -X QUERY 'https://developers.cloudflare.com/.well-known/search' \ --data 'What is the maximum payload size per ingestion request in Basin Pipelines?' # JSON curl -X QUERY 'https://developers.cloudflare.com/.well-known/search' \ --header 'Content-Type: application/json' \ --data '{"q":"How many bulk import requests per minute does Email Service allow?"}'

See it in action

Let’s see it in action during an agentic session. Search for Agents is enabled for our Developer Documentation. When we open an OpenCode session and ask “What is the maximum push size for Cloudflare Artifacts?”, in the logs we can see the agent discovering the search endpoint on the homepage and then fetching /.well-known/search with the question for the search results.

The answer comes back a few seconds later and it’s correct.

Once the agent discovers the search API, it will likely reuse it multiple times within the same session whenever it needs to search for content in the same site.

We enabled Search for Agents for our developer documentation ahead of this announcement and we’ve found that agents do a good job of discovering the search API and using it during their tasks.

It’s still an AI Search instance

Because Search for Agents is powered by an AI Search instance in your account, you get all the standard configuration options and features as well. For example, you can enable public REST API or MCP endpoints, or use it from Workers, or even embed AI Search on your website for human visitors.

Start using Search for Agents

Starting today, Search for Agents is available to all customers. The usage follows the AI Search pricing; that includes ingesting content, storing the index's content, and serving queries, subject to the account's included usage and limits for both the Workers Free and Paid plans.

We also recommend you check our Agent Readiness page (see announcement) and understand how you can make your sites optimized for agents, from guiding agents on how to authenticate, to controlling what content agents can see, the format they receive it in, and how they pay for it.

Check out the Search for Agents developer docs for more information. Follow us on X or come and talk to us in the Cloudflare Developer Discord. We'd like to hear from site owners making their content searchable to agents.

### [Zero data retention with Enterprise Frontier Safeguards is now in beta](https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards)
2026-11-23 · Claude Blog
Evidence: first-party · single source · full text

> For example, our September threat intelligence report describes an operation against roughly fifty organizations in which an AI agent divided the work of an attack among many...

Now, we're opening up EFS in public beta. In this post, we explain how EFS works in more detail, how it stays compatible with ZDR, and how businesses can join the beta program.

How EFS provides automated safety monitoring with ZDR

Customers who rely on legacy ZDR are protected by Claude's classifiers: our real-time safeguards that screen individual requests to assess whether they might cause harm. But sophisticated attacks generally occur across multiple queries—and any single request might, in isolation, look harmless.

For example, our September threat intelligence report describes an operation against roughly fifty organizations in which an AI agent divided the work of an attack among many other agents running in parallel. It saved the credentials it had harvested between sessions, so that the attackers could easily resume their campaign. Viewed one request at a time, this attack would have appeared as separate, more benign tasks.

To catch attacks like these, we use a second defensive layer, known as automated safety monitoring. This layer looks for patterns of misuse across many requests. Through EFS, Anthropic can provide automated safety monitoring without storing any customer data. Instead, our automated safety monitoring system analyzes data stored entirely on infrastructure controlled by our customers.

When automated safety monitoring finds a risk, it creates a Safety Case for you to review. These cases can be read from your cloud storage or through an API, and can be integrated with security information and event management systems. They do not include inputs and outputs.

Once it's set up, automated safety monitoring can help your team detect intentional misuse that could lead to serious harm (like offensive cyber operations). It can also help detect agents that take actions beyond a user's intentions, such as—in extreme cases—using a software exploit to access an internal database or external system.

Zero data retention and EFS

With EFS, you bring your own storage for storing inputs and outputs. Neither Anthropic nor your cloud provider keeps a copy of your data once it is delivered to storage you control. This provides you the following guarantees:

Zero data retention. Neither Anthropic nor your cloud provider retains your data. You bring your own storage and store your own data. Inputs and outputs are deleted promptly after they're written to your own storage. You configure your own access policies and audit logging, and encrypt safety data with your own keys.

No operator human review. Neither Anthropic nor your cloud provider personnel access your inputs and outputs. Only automated safety monitoring can access this data.

We never train on your data. Inputs and outputs are used only for automated safety monitoring, never for model or classifier training.

You can use EFS through the Claude Platform, Claude Platform on AWS, Amazon Bedrock, or Claude on Google Cloud. When you use EFS through Amazon Bedrock or Claude on Google Cloud (Google Managed), it's operated by your cloud provider, and the end-to-end data flow stays within that cloud's boundary.

You can use Amazon S3 or Google Cloud Storage in your own account for your storage, depending on where you use Claude. Your cloud provider bills you for that storage as usual, including reads, writes, and key operations (plus any applicable network transfer).

Get started

EFS is available on the Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud. Support for EFS in Microsoft Foundry is coming soon.

Eligible customers will be notified with instructions on how to get started. Read our developer docs to learn how to set it up, and our security whitepaper (opens in new tab) for how the architecture works, or deploy it through consulting partners like Accenture, Deloitte, KPMG, and PwC.

### [Introducing Claude Ship](https://claude.com/resources/articles/introducing-claude-ship)
2026-11-23 · Claude Blog · Anthropic
Evidence: first-party · single source · full text

> For most customers, we recommend enabling this first in observe-only mode to build confidence before configuring branch protection to require Claude Approvals' green light

Anyone who has opened a pull request knows how this goes. They start on the next thing, and then the review comes back. So they stop, dig back into the old code, push a fix, and wait for the review to run again. Then they go find someone to approve it.

There's a good reason it works this way. Most teams want a person to approve every change, and that's easy to keep up with when people write every line. But a lot of developers build with agents now. On the Claude Code team, Claude writes most of our code, and we wanted everything after the PR to move that fast too.

That's why we built Claude Ship, available today in beta. It can review PRs, fix them, and decide what's ready to merge based on policies each team sets. Teams stay in control of where it runs and which changes need a person. The goal: ship code as fast as teams write it.

Eligible Claude Enterprise organizations can claim at least $10,000 in Claude Ship credits to use within 30 days of claiming. Claim by January 15, 2027. Terms apply.

How Claude Ship works: review, fix, and approve

Claude Ship is made up of Code Review, which is already generally available, and two new agents in beta: PR Steward and Claude Approvals. Together, they take a pull request through review, fixes, and an approval decision so teams don't have to manage each step manually.

Code Review performs an in-depth review of pull requests against the codebase through multiple lenses. It collects findings, adversarially verifies them, categorizes them, and posts them to a PR. On the Claude Code team, where Claude's review is one layer of a broader process, merged PRs more than doubled from June to September while the share reverted fell by more than 40%. Code Review gives teams fast reviews, clear findings, and a choice of Quick, Standard, or Deep review levels for each repository.

PR Steward works to keep a PR green, but is designed not to approve or merge pull requests. It jumps in on failing CI checks, merge conflicts, and review feedback from Code Review, other review tools, or team members. After every push, it comments with what it changed and how to undo it. Developers can comment @claude with an instruction to steer the work, or @claude stop to have it step back.

From there, Claude Approvals applies an approval policy that the team writes as a file in the repository. Claude can approve routine changes on its own if the policy allows it, or can require deeper human sign-off for certain scenarios. It works like a smarter CODEOWNERS file. Teams can have Claude Approvals consider a variety of signals in its decision-making process, including Code Review findings or their own classifiers using natural language. For most customers, we recommend enabling this first in observe-only mode to build confidence before configuring branch protection to require Claude Approvals' green light.

Two ways to get started

For developers: /ship it from Claude Code

Developers can try Claude Ship on their own pull requests with the new /ship command in Claude Code. When a change is ready, they run /ship. Claude pushes it, opens the PR, reviews the change, and works on feedback and failing checks to help get it ready to merge. What can merge depends on the developer's permissions and the repository's branch rules.

For admins and engineering leaders: set the rules, one repository at a time

Turning Claude Ship on for an entire repository puts it to work across a team's pull requests automatically, under settings and an approval policy the team controls. Developers don't need to manually invoke the /ship command.

Admins choose where it runs. An admin turns on Code Review and PR Steward for each repository. Claude Approvals starts when a connected repository has a policy file on its default branch, and an admin can turn it off.

Each repository gets the settings it needs. Admins choose the review level (Quick, Standard, or Deep), choose when reviews run, and configure spend limits.

Teams keep the tools they have. Claude Ship works with existing branch protection and required checks.

Teams set the pace. They can start with one repository, choose a review level and when reviews run, set a monthly spend limit, and run their approval policy in observe mode until they trust it.

How the Claude Code team ships

We run Claude Ship on many of our own pull requests. One of the biggest changes is who can act on customer feedback. For example, a product manager on the Claude Code team can now read a piece of feedback, talk through ideas and tradeoffs with Claude Tag, have it open a PR, and move on to the next thing while Claude Ship takes it through review, fixes, and an approval decision.

Recently, a customer was confused because our Analytics API documentation implied an Admin key could pull Pro and Team usage. The PM asked Claude Tag whether a fix was in flight, and it opened one. Code Review found nothing blocking, a docs reviewer signed off, Claude Approvals passed, and the fix merged that same evening.

### [Introducing Database Identities in Varonis Next-Gen DAM](https://www.varonis.com/blog/database-identities-feature)
2026-11-23 · Varonis Blog · Varonis
Evidence: first-party · single source · full text

> A newly appointed CISO at a bank once reviewed permissions on his core banking application and found roughly 3,000 database users

Most organizations can tell you who has access to their files. Far fewer can tell you who has access to their databases. The users behind your files and folders live in Active Directory, Entra ID, and Okta, but database users typically don’t. They’re created and stored locally on each database server, outside your SSO and IAM systems. That means they never show up in the access reviews that cover everything else.

That blind spot is usually bigger than anyone expects. A newly appointed CISO at a bank once reviewed permissions on his core banking application and found roughly 3,000 database users. Nothing had been deleted since the system went live. Before he could decide which accounts were still needed, he first had to learn that they existed.

The stakes are rising. Databases are now a source of truth for AI agents and AI systems, so it’s essential to know who and what is connecting to them, what sensitive data is exposed, and what they’re doing with it.

That’s the gap Database Identities closes. Varonis Next-Gen DAM now discovers every identity and role in your databases and ties them to the classification and activity telemetry Varonis already collects.

What is Varonis Database Identities?

Until now, building a complete picture of database access meant connecting to each database individually and piecing together local user lists by hand. Varonis already makes those connections automatically to classify data and assess exposure.

Now, that same connection also discovers every database user and their roles, including non-human identities such as service accounts and service principals.

Why does identity matter for securing databases?

With identity visibility in place, you can see the full picture of how sensitive data is exposed in your databases:

Classification tells you where your sensitive data lives.

Identity tells you who has access to it.

Activity tells you who is actually using it.

With identity as part of database security, you no longer have to wait on a DBA to produce a user.

Where to find Database Identities in Varonis

Open the Identities section of the Varonis UI and filter by the database accounts you want to review. Every identity across those databases appears in one list. That covers human users, service accounts, service principals, and sharing recipients, whether they’re tied to a corporate email, a personal account, or neither.

The list view answers the first questions quickly:

Where it lives: the database account it belongs to, such as a Snowflake or Databricks environment.

When it was last active, so dormant accounts stand out right away.

Where it connects from, by country.

Risk tags that flag what needs a closer look: admin and super admin privileges, missing MFA, non-human identities, inactive accounts, external and personal accounts, and privileged entities.

Click into any identity to see access, activity, and exposure in one place. Each identity profile shows:

Context: the identity’s risk level, the account and environment it lives in (production or not), and when it was created, last modified, and last active.

Activity trends over the last 7 or 30 days, with privileged activity broken out.

Locations it connects from, on a map.

Every role it holds. One test user in our environment had 49, including ACCOUNTADMIN.

A full activity log: every action the identity took, what it touched, and whether that data is shared internally or externally.

This is where identity, activity, and exposure come together. In the example below, a super admin ran an UNLOAD against data that is shared externally. Varonis shows you who did it, what they did, and why it matters. From this same profile, you can move straight into an access review of that identity, look at its roles, or find related identities.

Frequently Asked Questions (FAQs)

What does it take to configure Database Identities?

Nothing. There’s no additional configuration and no upgrade. If you use Varonis DAM, your database users are already tracked.

What does this feature cost?

Nothing extra. If you’re licensed for Varonis DAM, you’re licensed for Database Identities. One product, one price.

Which databases are supported?

SQL Server, Oracle, PostgreSQL, MySQL, MongoDB, Snowflake, Databricks, Amazon RDS, and more, all from one console.

Can I tie database accounts back to real people?

Yes. Varonis maps local database accounts to the corporate users behind them, so a service login or a shared admin account doesn’t stay anonymous.

Does it cover service accounts and other non-human identities?

Yes. Database Identities discovers service accounts, service principals, and sharing recipients alongside human users, and tags non-human identities so you can review them separately.

