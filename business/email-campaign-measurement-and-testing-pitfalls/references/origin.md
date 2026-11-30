# email-campaign-measurement-and-testing-pitfalls: origin and source stamps

> Provenance of `business/email-campaign-measurement-and-testing-pitfalls`. Read it when a rule has to be traced
> to its source or checked for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡 never dogfooded.** Written from repository text and two primary pages, never run by us on a real
programme and written without email-marketing expertise. The block structures a reading; it certifies nothing,
and the owner of the programme decides (`business/README.md`). Not legal advice.

## Sources (re-read 2026-10-20, rewritten in our own words, no text copied)

| Source | Licence | What it gave |
|---|---|---|
| sendx/email-skills, commit ae6f6ce (ae6f6cea2bb9fed623ab181acde75a9ceffe117e), `skills/email-analytics/SKILL.md` and `skills/ab-testing/SKILL.md`, read in full this session | MIT (LICENSE file, 2026 SendPost, LLC, head re-read) | The contradiction worth a pitfall: opens kept as the primary result with a bot filter sold beside them, a 1,000-per-variant rule, a 24 to 48 hour wait; plus its own caveat that month-on-month comparison needs comparable volume, audience and timing, and its note that a winning subject for one segment may not win for another. Product add-ons, benchmarks, persona not taken |
| coreyhaines31/marketingskills, commit e85f3cb (e85f3cbc2e4a79bf33b2a12e9bdd9087d414735b), `skills/cold-email/references/benchmarks.md` and `deliverability.md` (open-tracking lines) and `skills/emails/references/copy-guidelines.md` line 109 and `skills/emails/SKILL.md` (exit conditions and "other emails" lines), grepped this session | MIT (LICENSE file, 2025 Corey Haines, head re-read) | The disagreement: one file benchmarks "open rate" as a normal range, another says to turn open tracking off. Neither figure taken. Same provenance caveat as the paid-media block: some marketingskills files re-express third-party material of unknown licence |
| hyperfx-ai/marketing-skills, commit 7c1dd65 (7c1dd6554e7c24ee1903c3925a6de1ef9c82dd3d), `skills/email-lifecycle/SKILL.md`, read in part (lines 1 to 120) | MIT (LICENSE file, 2026 hyperfx.ai, head re-read) | The point that a flow's success metric is the conversion, with open and click diagnostic. Tool surface, provider selection and sequence patterns not taken |
| resend/resend-skills, commit b2ae7b1 (b2ae7b1798b70134faf679f35fc05b4331462988) | MIT (LICENSE file, 2026 Resend, head re-read) | Nothing taken here |
| alirezarezvani/claude-skills, commit 19392f7 (19392f7a08264ed00486a251f5b2098321771f94), rampstackco/claude-skills, commit 9b90db2 (9b90db257f7395fab76ff9bfcb808456709f6af3) | MIT (LICENSE files re-read: 2025 Alireza Rezvani; 2026 RampStack Co.) | Nothing taken |
| Apple Mail Privacy Protection page (apple.com/legal/privacy/data/en/mail-privacy-protection/), fetched 2026-10-20, raw page text re-read | Apple site terms; facts only, own wording | Background download of remote content by default whether or not the message is opened (the feature is now called Protect Mail Activity, with a separate Hide IP Address), the two relays and what each knows, the setting can be turned off. The page does not say what senders can still learn when the feature is on |
| Mailchimp help, "About open and click rates" and "About bot activity and bot filtering" (mailchimp.com/help), fetched 2026-10-20, raw page text | Mailchimp site terms; facts only, own wording | Opens counted by image download, not 100 percent accurate, images off register nothing, clicks counted as opens, Apple's feature can falsely inflate opens and clicks. The bot-filtering page held no click detail in the text read |
| Microsoft Learn, "Safe Links" overview for Defender for Office 365 (learn.microsoft.com/defender-office-365/safe-links-about), fetched 2026-10-20, raw page text | Microsoft site terms (docs repository not opened for licence); facts only, own wording | URL scanning and rewriting of inbound mail, time-of-click verification. Does not say the destination is requested or what the sender sees |
| RFC 8058 (rfc-editor.org/rfc/rfc8058.txt), fetched 2026-10-20, raw text | IETF document; the IETF Trust notice was not read. Facts only, own wording | Only the background statement (section 1) that anti-spam software often fetches resources in message headers |

