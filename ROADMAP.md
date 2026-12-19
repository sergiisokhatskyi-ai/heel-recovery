# Heel pain guide • Release plan and review log

19 December 2026 · Adults · English / Ukrainian / Russian

## Success criteria

A first-time visitor can find urgent signs before starting exercises, choose the next step, compare treatment options with source links, and prepare a clinician visit without creating an account. No guaranteed recovery time or diagnostic score.

## Release sequence

1. [Public entry point](https://github.com/sergiisokhatskyi-ai/heel-recovery/commit/1e44fb0b45f7671a27466d065fdc169efc460cef). Replace a single-person right-heel plan with warning signs, first-day measures and assessment pathways. A live test exposed exercise prompts below the atypical pain pathway.
2. [Evidence and routing](https://github.com/sergiisokhatskyi-ai/heel-recovery/commit/582f9d6550a67a057ddce65135bad90138a5fc7a). Suppress the exercise plan on assessment paths. Compare ten options with outcome, comparator, limitations and a question for the clinician. Verified the persistent pain filter, shockwave trial link and changed assessment route on GitHub Pages.
3. [Diary and performance](https://github.com/sergiisokhatskyi-ai/heel-recovery/commit/852cde86a72c7305ab414b9156e1a884288de360). Remove assumed scores, handle zero and skipped days separately, add a printable 14-day summary and move 15 videos out of the HTML. Validate the layout using [responsive previews](https://sergiisokhatskyi-ai.github.io/heel-recovery/preview.html).
4. Review live mobile-width results and fix layout, navigation, playback, language and accessibility issues. Recheck the public version after deployment.

## Editorial checks

Use NHS advice for UK referral and urgent care. Separate guidance from trial results. Check comparator, follow-up, clinical importance and uncertainty. Avoid cross-trial rankings. The Dutch 12-week and six-month thresholds concern specific escalation decisions, not how long to delay seeking help. All research links appear beside the relevant decision. The review is selective and has not received independent clinical sign-off.

## Next validation

- Seek independent assessment from a musculoskeletal physiotherapist and native-language clinical readers before broad promotion.
- Ask volunteers to locate warning signs, decide what to do on the first morning and explain when they would book an appointment. Record usability problems without collecting private health details.
- Revisit evidence in June 2027 or earlier if the guidance changes. Check NHS pathways, new sham-controlled trials, links, accessibility and summaries in all three languages.
- Test native Android and iOS speech, print/PDF, local storage and reduced-motion behaviour. Browser previews alone cannot verify device behaviour.
- Use aggregate search performance if the owner enables it. Do not transmit pain scores or diary entries for marketing.

## Follow-up checks

- [Mobile and playback fixes](https://github.com/sergiisokhatskyi-ai/heel-recovery/commit/42a2723d832e6557c8223ec5c1e97036811c7b7d) address a clipped navigation row on narrow screens and a blank initial video frame. A live test confirmed the Russian MP4 started on the first click and advanced. Selecting another exercise returned to its initial diagram.
- The Ukrainian form rejected missing values. Local tests in all three languages retained a recorded zero and excluded missing days. No real health data was entered into the public test.
- The public guide now includes UK NICE guidance alongside more recent evidence and explicitly identifies uncertainty in the benefits of paid interventions. The share button copies only the public URL and language.
- A 12-week exercise example is distinct from the two-week review point for persistent symptoms. Eligibility, dosage, other diagnoses and procedure decisions remain clinical questions.
