---
title: "An honest review of ChatGPT Health [Guest]"
source: "Artificial Intelligence Made Simple"
date: 2026-01-26
topic: ai-engineering
tags: [ai-product, data-privacy, context-window, long-context, llm-apis, case-study]
link: "https://www.artificialintelligencemadesimple.com/p/an-honest-review-of-chatgpt-health"
gmail_thread: "19bf8857982b2dfa"
---

## Summary

Guest post by Sergei Polevikov, a healthcare AI founder, who loaded his full medical history into ChatGPT Health and reports what broke. Connecting records through the third-party aggregator b.well took over an hour, uploads were capped at 10 files at a time, and once roughly 100K tokens of records were in the chat the model started hallucinating, with no way to carry the data into a fresh chat. He then argues that direct-to-consumer health AI fails on incentives (patients look at records once; 23andMe shows what happens to data when money runs short), lists the many conditions for using OpenAI's API with protected health information under HIPAA, and concludes that the real value is the data-access layer, not the model.

## Key takeaways

- Advertised 1M-token context windows are not usable capacity: the author saw hallucinations climb once a chat held about 64K-100K tokens of documents, so an app that dumps a whole record set into one conversation degrades; retrieval or per-task subsets work better.
- A product that keeps data only for one chat forces users to repeat slow onboarding (an hour-long record sync plus uploads) every time, which alone made it unusable for real patients.
- Using an LLM API with health data takes much more than a signed BAA: a healthcare addendum, PHI-eligible endpoints only, "minimum necessary" data per request, correct retention (default abuse-monitoring logs keep content 30 days unless Zero Data Retention is approved), and keeping PHI out of app logs, analytics, tickets and debug traces.
- When some users do not consent to a third-party model, vendors often run one conservative path for everyone (for example their own hosted model) rather than maintain two services.
- The author's thesis: models are being commoditised and the moat is data access; b.well pulling records through the patient's own portal login, bypassing EHR API and FHIR friction, was the most impressive part of the product.

## Links

- [Fact-checking the new o1 "Strawberry"](https://www.artificialintelligencemadesimple.com/p/fact-checking-the-new-o1-strawberry) — The guest's earlier test of OpenAI's o1 on a showcased diagnosis case: answers sounded confident but the diagnosis changed between runs, so he argues models should expose uncertainty or say "I don't know" before clinical use.
- [ChatGPT Health is dancing around HIPAA](https://www.fixhealth.ai/p/chatgpt-health-is-dancing-around) — The author's previous piece on ChatGPT Health's launch and its privacy framing. (not read: fetch limit)
- [The healthcare VC mafia](https://sergeiai.substack.com/i/157318911/1-the-healthcare-vc-mafia) — Section of an older post by the author criticising the investor network around digital health. (not read: fetch limit)
- [The Heart of Healthcare podcast episode](https://podcasts.apple.com/us/podcast/the-heart-of-healthcare-a-digital-health-podcast/id1575404727?i=1000743779850) — Episode with Dr. Ezekiel Emanuel, quoted saying wearables like the Oura ring add anxiety rather than therapy; the link in the post is malformed. (not read: failed)
- [ChatGPT Health is interesting](https://evestel.substack.com/p/chatgpt-health-is-interesting) — Gene Vestal's piece making the same argument that patients don't want AI summaries of what already happened to them. (not read: fetch limit)
- [23andMe has been bankrupt since 2018](https://sergeiai.substack.com/p/23andme-has-been-bankrupt-since-2018) — The author's case that 23andMe's weak business model led it to change terms and treat customers' DNA data as the product. (not read: fetch limit)
- [OpenAI for Healthcare](https://openai.com/index/openai-for-healthcare/) — OpenAI's enterprise offer: ChatGPT for Healthcare with a BAA and PHI kept under the organisation's control, plus API access where eligible customers can apply for a BAA for HIPAA-compliant use, aimed at admin work, clinical workflows and custom tools.

## Packages and tools

- [b.well Connected Health](https://www.icanbwell.com/) — Health-data aggregation platform that ChatGPT Health uses to pull patient records from portals such as MyChart. · area: utilities

## Worth learning next

- Design a "minimum necessary" pattern for any LLM feature on sensitive financial or health data: field-level redaction before the call, a zero-retention endpoint, and no prompts in logs or traces.
- Compare long-context stuffing with retrieval over chunked records, and measure where answer quality drops for your own documents.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/an-honest-review-of-chatgpt-health
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bf8857982b2dfa)
