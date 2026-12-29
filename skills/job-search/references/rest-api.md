# Without MCP: the REST API

The person makes a free account at https://jobagg.mayowaogedengbe.com/signup and copies the API key. Keep it in the environment variable `JOBS_API_KEY`. Do not write it into a file you hand over, and do not repeat it in the chat.

```
curl -G -H "Authorization: Bearer $JOBS_API_KEY" \
  --data-urlencode "q=customer support" -d open_to=NG -d workplace=remote -d limit=25 \
  "https://jobagg.mayowaogedengbe.com/jobs"

curl -H "Authorization: Bearer $JOBS_API_KEY" "https://jobagg.mayowaogedengbe.com/jobs/JOB_ID"
```

The search is the same as with MCP, under other names:

| MCP | REST |
|---|---|
| `query` | `q` |
| `posted_within` | `posted_window` |
| `understood` | `interpretation` |
| `jobs` | `items` |
| `apply_url` | `application_url` |
| `closes` | `expires` |
| `last_verified_at` | `verified` |
| `accepts_applicants_without_work_permit` | `accepts_without_permit` |
| `closes_estimated` | `closing_estimated` |
| `location_conflict` | `work_countries` with `location_evidence` |
| `applicants` | work it out from `open_to`; it counts only if `open_to_stated` is true |
| `get_jobs` | `GET /jobs/{job_id}`, once per job |

- Search results have no excerpt, pay or requirements. Fetch a job before judging it.
- Search results may show an agency as `employer`. The job's own record is right: there `recruiter` is set and `employer` is null.
- More results: repeat the same parameters with `cursor` until `next_cursor` is null. A page may hold fewer jobs than `limit` and still have a next one.
- At most 4 job requests at once and 60 a minute; 120 searches a minute; 100 requests a day on a free account, each job of `get_jobs` counting as one, and 25 jobs on a page. After a 429 or 503, wait `retry_after` or the `Retry-After` header.

Everything else: https://jobagg.mayowaogedengbe.com/docs
