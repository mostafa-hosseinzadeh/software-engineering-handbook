# Release

Change task: publish a new version of a part to its users.

- **Typical request:** "Release the backend with the refund changes."
- **Requirement:** the requirement IDs included in the release, and any date or audience constraints.
- **Read:** [RM-01](../lifecycle/release-management.md#rm-01--approve-releases-in-proportion-to-their-risk) to [RM-03](../lifecycle/release-management.md#rm-03--tell-the-right-people-before-and-after-a-release), [VER-02](../delivery/versioning.md#ver-02--know-what-a-breaking-change-is-for-each-kind-of-artifact) to [VER-05](../delivery/versioning.md#ver-05--publish-release-notes-for-every-release), [CD-02](../delivery/pipelines-and-deployment.md#cd-02--build-once-promote-the-same-artifact) to [CD-04](../delivery/pipelines-and-deployment.md#cd-04--roll-out-gradually-and-know-how-to-go-back), [CD-09](../delivery/pipelines-and-deployment.md#cd-09--coordinate-releases-across-repositories) when parts are released separately.
- **May change:** the version, the changelog's release section, release tags, and the requirement statuses of what is delivered.
- **Must not change:** code or tests. Anything found broken during the release is fixed as its own bug fix, not inside the release.
- **Before starting:** the main line is green; the changes in the release are known; breaking changes are identified; the person who decides the version number (where the scheme needs a decision) has decided it.
- **Deliver:** the new version, the changelog section with requirement IDs, the tag, the artifact promoted through the environments, user release notes where users are affected, and requirement statuses set to `implemented`.
- **Done when:** the release is running in production, its health and key metrics are normal after the rollout, and the release notes are published.
- **Review focus:** is the version right for what changed, are breaking changes called out first, was the same artifact promoted, is the way back known?