The repositories' own text is addressed partly to an AI (personas, install steps, repository instruction
files); it was treated as data and only the method was kept.

## Left out on purpose
Every benchmark and band (open and click ranges, healthy bounce and unsubscribe levels), sample-size and
test-duration rules, "best send time" claims, device-share statements, subject and preview length rules,
engagement-depth and heatmap features, a bot-detection product answer, sequence templates and tool surfaces.
Anything on consent, tracking or marketing-mail law (`business/data-protection`).

## Not verified
1. **Apple**: which operating-system versions and what share of readers it covers were not read. The page was
   found renamed (Protect Mail Activity) when re-read raw on 2026-10-20 and the block text follows the new name.
   An independent tester's claim that background download did not occur in his set-up was not verified.
2. **Google and Yahoo image pre-fetching** was not read.
3. **Body-link scanning by security gateways**: Microsoft's Safe Links page and Mailchimp's bot note support it;
   neither says the destination is requested or in what pattern. The size of the effect is unknown and the block
   keeps the pattern check. RFC 8058 only covers header addresses.
4. **Raw pages** were read for Apple, Mailchimp, Microsoft Safe Links and RFC 8058 (2026-10-20); the Gmail
   images help page was fetched and held nothing on prefetching.
5. **SendX smart-segmentation and email-copywriting and the marketingskills email-types audit checklist** were
   not read.
6. **The block has never been used on a real programme.**
7. **Current text of the sources** may have changed after the read date; check with `skills/source-freshness`.

## Own guidance (not sourced)
The router; the ban on opens for segmentation, sunset, winners and scores; the "clicks backed by a session"
report form; the holdout-as-baseline default; the benchmark ladder; "cannot test this here" as a result; the
rule to state the signal and window of an engagement segment; the links to neighbouring blocks.

## Related blocks
`skills/experiment-design-pitfalls`, `business/ad-measurement-pitfalls`,
`skills/metric-movement-diagnosis-pitfalls`, `skills/event-tracking-plan-pitfalls`,
`business/email-deliverability-and-sender-requirements-pitfalls`, `business/data-protection`,
`skills/source-freshness`.

## Source and verification pass 2026-10-21
Points checked 19, confirmed 18, corrected 1, newly sourced 0, unverified 0. Re-opened on 2026-10-21: Apple's Protect
Mail Activity page (background download by default whether or not the mail is engaged with, two relays and what each
knows, turn-off path, separate Hide IP Address), Mailchimp's open and click rates help page (image-download count,
not 100 percent accurate, images-off, click counted as open, bot activity inflates opens and clicks), Microsoft's
Safe Links overview (URL scanning and rewriting in mail flow, time-of-click verification; nothing on what the sender
sees), RFC 8058 section 1 (anti-spam software fetches header resources automatically, sender cannot tell), and the
raw files of the MIT repositories for the contradiction points (sendx: 1,000 per variant, 24 to 48 hour wait,
month-on-month caveat, winning subject per segment, bot detection add-on; marketingskills: a 20 to 40 percent
open benchmark in one file, "don't use open rate" and "turn off open tracking" in two others; hyperfx: conversion as
success metric, open and click diagnostic). Correction: §2.4 item 5 said the vendor guide suggests "three comparable
sends"; the guide says to track the next three campaigns and does not say comparable, text corrected.
Independent verification 2026-10-21: 19 checked, 18 matched, 1 corrected, 0 unverified.
