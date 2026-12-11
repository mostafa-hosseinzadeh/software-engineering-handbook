# How work flows through the handbook

Diagrams of how a person or an agent uses the handbook, from configuration to a merged change. The rules behind each step are linked below each diagram.

## Where instructions come from

Every tool reads its own instruction file, and every instruction file points to the same handbook and the same settings. The tool changes; the rules do not.

```mermaid
flowchart TB
    subgraph UL["User level: every project"]
        UI[User-level instructions<br/>for example ~/.claude/CLAUDE.md,<br/>~/.codex/AGENTS.md]
        US[User-level handbook.settings.json]
    end
    subgraph RP["Repository"]
        AG[AGENTS.md]
        TI[Tool files that import or repeat it<br/>CLAUDE.md, .github/copilot-instructions.md]
        RS[handbook.settings.json]
        SK[Handbook skills, if installed]
    end
    H[(Software Engineering Handbook<br/>compact rule index, rules, task cards)]
    UI --> US
    UI --> H
    TI --> AG
    AG --> RS
    AG --> H
    SK --> H
    US -. defaults, project wins .-> RS
```

See [SET-04](settings.md#set-04--keep-personal-defaults-in-a-user-level-settings-file), [user-level setup](adoption/user-level-setup.md) and [using the handbook with AI tools](adoption/tools/README.md).

## From request to merged change

```mermaid
flowchart TD
    A[Request] --> B[Read settings:<br/>user-level, then project, then nearest folder]
    B --> C[Read the compact rule index]
    C --> D{Name the task type}
    D --> E[Open its task card:<br/>what to read, may change, done when]
    E --> F{Requirement clear?}
    F -- no --> F1[Checkpoint: ask the person] --> F
    F -- yes --> G{Concern about the request?}
    G -- yes --> G1[Raise a concern block;<br/>follow the decision] --> H
    G -- no --> H{Large task, or plan required?}
    H -- yes --> H1[Write the plan;<br/>checkpoint: plan accepted] --> I
    H -- no --> I[Change in small steps,<br/>with tests]
    I --> J[Run checks and gates]
    J -- fail --> I
    J -- pass --> K[Walk the review checklist]
    K --> L[Handoff report:<br/>done, verified, not done, risks, decisions]
    L --> M[Review by a person,<br/>or reviewer agent then person]
    M -- changes requested --> I
    M -- approved --> N[A person merges]
```

Rules: [settings](settings.md), [kinds of work](work/README.md), [REQ-01](lifecycle/requirements.md#req-01--start-every-task-from-a-written-requirement-in-proportion-to-its-size), [AGT-01](agents/challenge-and-autonomy.md#agt-01--raise-concerns-before-implementing-in-one-short-block), [GEN-11](shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually), [FLOW-04](shared/change-workflow.md#flow-04--move-from-requirement-to-plan-to-change-to-review), [GATE-02](adoption/automated-gates.md#gate-02--run-checks-at-every-gate-from-fastest-to-strictest), [review checklist](shared/change-workflow.md#review-checklist), [AGT-11](agents/collaboration.md#agt-11--end-every-task-with-the-standard-handoff-report), [REV-06](shared/code-review.md#rev-06--never-approve-your-own-change).

## Person and agent, step by step

```mermaid
sequenceDiagram
    actor P as Person
    participant A as Agent
    participant R as Repository and CI
    P->>A: Task request (type, requirement, scope, done when)
    A->>R: Read settings, AGENTS.md, compact rule index, task card
    alt requirement unclear or a concern
        A->>P: Questions or concern block
        P->>A: Decision
    end
    opt large task or plan required
        A->>P: Plan
        P->>A: Plan accepted
    end
    loop each plan step
        A->>R: Change with tests, commit
        R-->>A: Checks pass or fail
    end
    A->>R: Push branch, open pull request (autonomy: deliver)
    A->>P: Handoff report
    P->>R: Review, then merge
```

Which of these stops apply is set by `agents.autonomy` and `agents.checkpoints` ([AGT-04](agents/challenge-and-autonomy.md#agt-04--act-only-within-the-configured-autonomy), [AGT-09](agents/collaboration.md#agt-09--stop-at-the-configured-checkpoints)).

## The lifecycle around the code

```mermaid
flowchart LR
    R[Requirements<br/>REQ] --> PL[Planning<br/>PLAN, DES]
    PL --> B[Build and test<br/>parts, TEST]
    B --> RV[Review<br/>REV, FLOW]
    RV --> D[Deliver<br/>BR, VER, CD, RM]
    D --> O[Operate<br/>OBS, OPS, INC]
    O --> E[Evolve or retire<br/>EVO]
    O -- incidents and feedback --> R
    E -- new needs --> R
```

The [overview](README.md#contents) lists the pages for each stage.

## Agent topologies

```mermaid
flowchart LR
    subgraph T1["single"]
        S1[Agent] --> SP[Person reviews]
    end
    subgraph T2["author-reviewer"]
        A1[Author agent] --> A2[Reviewer agent,<br/>fresh context] --> AP[Person reviews]
    end
    subgraph T3["lead-workers"]
        L[Lead agent] --> W1[Worker: files A]
        L --> W2[Worker: files B]
        W1 --> L2[Lead integrates and checks]
        W2 --> L2
        L2 --> LP[Person reviews]
    end
```

`agents.topology` selects one ([AGT-07](agents/collaboration.md#agt-07--choose-the-simplest-topology-that-pays-off)).
