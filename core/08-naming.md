# Cairward core: name and digital identity verification

Use this method to check a project name. It is also the method used to choose the name Cairward.

## Funnel
1. Generate candidates. Invented words keep domains free; common words do not.
2. Cheap filter on all candidates: .com registry lookup (RDAP), GitHub user and organisation, GitHub repository search, one web search.
3. Expensive checks on three finalists only: email provider signup check, other domains (.eu, .es, .org), trademark databases.
4. Log each check: method, date and time, raw result, state.

## Email states (use exactly these)
1. AVAILABLE AND VERIFIED: the official signup flow accepted the name.
2. TAKEN.
3. NAME NOT ALLOWED by the service rules.
4. NOT VERIFIABLE: a CAPTCHA, login or limit blocked the check.

A web search is not an availability check. Do not bypass a CAPTCHA. Do not create the account.

## Trademark
Search official databases: EUIPO eSearch plus, TMview, WIPO Global Brand Database, national offices (for example OEPM in Spain, UK IPO). A result of "no conflict found in search X on date Y" is a fact. "Legally free" is not a fact without a professional clearance. Keep these three apart: domain availability, username availability, trademark availability.

## Verdict
Do not call a name final if the email check is not verified. Call it PROVISIONAL.
