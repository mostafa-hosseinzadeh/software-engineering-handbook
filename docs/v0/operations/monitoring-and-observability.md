# Monitoring and observability

Knowing whether the system works for its users, and finding out why when it does not. Monitoring watches for known problems; observability lets people answer new questions about a running system from its logs, metrics and traces. Alerting settings are in [settings](../settings.md#alerting).

## OBS-01 — Emit logs, metrics and traces, connected by IDs

**Applies when:** building or changing a service, job or frontend · **Enforcement:** review · **Check:** the component emits structured logs, metrics and traces; one request can be followed through all three.

Use the three signals together: **logs** for events ([LOG](../backend/logging.md) rules), **metrics** for numbers over time, and **traces** for the path of one request across components. Join them with the same correlation and trace IDs ([MSVC-07](../architecture/microservices.md#msvc-07--make-requests-traceable-across-services)). Prefer a vendor-neutral standard such as OpenTelemetry for instrumentation, so the monitoring backend can change without changing code.

## OBS-02 — Measure the golden signals and the business

**Applies when:** deciding what a component measures · **Enforcement:** review · **Check:** every service reports latency, traffic, errors and saturation; key business flows have their own metrics.

For every service, measure the four golden signals: **latency** (separately for successes and failures, as percentiles, not averages), **traffic**, **errors** and **saturation** (how full the most limited resource is). Add business metrics for key flows (orders placed, payments failed, sign-ins), because a system can be technically healthy while the business flow is broken. Also measure jobs ([JOB-07](../backend/background-jobs.md#job-07--observe-every-run-and-alert-when-a-job-does-not-run)), queues (length, age of the oldest message), caches ([CACHE-07](../backend/caching.md#cache-07--work-without-the-cache-and-watch-it)) and, for frontends, real-user performance ([FE-22](../frontend/performance-and-security.md#fe-22--set-performance-targets-and-check-them-in-the-pipeline)). Keep metric labels to bounded sets; never use user IDs or other unbounded values as labels.

## OBS-03 — Agree service level objectives as requirements

**Applies when:** a service has users who depend on it · **Enforcement:** review · **Check:** the service has written indicators and objectives, and its error budget is tracked.

Choose a few **service level indicators** that reflect what users feel (for example, the share of checkout requests that succeed within one second) and agree **objectives** for them with the requirement owner ([REQ-06](../lifecycle/requirements.md#req-06--state-non-functional-requirements-with-measurable-targets)), such as 99.5% over 28 days. The gap to 100% is the error budget: when it is spent, reliability work comes before new features. Do not promise 100%.

## OBS-04 — Detect outages from outside

**Applies when:** a service or site is available to users · **Enforcement:** tool · **Check:** health checks and synthetic checks run continuously, from outside the system's own network, against the key user journeys.

Expose health checks that report whether an instance can serve requests, including its critical dependencies (for readiness) and only its own process (for liveness). Run synthetic checks from outside the system's network that exercise key journeys (load the home page, sign in, search), so outages are detected before users report them, including when the whole platform or network is down.

## OBS-05 — Alert on symptoms, with an owner and a runbook

**Applies when:** creating or changing an alert · **Enforcement:** review · **Check:** every alert has a severity, an owning team, a runbook link and a clear action; alerts that nobody acted on are removed or changed.

Alert on what users feel (failed or slow requests, broken journeys, objectives at risk) rather than on every possible cause; causes belong on dashboards. Every alert has a severity, an owning team and a link to a runbook saying what to check and do. An alert that fires without anyone needing to act is noise: tune it or delete it, because noisy alerts teach people to ignore the important ones.

| Severity | Meaning | Typical channels |
| --- | --- | --- |
| Critical | Users are affected now; act immediately | Phone call or SMS to on-call, incident platform, messenger bot |
| Warning | Users will be affected if nothing is done | Messenger bot, ticket |
| Info | Worth knowing; no action needed now | Dashboard, daily summary |

## OBS-06 — Send outage alerts to the configured channels, including messenger bots

**Applies when:** configuring alert delivery · **Enforcement:** review + tool · **Check:** critical alerts reach a person through `operations.alerting.channels`; the messenger bot posts outages and recoveries to the configured team channel.

`operations.alerting.channels` lists where alerts go, and `operations.alerting.messengerBot` configures a bot that posts outage alerts to a team chat (for example Slack, Microsoft Teams, Telegram, Mattermost, Discord or Google Chat). For messenger bots:

- Post to a dedicated team channel, named in the settings, not to personal chats.
- Each message states the service, the severity, what users experience, when it started, and links to the dashboard and the runbook. It contains no secrets, credentials or personal data ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)).
- Post the recovery to the same thread or channel when `postRecoveries` is on, so people know when it is over.
- Group repeated alerts for the same problem into one message or thread instead of flooding the channel, and respect the messenger's rate limits.
- Keep the bot's token in the secret store ([CONF-02](../shared/configuration-and-dependencies.md#conf-02--keep-secrets-in-a-secret-store-never-in-the-repository)), and make sure critical alerts also reach a channel that wakes someone up; a chat message alone can be missed at night.
- Send a test alert after every change to alert routing.

## OBS-07 — Keep dashboards with the code

**Applies when:** creating or changing dashboards · **Enforcement:** review · **Check:** dashboards and alert rules are defined as code in a repository and reviewed like code.

Keep one overview dashboard per service (golden signals and objectives) and one per key business flow. Define dashboards and alert rules as code, next to the service or in the infrastructure repository ([CD-06](../delivery/pipelines-and-deployment.md#cd-06--define-infrastructure-and-pipelines-as-code)), so they are versioned, reviewed and recreated with the environment.

## OBS-08 — Watch capacity and cost

**Applies when:** running a service in production · **Enforcement:** review · **Check:** resource use and cost are tracked against limits and budgets, with alerts before limits are reached.

Track the resources each service uses (processor, memory, storage, connections, quotas of external services) against their limits, and alert before a limit is reached, not after. Track cost per service and environment against its budget ([non-functional requirements](../lifecycle/non-functional-requirements.md)), and review both regularly to plan capacity ahead of growth.
