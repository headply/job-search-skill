# Job search skill

A skill that teaches an AI agent to find jobs a person can actually get, read the postings for hidden dealbreakers, compare them, and write a tailored CV and cover letter from true evidence.

It searches the [Jobs API](https://jobagg.mayowaogedengbe.com/docs), which is free with an account. The CV and letter parts also work on any posting you paste.

The skill is the folder [`skills/job-search`](skills/job-search), in the open [Agent Skills](https://agentskills.io) format.

## Install

**1. Connect the search.** Add this MCP server to your agent and sign in: `https://jobagg.mayowaogedengbe.com/mcp`. An agent without MCP can use the REST API with a key.

**2. Add the skill.** Copy the folder from this repository, or take it from [`job-search.zip`](https://github.com/headply/job-search-skill/releases/latest/download/job-search.zip).

| Agent | How |
|---|---|
| Claude Code | copy the folder to `~/.claude/skills/job-search` |
| Codex | copy the folder to `~/.agents/skills/job-search` |
| Gemini CLI | copy the folder to `~/.agents/skills/job-search` or `~/.gemini/skills/job-search` |
| Claude and ChatGPT apps | upload `job-search.zip` in the skills settings, where your plan offers it |
| Any other agent | give it `SKILL.md` as instructions, and the folder if it can read files |

**3. Ask.** "Find remote customer support jobs I can do from Nigeria", "Is this job right for me?", "Tailor my CV to this posting".

## What it does with your data

Searches contain a role, skills and places, not your name or CV. The script that makes Word files runs where your agent runs, uses only Python's standard library and sends nothing anywhere. Your agent's own provider sees what you give the agent.

## Development

```
python -m unittest discover tests
python package.py        # makes dist/job-search.zip
```

`evals/requests.md` has the requests used to compare agents with and without the skill.
