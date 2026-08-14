# Source and provenance audit

## Paper

The paper is *Covariance Volume Maximization for Embodied Latent Exploration in
Deep Reinforcement Learning*, OpenReview `nfxxgHgWiL`. The title, author list,
and paper links are recorded in [`sources.json`](../sources.json). The indexed
paper record describes the policy-mixture behavioral encoder, exact covariance
log-det bonus, D-optimal interpretation, and embodied navigation/manipulation
experiments.

The OpenReview forum and PDF URLs are retained as the authoritative source
links. During this audit, both public endpoints returned a browser-verification
response to noninteractive retrieval. The PDF is therefore not copied from an
unverified mirror and has no fabricated local checksum.

## External companion

The linked [Hugging Face logbook](https://huggingface.co/spaces/DineshAI/nfxxgHgWiL)
contains a later artifact at commit
`eddc623e838c8d80f5ef4105a1be930b7a9fd0af`. It reports a 20,000-transition
mechanism audit and an eight-seed four-rooms Q-learning pilot. Those files are
outside this Git repository, so this audit records them as external context and
does not use them to change the local claim statuses.

## Local implementation boundary

The local code is an independent NumPy mechanism check. It is not an author
release, and no official implementation repository or checkpoint is claimed.
There are no datasets, simulators, robot assets, training logs, or private
credentials in the publication surface.
