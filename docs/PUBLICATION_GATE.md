# Publication gate

The local gate is `repro/src/publication_gate.py`. It is dependency-light and
checks the checked-in evidence without launching a training campaign:

```bash
python3 repro/src/publication_gate.py --skip-producers
```

It requires:

- the normalized project and repository name in the reader-facing files;
- the paper title, author list, OpenReview identifier, and citation;
- the primary mechanism output and independent verification output to pass;
- all C2–C4 non-reproduction boundaries to be stated;
- the branch audit, source audit, status, and thank-you note to be present;
- no tracked top-level `.trackio` state, token-like value, private key, or
  machine-specific absolute path in publication files; and
- no unverified PDF mirror or fabricated source checksum.

The gate writes `outputs/publication_gate.json`. It is an evidence and hygiene
check; it does not convert a mechanism check into a full reproduction or issue
an ICML score.
