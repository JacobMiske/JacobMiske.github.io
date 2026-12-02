---
layout: page
title: Version Control with Git
permalink: /gitstrategies/
description: A practical Git guide for engineers and researchers, covering commits, branches, merge versus rebase, undoing mistakes, .gitignore, tags and a command cheat sheet.
---

Git records snapshots of a project so you can see what changed, when and why, go back to any earlier state, and work
on several ideas at once without them interfering. For research code it is also the cheapest form of
reproducibility: tag the commit that produced a figure, and you can regenerate that figure years later.

**Contents:** [Mental model](#the-mental-model) · [Daily workflow](#daily-workflow) · [Good commits](#writing-good-commits) ·
[Branches](#branches) · [Merge vs rebase](#merge-vs-rebase) · [Undoing mistakes](#undoing-mistakes) ·
[.gitignore](#gitignore) · [Tags](#tags-and-releases) · [Cheat sheet](#cheat-sheet) · [Pitfalls](#common-pitfalls)

## The mental model

Git has three places a change can be:

1. **Working tree**: the files on disk, as you edit them.
2. **Staging area** (the *index*): changes you have marked for the next commit with `git add`.
3. **Repository**: commits, permanent snapshots each with an ID (a hash like `42a7673`), an author, a message and a
   pointer to its parent commit.

A **branch** is just a movable label pointing at a commit. `HEAD` is the label for "where you are now". A **remote**
(usually `origin`, e.g. on GitHub) is another copy of the repository you synchronize with using `fetch`, `pull` and
`push`.

## Daily workflow

```bash
git status                        # what's changed? what's staged? which branch am I on?
git diff                          # unstaged changes, line by line
git add analysis.py               # stage one file
git add -p                        # stage interactively, hunk by hunk (review as you go)
git diff --staged                 # what will go into the commit
git commit -m "Fit decay constant with weighted least squares"
git pull --rebase                 # bring in others' work, replaying yours on top
git push                          # publish your commits
```

`git add .` stages everything under the current folder, which is convenient but easily sweeps in data files and
scratch scripts. Check `git status` before committing.

Starting out:

```bash
git init                                    # new repository in the current folder
git clone https://github.com/user/repo.git  # copy an existing one
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

## Writing good commits

- **One logical change per commit.** "Add thermocouple calibration" and "Fix plot axis label" are two commits. Small
  commits are easy to review, revert and bisect.
- **Message: a short summary line (around 50 characters), imperative mood**, then a blank line and an explanation of
  *why* if it isn't obvious. "Use absolute_sigma in curve_fit so errors match instrument spec" beats "fixed stuff".
- **Commit working states.** Each commit should at least run. That is what makes `git bisect` useful.
- **Don't commit generated files** (build output, `.pyc`, figures you can regenerate) or large raw data. See
  [.gitignore](#gitignore).

## Branches

Make a branch for each feature, experiment or fix. `main` stays working; experiments that fail are simply deleted.

```bash
git switch -c fit-model-v2        # create a branch and switch to it (older form: git checkout -b)
# ...edit, add, commit...
git push -u origin fit-model-v2   # publish it; -u sets upstream so later 'git push' needs no arguments
git switch main                   # back to main
git branch                        # list local branches
git branch -d fit-model-v2        # delete after merging (-D forces deletion of unmerged work)
```

On GitHub, pushing a branch lets you open a **pull request**: a page showing the diff where others can comment before
it is merged. Even when working alone, PRs are a useful checkpoint to review your own changes.

## Merge vs rebase

Both bring the changes from one branch into another; they differ in the history they leave.

**Merge** creates a new commit with two parents that ties the histories together. Nothing existing is rewritten.

```bash
git switch main
git merge fit-model-v2
```

**Rebase** replays your branch's commits one by one on top of another branch, producing a straight line of history.
The commits get new IDs, which means history is rewritten.

```bash
git switch fit-model-v2
git rebase main                   # move my commits to sit on top of the latest main
# on conflict: edit the files, then
git add <file> && git rebase --continue      # or: git rebase --abort to go back
```

Rule of thumb:

- **Rebase your own local, unpushed work** to keep it current with `main` and keep history readable
  (`git pull --rebase` does this automatically).
- **Merge shared branches.** Never rebase commits other people have already pulled; their history no longer matches
  yours and they'll get duplicate commits.

### Resolving conflicts

A conflict happens when both sides changed the same lines. Git marks the file:

```text
<<<<<<< HEAD
tau_guess = 1.0
=======
tau_guess = 2.5
>>>>>>> fit-model-v2
```

Edit the file to the version you want (deleting the markers), then `git add` it and continue the merge or rebase.
`git status` always tells you what state you are in and what to do next.

## Undoing mistakes

Pick the gentlest tool that fixes the problem. Commands that rewrite history are safe on unpushed commits; once pushed
and shared, prefer `git revert`.

| Situation | Command |
|---|---|
| Discard unstaged edits to a file | `git restore file.py` |
| Unstage a file (keep the edits) | `git restore --staged file.py` |
| Fix the last commit's message, or add a forgotten file | `git add forgotten.py` then `git commit --amend` |
| Undo the last commit, keep its changes staged | `git reset --soft HEAD~1` |
| Undo the last commit, keep changes as unstaged edits | `git reset HEAD~1` |
| Throw away the last commit and its changes entirely | `git reset --hard HEAD~1` (destructive) |
| Undo a pushed commit safely | `git revert <commit>` (adds a new commit that reverses it) |
| Get back a file as it was in an old commit | `git restore --source <commit> file.py` |
| Set work aside temporarily | `git stash`, later `git stash pop` |
| "I reset/rebased and lost commits" | `git reflog`, find the old ID, `git switch -c rescue <id>` |

`git reflog` is the safety net: it records every position `HEAD` has had for the last few months, so commits are
almost never truly lost, only unreferenced.

To find which commit introduced a bug, let Git binary-search the history:

```bash
git bisect start
git bisect bad                    # current commit is broken
git bisect good v1.0              # this tag was fine
# Git checks out a midpoint; test it, then type 'git bisect good' or 'git bisect bad'; repeat
git bisect reset                  # done: back to where you started
```

## .gitignore

A `.gitignore` file at the repository root lists patterns Git should never track. A reasonable starting point for a
Python and C++ research project:

```text
# Python
__pycache__/
*.pyc
.venv/
.ipynb_checkpoints/

# C++ / CMake
build/
*.o
*.so
*.dylib

# Data and outputs (regenerable or too large)
data/raw/
results/*.root
*.h5

# Editors and OS
.vscode/
.idea/
.DS_Store
```

Ignoring a file that is *already tracked* has no effect until you untrack it: `git rm --cached secret.txt`. For large
binary files that do belong in the repo, look at Git LFS; for big datasets, keep them outside Git and record where
they live.

## Tags and releases

A tag is a permanent name for one commit. Tag the version of the code that produced a paper, a thesis chapter or a
delivered result.

```bash
git tag -a v1.0 -m "Code used for the 2021 benchmark results"   # annotated tag on the current commit
git tag                                                         # list tags
git push origin v1.0                                            # tags aren't pushed by default
git switch --detach v1.0                                        # look at the code as it was
```

On GitHub, a tag can be turned into a *release* with notes and attached files, and archived with a DOI (through
Zenodo) so it can be cited.

## Cheat sheet

| Task | Command |
|---|---|
| Status / diff | `git status`, `git diff`, `git diff --staged` |
| Stage / commit | `git add <file>`, `git add -p`, `git commit -m "msg"` |
| History | `git log --oneline --graph --all`, `git log -p file.py`, `git show <commit>` |
| Who changed this line | `git blame file.py` |
| Branches | `git switch -c new`, `git switch main`, `git branch -d old` |
| Sync | `git fetch`, `git pull --rebase`, `git push`, `git push -u origin branch` |
| Combine | `git merge branch`, `git rebase main` |
| Undo | `git restore`, `git reset`, `git revert`, `git reflog` |
| Shelve | `git stash`, `git stash list`, `git stash pop` |
| Remotes | `git remote -v`, `git remote add origin <url>` |
| Tags | `git tag -a v1.0 -m "msg"`, `git push origin --tags` |
| Search code | `git grep "curve_fit"` |

## Common pitfalls

- **Committing secrets.** API keys and passwords stay in history even after you delete the file. If it happens,
  rotate the key immediately; rewriting history is a second step, not a fix.
- **Huge files.** A 2 GB data file committed once bloats every clone forever. Ignore data folders from the start.
- **Force-pushing a shared branch.** `git push --force` overwrites others' work. If you must, use
  `git push --force-with-lease`, which refuses if the remote moved.
- **Detached HEAD.** After checking out a tag or commit, new commits belong to no branch. Run `git switch -c name`
  before committing if you want to keep them.
- **Line endings across Windows and macOS/Linux.** Set `git config --global core.autocrlf input` (macOS/Linux) or
  `true` (Windows) to avoid whole-file diffs.
- **Notebooks.** Jupyter `.ipynb` files store outputs and metadata, so diffs are noisy. Clear outputs before
  committing, or use a tool like `nbstripout`.
- **Working for weeks on one branch.** The longer it diverges, the worse the eventual conflicts. Rebase onto `main`
  regularly.

[← Code](/cs/)
