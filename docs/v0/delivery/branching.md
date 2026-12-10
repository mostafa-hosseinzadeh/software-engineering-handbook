# Branching

How work flows through Git branches into the main line. Each part chooses its strategy in `delivery.<part>.branching` ([settings](../settings.md#delivery)), because a web frontend deployed many times a day and a versioned product with supported releases need different flows.

## BR-01 — Choose a branching strategy per part

**Applies when:** setting up a repository or part · **Enforcement:** review · **Check:** `delivery.<part>.branching.strategy` matches how the team actually works, and the reason is in a decision record.

| Strategy | How it works | Fits |
| --- | --- | --- |
| `trunk-based` (default) | Short-lived branches (hours to a day or two) merged to main; unfinished work hidden behind feature flags; main is always releasable | Teams that deploy often, with good automated tests |
| `github-flow` | A branch per change, merged to main after review; main is deployed | Most web services and frontends with continuous delivery |
| `gitflow` | `develop` for integration, `release/*` branches to stabilize, `main` for released versions, `hotfix/*` from main | Products with scheduled releases and a stabilization phase |
| `release-branches` | Main for development, plus a maintained branch per supported release that receives fixes | Products where customers run several versions at once (libraries, installed software, mobile apps) |

Prefer the simplest strategy that fits the release needs ([ARCH-02](../architecture/README.md#arch-02--choose-the-simplest-structure-that-meets-the-requirements) applies to process too). Long-lived branches delay integration and multiply merge conflicts.

## BR-02 — Keep branches short-lived and current

**Applies when:** working on a branch · **Enforcement:** tool + review · **Check:** branches are merged or closed within `delivery.<part>.branching.maxBranchAgeDays`; they are updated from the main line before merge.

Split work so each branch can be merged within the configured age (default 3 days), following the plan's steps ([GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually)). Bring changes from the main line into the branch often, and always before merge, so conflicts are small and the pipeline tests the combined result. Delete branches after merge.

## BR-03 — Name branches by type and requirement

**Applies when:** creating a branch · **Enforcement:** tool · **Check:** the name matches `delivery.<part>.branching.namePattern`.

The default pattern is `<type>/<requirement>-<short-title>`, for example `feature/R-0042-partial-refunds` or `fix/R-0051-refund-total`. Types follow the task types: `feature`, `fix`, `hotfix`, `refactor`, `chore` (maintenance), `docs`. Names contain no personal or private information ([FLOW-02](../shared/change-workflow.md#flow-02--commit-hygiene)).

## BR-04 — Protect the main line

**Applies when:** configuring the repository · **Enforcement:** tool · **Check:** main (and release branches) accept changes only through reviewed pull requests with passing checks.

Nobody, human or agent, pushes directly to main or to release branches. Changes arrive through pull requests that pass the required pipeline checks and are approved by someone other than the author ([REV-06](../shared/code-review.md#rev-06--never-approve-your-own-change)). Force pushes and history rewrites are blocked on these branches.

## BR-05 — Merge the way the project chose

**Applies when:** merging a pull request · **Enforcement:** tool · **Check:** the repository allows only the configured `delivery.<part>.branching.mergeMethod`.

- `squash` (default): one commit per pull request on main; simple history; the pull request title becomes the commit message, so it follows the commit convention ([VER-04](versioning.md#ver-04--write-commit-messages-in-the-configured-convention)).
- `rebase`: the branch's commits are replayed on main; keeps small meaningful commits, so each must pass the checks on its own.
- `merge`: a merge commit keeps the branch's history; needed for `gitflow` and `release-branches` when merging release branches back.

## BR-06 — Agents work on their own branch and never rewrite shared history

**Applies when:** an agent makes changes in a repository · **Enforcement:** tool + review · **Check:** agent changes arrive on a named branch through a pull request; no force pushes to branches others use.

An agent creates a branch per task following [BR-03](#br-03--name-branches-by-type-and-requirement), commits in small steps, and opens a pull request when its autonomy allows it; otherwise it leaves the branch for a person. It never commits to main, never force-pushes or rebases a branch someone else has pulled, and never deletes branches it did not create.
