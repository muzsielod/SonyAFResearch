# GitHub Actions firmware reconnaissance

The workflow in [firmware-analysis.yml](../.github/workflows/firmware-analysis.yml) attempts to retrieve the official Windows updater packages for ILCE-7 firmware 3.20 and ILCE-7M2 firmware 4.01, then runs the published fwtool v1.2 unpacker on a disposable Windows runner.

It is deliberately limited to static inspection:

- It does not connect to a camera or launch either Sony updater.
- The Sony updater executables and extracted firmware payloads stay in the runner's temporary directory.
- Only a text report containing package hashes, fwtool configuration, extracted paths, sizes, and hashes is committed to this research branch.
- No Sony firmware binary or extracted partition is committed or attached as an artifact.
- If Sony's support page does not expose a direct download URL to the runner, or if fwtool cannot parse either package, the run fails visibly rather than substituting an unofficial firmware source.

The workflow is experimental. A successful extraction inventory is not evidence that the autofocus algorithms can be transplanted between camera models.


## First runner attempt (2026-12-26)

The first Windows runner reached the Sony support host but Sony returned an HTTP access-denied response for the US support page before any updater download began. The workflow was then amended to try official Sony regional support pages (Ireland/Australia/Asia for ILCE-7; UK/India for ILCE-7M2). No unofficial mirrors are used.


The regional fallback also received HTTP 403 responses from all three tested ILCE-7 support hosts (Sony Ireland, Australia, and Asia). The workflow was adjusted to continue per model so the ILCE-7M2 regional pages can be tested independently and the outcome for both models can be recorded in one report.
