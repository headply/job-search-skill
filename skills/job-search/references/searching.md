# Searching well

## Results are too few

Change one thing at a time, in this order, and stop when there is enough to choose from:

1. **Page on.** `has_more: null` means the search has not looked at everything; repeat it with the cursor. A cursor works only with exactly the same parameters.
2. **The title.** Try the names employers use: "customer success", "client support", "help desk". `broader_role` and `related_role` in `understood` are ready suggestions; they were not searched. In a country with another working language, also search in that language ("Buchhalter", "comptable").
3. **Extra words.** Remove skills from `query` and check them while reading.
4. **The place.** City, then region, then country, then remote.
5. **Seniority and employment type.** Many postings do not state them, so a filter can hide good jobs.

Do not loosen what the person called a hard limit, such as the country they live in or needing a visa. Ask first.

## Results are too many or off target

- Add the specialism to the role: "payroll accountant", not "accountant".
- Set `seniority`, or `experience_years` to the person's own years.
- Use `posted_within: "7d"`. Early applications have a better chance of being read when a job draws hundreds.
- Check `match`. `title` and `occupation` are close. `description`, `description_partial` and `related_occupation` need a sceptical look, and `missing_words` says what was not found.

## Particular situations

**Remote from home.** `open_to` returns only jobs that say they accept the person's country. If it finds nothing, `eligibility_unknown` lists jobs that do not say. Offer those separately, as "ask before applying".

**Visa sponsorship.** `visa_sponsorship: true` returns two kinds. `visa_sponsorship: true` on a job means the posting offers it. `accepts_applicants_without_work_permit: true` only means they may apply. Most postings mention neither, so also search without the filter, read for sponsorship, and present those as unknown. For the United Kingdom, the government publishes the list of licensed sponsors; being on it means an employer can sponsor, not that it will for this job.

**First job.** Try `seniority: "internship"` and `"entry"`, words such as "trainee", "graduate" and "junior", and `experience_years: 0`.

**Pay.** There is no pay filter. Compare only equal things: same currency, same period, gross with gross. Label any conversion as approximate. Say "not stated" and never estimate a salary as if the employer had given it.

**Keeping watch.** You cannot see what was shown last time unless the person keeps the list. Suggest repeating the search with `posted_within: "7d"` and `sort: "newest"`.

## An empty result

It means this index has no such job open now, not that none exists. The index covers many employers' own sites, public employment services and job boards, but no country completely. Say what you tried, and suggest the employers' own career pages or the national job service.

## Errors

`rate_limited` or `too_many_at_once`: wait `retry_after_seconds` and repeat once. `daily_limit`: stop and tell the person. `unavailable`: try once more after the wait, then report it. Never fill the gap with jobs you remember.
