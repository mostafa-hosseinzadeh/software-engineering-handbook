# On-call and runbooks

Who responds when the system fails, and what they do. Alerts that reach them are defined in [monitoring and observability](monitoring-and-observability.md).

## OPS-01 — Make someone responsible at every hour the service must be up

**Applies when:** a service has availability objectives outside working hours, or critical alerts · **Enforcement:** review · **Check:** an on-call schedule covers the service's hours, with a primary and a backup, and critical alerts reach the person on call.

Cover the hours in which the service's objectives apply ([OBS-03](monitoring-and-observability.md#obs-03--agree-service-level-objectives-as-requirements)) with an on-call schedule: a primary and a backup, rotated fairly, with handovers that pass on open problems. Route critical alerts to a channel that reaches the person on call at any hour ([OBS-06](monitoring-and-observability.md#obs-06--send-outage-alerts-to-the-configured-channels-including-messenger-bots)). The people who build a service take part in running it, so they feel the cost of its failures.

## OPS-02 — Escalate on a clear path

**Applies when:** the person on call cannot resolve a problem, or it is serious · **Enforcement:** review · **Check:** the escalation path, with contacts and time limits, is documented and reachable.

Document who to call next and when: the backup after a set time without acknowledgement, the owning team's experts for their components, the incident lead for serious incidents ([INC-02](incident-management.md#inc-02--give-every-serious-incident-a-lead-and-clear-roles)), and the providers of external services with their support contacts and contract details. Escalating early is a strength, not a failure.

## OPS-03 — Write a runbook for every alert and routine task

**Applies when:** creating an alert, a job or an operational task · **Enforcement:** review · **Check:** every alert links to a runbook; runbooks are in the repository and were tried by someone other than the author.

A runbook says, for one alert or task: what it means, how to confirm the problem, the likely causes, the steps to restore service (with exact commands or screens), how to verify recovery, and who to escalate to. Keep runbooks in the documentation or service repository, linked from alerts ([OBS-05](monitoring-and-observability.md#obs-05--alert-on-symptoms-with-an-owner-and-a-runbook)) and jobs ([JOB-08](../backend/background-jobs.md#job-08--configure-own-and-document-every-job)). Have someone other than the author try each runbook, update it after every incident where it fell short, and automate steps that are repeated often.

## OPS-04 — Practice recovery before it is needed

**Applies when:** a service has backups, failover or disaster recovery plans · **Enforcement:** review · **Check:** restores and failovers are rehearsed on a schedule, and the results are recorded.

A backup that has never been restored is a hope, not a backup. Rehearse restores, failovers and the main runbooks on a schedule, in a safe environment, measure how long they take against the recovery objectives ([non-functional requirements](../lifecycle/non-functional-requirements.md)), and fix what the rehearsal reveals.
