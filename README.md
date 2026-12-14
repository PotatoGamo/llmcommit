# LLM commit message genorator
Usage:
```bash
git commit -m "$(echo <diff> | llmcommit)"
```

# AI IS A TOOL, NOT A REPLACEMENT
None of this project was written by AI. Yes, i acknowledge the irony of saying this when this is an ai project. heres my stance. i think ai has its place. it is really great at dealing with dynamic things that code simply cant reasonably account for, but it is no replacement for a person doing a job. I am making this project so i can be better at acctualy using githubv without all my commits being "." or "update" or the infamous "fhjduaiosghfiuyodas". thats all this does

prerequisitz
- have [uv](https://docs.astral.sh/uv)
  im not gonna tell you how, if you cant figure it out, you dont need this
# SETUP
1. go to [google api dashboard](https://aistudio.google.com/u/0/api-keys)
2. click `🔑 Create API KEY`
3. name it `auto-commit-message`
4. select the project thing and make a new one
5. name EVERYTHING `auto-commit-message` (it might not be nessasary, but these instructions were written before i knew what was needed)
6. click `create key`
7. click `copy key`
8. paste it into .env
9. run the following
```bash
uv build
uv pip install .
```
voila, you got the tool.
# example usage
`build.sh`
```bash
#!/usr/bin/env bash

do_commit(){
    git add -A
    diff = $(GIT_PAGER=cat git diff --staged)
    message = echo "$diff" | llmcommit
    git commit -m "$message"
}
#run slow ai in background, log any output
do_commit > commit-$(date -u +"%Y-%m-%dT%H%MZ").log 2>&1 &

cargo build
./target/debug/helloworld


```
