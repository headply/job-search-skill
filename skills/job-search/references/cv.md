# Writing the CV

"CV" here also means a resume.

## What the evidence supports

- **Clear, correct writing works.** In an experiment with 480,948 new jobseekers on an online work platform, those given help with spelling, grammar and clarity were hired about 8% more often ([van Inwegen, Munyikwa and Horton, 2023](https://arxiv.org/abs/2301.08083)). These were freelance profiles, so expect the direction to carry over rather than the number.
- **Software rarely rejects a CV for its design.** 23 of 25 US recruiters said their system does not reject on format or content ([Enhancv, 2025](https://enhancv.com/blog/does-ats-reject-resumes/); a small survey by a company that sells CV tools). The usual filters are eligibility questions in the form and the number of applicants. Do not promise an "ATS score" or stuff in keywords.
- **Parsing still matters,** because recruiters search and skim the parsed copy. [Greenhouse](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) names tables, columns, text boxes, graphics, contact details in the header or footer, and files over 2.5 MB as causes of failure.

A person has seconds for the first look. Write for that person and keep the file plain enough for the software.

## 1. The career record

Keep `record.md`: every job, project, qualification, tool and result, with dates and numbers. It belongs to the person; tell them to keep it, since it makes the next application quick.

People undersell themselves. For each recent role ask two or three of these, not all:

- What was different when you left, compared with when you started?
- How much, how many, how often? A careful estimate is fine if they can defend it, and is written "about 40".
- Which part was yours, and which the team's?
- What went wrong, and what did you do?
- What did people come to you for?

## 2. Choose

Take the must-haves you matched and decide what earns space.

- The strongest evidence for the top must-haves belongs in the first third of page one.
- The most recent relevant role gets the most lines, usually 3 to 6. Old or unrelated roles get one line. Jobs over 15 years old can usually go.
- Every line should help with **this** job. Cut good lines that do not.
- Use the posting's own words where they are true for the person: if it says "accounts payable" and they wrote "paying suppliers", write "accounts payable". Write a term both ways once if both are used: "Search engine optimisation (SEO)".

Tailoring is choosing, ordering and naming. It never changes titles, dates or what happened.

## 3. Write the lines

A good line says what they did, on what scale, and what came of it.

> Weak: Responsible for handling customer complaints and ensuring satisfaction.
>
> Strong: Handled about 60 billing complaints a week by phone and email; rewrote the refund steps, and repeat calls fell from 1 in 5 to 1 in 12.

> No number? Use scope or consequence: Kept the only accounts for a three-branch pharmacy; the auditor accepted them without changes in 2024 and 2025.

- Start with a plain verb: built, ran, cut, taught, repaired. No "I".
- Vary the lines. Not each one needs a percentage, and a page of them looks invented.
- Cut words that anyone could claim: results-driven, passionate, dynamic, proven track record, team player, leveraged, spearheaded.
- Skills section: only what they could discuss in an interview, grouped, without bars or star ratings.
- Summary: two or three lines, only if it says something the first role does not, such as a change of career or a permit. No objective statement.

**Difficult cases.** Gap: one honest line with the dates ("2023-2024: full-time care of a parent"). Career change: relevant projects or skills first, then history. No paid work: study projects, volunteering, family business, described the same way. Short jobs: group contract work under one heading.

## 4. Conventions by country

The posting comes first, then the country where the job is.

| | Length | Photo | Birth date, marital status |
|---|---|---|---|
| [United Kingdom](https://nationalcareers.service.gov.uk/careers-advice/cv-sections) | up to 2 pages | leave out | leave out |
| [Canada](https://www.jobbank.gc.ca/findajob/resources/write-good-resume) | up to 2 pages | leave out | leave out |
| [United States](https://careerservices.fas.harvard.edu/resources/create-a-strong-resume/) | 1 page early in a career, else 2 | leave out | leave out |
| [Europass](https://europass.europa.eu/en/create-europass-cv) (some EU and public employers) | not fixed | suggested | not needed unless asked |
| Germany, Austria, Switzerland | 1 to 2 pages | common, but optional | often given, but optional |
| Elsewhere | 1 to 2 pages | only if asked | only if asked |

The Germany row is custom, not an official rule. German-speaking employers often also expect certificates and references as attachments. Academic CVs are longer and list publications. For a country not listed, say that you are following general practice.

Paper: Letter in the United States and Canada, A4 elsewhere. Use the spelling of the job's country. Write months in words ("Mar 2024"), since 03/04/2024 is read differently in different countries. Leave out references unless they are asked for.

## 5. The file

Write `cv.md` like this. The builder understands only these forms:

```
# Ada Obi
Lagos, Nigeria | +234 800 000 0000 | ada@example.com | [linkedin.com/in/adaobi](https://linkedin.com/in/adaobi)

## Experience
### Accountant | Mar 2022 - present
Harbour Foods, Lagos
- Closes the monthly accounts for three branches in four days, down from nine.

## Education
### BSc Accounting | 2017 - 2021
University of Lagos

## Skills
**Accounting:** IFRS, accounts payable, payroll
```

`### Left | Right` puts the right part, the dates, at the right margin. Use standard section names: Experience, Education, Skills, Certifications, Projects.

```
python scripts/cvdoc.py check cv.md --record record.md
python scripts/cvdoc.py build cv.md Ada-Obi-CV.docx --page a4 --pdf
```

**Word or PDF?** Send what the posting asks for. If it does not say, a PDF exported from the Word file keeps its look, and a Word file is the safest to parse. Always give the person the Word file, so they can edit it.

The builder makes one column of real headings and real lists, with contact details in the body and no tables, icons or text boxes. That is deliberate. For design jobs the portfolio link shows taste; put it in the contact line. `--pdf` needs LibreOffice; without it, export from Word or Google Docs.

Look at the finished pages if you can turn them into images. Fix a heading left alone at the foot of a page and a last page with only a few lines. If the CV is too long, cut the weakest lines; do not shrink the text below 10 points.

No Python? Give the CV as text in this order and suggest pasting it into a blank Word or Google document with built-in heading styles.

## 6. Before handing over

- Every item from `check` was confirmed or removed.
- Titles, employers and dates agree with the record and with their LinkedIn page, if they have one.
- The person can explain every line in an interview. Ask them to read it once for exactly this.
- The file name has their name and only letters, numbers and hyphens.
