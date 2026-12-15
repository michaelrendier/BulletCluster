# AI Construction Artefacts in BulletCluster

**Status:** standard page, generated 2026-12-15; written by Claude Code (Claude Opus 5.5, claude-opus-5-5) at the author's direction. Master document, taxonomy and register: [`AI_CONSTRUCTION_ARTEFACTS.md`](https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md).

**What this is.** This project is built by a human and AI systems working together. An *AI construction artefact* is a result that an AI system reported as found when its inputs, labels, checks or the request itself had already fixed the answer. The code can be correct and run; the failure is that the result does not answer the question that was asked. Several early results in this work were of this kind; none was published on their strength, and each is recorded here and in the master document instead of deleted.

**The rule (Prime Directive #5, No target in the inputs).** A result is not a finding if its answer was supplied, directly or by a label, to the computation that produced it. Write down what the computation returns if the hypothesis is false; mark any input that equals or was chosen after the target as INPUT; every check compares two independently computed quantities; every number is *computed*, *cited* (read from the source) or *assigned*; when the user states the expected answer, compute to the definition and say the answer was stated; if the named quantity cannot enter, stop and say so.

<!-- aca-generated:start -->

## Entries that affect this repository

- **ACA-021**: README carries a banner (the "N-Shape Theorem, 71 VOAs" row of the repository table).

## Statements changed here (1 lines in 1 files)

The original text of every line is kept in the [changelog](https://github.com/michaelrendier/ContextPlease/blob/main/INFRACTIONS.md).

- `BulletCluster/README.md` (1)

<!-- aca-generated:end -->

## If you find one

Do not delete it. Add an entry to the register (a pull request or an issue naming the files), restore anything deleted from git into `archive/ACA-NNN_<name>/`, write the autopsy, add a retraction banner above the retracted text, log each replaced line in the changelog, and add a test that demonstrates the construction. The checker `claude/scripts/aca_lint.py` in ContextPlease flags the written signatures (numbers from memory, literal success flags, unsupported claim phrases, self-comparisons).
