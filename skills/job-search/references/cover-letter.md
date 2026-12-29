# Writing the cover letter

## Whether to write one

Write one if the posting asks for it, if the form has a place for it and the job matters to the person, or if the CV raises a question: a career change, a move, a gap, a permit. In the UK, official advice is to always send one with a CV. Otherwise a stronger CV is a better use of the time.

A fluent letter no longer proves much. After one freelance platform gave everyone an AI letter writer, the link between a tailored letter and a reply fell by about half ([Cui, Dias and Ye, 2025](https://arxiv.org/html/2509.25054v2)). What still counts is what a stranger could not have written: real evidence, and a real reason.

## Ask first

You cannot write this from the CV alone. Ask:

1. Why this employer or this job? "It pays well and I can do it" is a usable start; find the true part that also matters to the employer.
2. Which piece of your work is closest to what they need, and how did it go?
3. Is there anything they will wonder about?

If the person has no particular reason, leave it out. Never invent admiration for a company.

## Shape

250 to 350 words, 3 to 5 short paragraphs, one page.

1. **The job and the best reason to read on.** Name the job, then give the strongest match at once.
2. **Proof.** Take their most important need and tell one piece of work in detail: the situation, what the person did, the result. One story is better than a list, and it should add to the CV, not repeat it.
3. **A second need, or why here.** Only if there is something specific to say. Facts about the company must come from the posting or a page you have read.
4. **Practical matters.** Answer what they will wonder about: location, hours, permit, notice period, the gap. State it plainly, without apology.
5. **Close** in one sentence.

> Generic: I am writing to express my strong interest in the Accountant position at your esteemed company. With my proven track record, I am confident I would be a valuable asset.
>
> Specific: You need someone to take over month-end for four sites. At Harbour Foods I do that for three, and brought the close down from nine days to four, mostly by getting branch managers to send stock counts on the 28th instead of the 2nd.

## Tests

- **Swap test:** if the letter could go to another employer with the name changed, it is not finished.
- **Voice test:** it should sound like the person. Use words from their messages. Ask them to change at least one sentence.
- **Truth test:** run `check` on the letter too.
- Cut the first sentence if the letter is better without it.
- Look for the marks of machine writing: "I am thrilled", "aligns perfectly", "fast-paced environment", three adjectives in a row, the posting repeated back.

## Conventions

Address the person named in the posting. If there is none, use "Dear Hiring Manager"; in formal British letters "Dear Sir or Madam" closes with "Yours faithfully", and a named person with "Yours sincerely". Write in the posting's language, if the person can work in it.

- **By email:** the letter is the body of the email. Use the subject line the posting asks for, or "Job title, Name", and attach the CV.
- **In a form with a small box:** the strongest match and its proof, in 80 to 120 words.
- **Set questions or selection criteria** (common in the public sector): answer each under its own heading, with one example each. These are often scored, so they matter more than the letter.

If the posting asks applicants not to use AI, tell the person before you write anything. Offer to ask questions and give feedback on their own draft instead.

## The file

Write `letter.md` as plain paragraphs and use the same page size as the CV:

```
# Ada Obi
Lagos, Nigeria | +234 800 000 0000 | ada@example.com

29 December 2026

Dear Ms Bello,

First paragraph.

Yours sincerely,

Ada Obi
```

```
python scripts/cvdoc.py check letter.md --record record.md --posting posting.txt
python scripts/cvdoc.py build letter.md Ada-Obi-Letter.docx --page a4
```
