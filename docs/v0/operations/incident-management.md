# Incident management

What to do when users are affected: restore service first, communicate clearly, then learn so it does not happen again. The [incident response](../work/incident-response.md) and [post-incident review](../work/post-incident-review.md) cards describe the tasks; a code fix during an incident is a [hotfix](../work/hotfix.md).

## INC-01 — Classify incidents by impact

**Applies when:** an incident is declared · **Enforcement:** review · **Check:** every incident has a severity from the project's scale, set when it is declared and updated as impact becomes clear.

| Severity | Impact | Response |
| --- | --- | --- |
| SEV1 | A core function is unavailable to many users, data is lost or exposed, or money is at risk | Immediate; incident lead and team assembled; status updates at least every 30 minutes |
| SEV2 | A core function is degraded, or a major function is unavailable for some users | Immediate during service hours; regular updates |
| SEV3 | A minor function is affected, or a workaround exists | Next working hours |

Declare an incident early, and downgrade it later if it turns out smaller; a late declaration costs more than a false alarm. Suspected security incidents and personal data breaches follow the organization's security procedure in addition, because legal notification deadlines may apply.

## INC-02 — Give every serious incident a lead and clear roles

**Applies when:** a SEV1 or SEV2 incident is declared · **Enforcement:** review · **Check:** the incident record names the lead, the communicator and the people working on it.

The **incident lead** coordinates: decides priorities, assigns work and declares the end. The **communicator** keeps users, support and management informed. **Responders** investigate and act. In small teams one person may hold several roles, but the lead's job is coordination, not debugging. Work in one shared channel and keep a timeline of observations, decisions and actions as they happen.

## INC-03 — Restore service first, find the root cause later

**Applies when:** responding to an incident · **Enforcement:** review · **Check:** the first actions aim to restore service: roll back, fail over, switch off a feature or scale up.

Use the fastest safe way to restore service: roll back the last release ([CD-04](../delivery/pipelines-and-deployment.md#cd-04--roll-out-gradually-and-know-how-to-go-back)), switch off a feature flag, fail over, scale up, or apply a runbook step ([OPS-03](on-call-and-runbooks.md#ops-03--write-a-runbook-for-every-alert-and-routine-task)). Fix the root cause afterwards, as a hotfix or a normal change. Record every action with its time, and preserve evidence (logs, data, configuration) before it is lost.

## INC-04 — Communicate early, regularly and honestly

**Applies when:** an incident affects users or other teams · **Enforcement:** review · **Check:** the first notice went out within the agreed time; updates followed at the promised interval until resolution.

Tell affected users and internal teams early that there is a problem, what is affected, and when the next update will come, even before the cause is known. Update at the promised interval, through the status page and agreed channels, including messenger bots ([OBS-06](monitoring-and-observability.md#obs-06--send-outage-alerts-to-the-configured-channels-including-messenger-bots)). Announce the resolution and what users need to do, if anything. Never guess publicly about causes, and never hide impact.

## INC-05 — Review every serious incident without blame

**Applies when:** a SEV1 or SEV2 incident is resolved, or a smaller one could have been worse · **Enforcement:** review · **Check:** a written review exists within the agreed time, with a timeline, causes, what went well and badly, and owned follow-up actions.

Hold a post-incident review focused on how the system and process allowed the failure, not on who made a mistake; people act reasonably on what they knew at the time. Write down the timeline, the impact, the contributing causes (usually several), what helped and what hindered detection and recovery, and follow-up actions. Share the review with everyone who can learn from it.

## INC-06 — Track follow-up actions to completion

**Applies when:** a post-incident review produces actions · **Enforcement:** review · **Check:** each action has an owner, a due date and a task; open actions are reviewed regularly.

Each follow-up action becomes a task with an owner and a due date: a test that would have caught the problem, an alert that would have detected it sooner, a runbook update, a design change. Prioritize them against feature work explicitly, and review open actions regularly. A review whose actions are never done will be written again for the next incident.
