# Git

## Local machine

1. Initialize a repository

```sh
git int
```

1. Tracking changing to document

 ```sh
 git add <filename>
 ```

### `commit`

### `log`

### Global Setting

1. Modify the default branch main

```shell
git config --global init.defaultBranch <name>
```

1. Modify email

```shell
git config --global user.email <email_adress>
```

## Remote repository

1. Adding a remote repository

```sh
git remot add <name> <url>
```

- `<name>`: a unique name for the remote, often `origin`.
- `<url>`: repository's URL.

## Merge branche

### The recommended workflow

 ```sh
   # 1. Fetch the latest remote state (does NOT change your files)
   git fetch origin

   # 2. Switch to main and make sure it matches origin
   git checkout main
   git pull --ff-only origin main      # updates main if remote moved ahead

   # 3. Merge your feature branch into main
   git merge --ff-only 004-math-fundamentals-course

   # 4. Push the updated main
   git push origin main
 ```

### Why each step matters

- git fetch origin — downloads remote commits without touching your working tree. Always do this first to know if main moved.
- git pull --ff-only — brings local main up to date. --ff-only refuses to create an accidental merge commit; if it fails, someone pushed new work and you should rebase your branch first.
- git merge --ff-only <branch> — I used this deliberately. It only succeeds if main can move straight forward to your branch tip (linear history, no merge bubble). If it can't fast-forward, git stops
   and tells you, instead of silently making a messy merge.
- git push origin main — publishes the result.

### Two useful checks before merging

 ```sh
   # Is a clean fast-forward possible? (main must be ancestor of the branch)
   git merge-base --is-ancestor main 004-math-fundamentals-course && echo "FF possible"

   # What exactly will be merged?
   git log --oneline main..004-math-fundamentals-course
 ```

### If fast-forward is NOT possible

 That means main got commits your branch doesn't have. Options:

 ```sh
   # Option A: rebase your branch on top of main (keeps history linear)
   git checkout 004-math-fundamentals-course
   git rebase main
   # resolve any conflicts, then merge --ff-only as above

   # Option B: a real merge commit (use for shared/long-lived branches)
   git checkout main
   git merge --no-ff 004-math-fundamentals-course
 ```

### Cleanup (optional)

 Once merged and pushed, delete the feature branch:

 ```sh
   git branch -d 004-math-fundamentals-course          # local
   git push origin --delete 004-math-fundamentals-course   # remote, if it existed there
 ```
