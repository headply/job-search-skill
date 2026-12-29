# Reading a posting

Read the whole description. For every finding that decides something, keep the exact words.

## 1. Can this person be hired at all?

Look for these even when the fields say yes. When the text and a field disagree, the text decides, and you tell the person about the conflict.

| Question | Wording to look for |
|---|---|
| Where must they live? | "based in", "candidates in Europe", "must reside", "US only", a preferred city |
| Is it really remote? | "remote for exceptional candidates", "travel to the office", "hybrid", "after onboarding" |
| Which hours? | "US time zones", "CET ± 2", weekends, nights, rotating shifts. Convert to their local time |
| Right to work? | "without sponsorship", "must be authorised to work", "we can support relocation" |
| Employee or contractor? | "independent contractor", "B2B", "via an employer of record" |
| Language? | a level such as B2 or C1, "fluent", or a posting written in another language |
| Licence or clearance? | nursing or teaching registration, driving licence, security clearance |

`applicants.stated_by: "job_board"` is the job board's word, not the employer's. `basis: "job_is_in_this_country"` says where the job is, and not that every condition is met. `location_conflict` means the text places the work elsewhere: say so first.

## 2. Do they meet what really matters?

- **Must-haves** are under "requirements", "you have", "essential". **Nice-to-haves** are under "preferred", "a plus", "ideally". A tool named only in the duties can usually be learned.
- Compare with what the person has done, not with their job titles.
- Missing a preferred item is no reason to skip a job. Missing a licence, a language or the right to work is.
- Years of experience are a guide unless the text is strict. Say "asks for 5, you have 4" and let them decide.
- The title can mislead. "Support engineer" may mean writing TypeScript. Judge the duties.

## 3. Is it worth applying?

- Closing date: `closes_estimated: true` is our guess, not the employer's date. If it closes within two days, say so at the top.
- `last_verified_at` is when the source still listed the job. If that or the posting is old, suggest checking the apply link first.
- `recruiter`: an agency is hiring for a client it does not name. Never call it the employer. An HR consultancy shown as `employer` may be doing the same; read how the text describes the company.

## 4. Warning signs

Tell the person plainly, with the words that worried you, if a posting:

- asks for money for training, forms, equipment, a visa or "processing"
- asks for bank details, identity documents or a one-time code before an interview
- moves straight to WhatsApp or Telegram, or uses a free email address in a large company's name
- promises high pay for little work, or never says what the work is

One mild sign is a reason to verify through the company's own website. A request for money or bank details is a reason not to apply. Do not call an employer a fraud; describe what you saw.
