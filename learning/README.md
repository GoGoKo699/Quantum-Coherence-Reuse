# Learn Quantum Coherence Reuse

The central question is whether a finite phase reference can supply many coherent qubits while the reference and the entire output batch remain close to an independent ideal product. The resource law is about initial reference mean energy, with the input pairs' excitation supplied separately.

The single educational anchor is **John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018)**, using the [author's available manuscript](https://cs.uwaterloo.ca/~watrous/TQI/). Only selected foundations from Chapters 1–3 are needed. The book is not a prerequisite to read in full, and its manuscript is not redistributed here.

| Reading intention | Start here |
| --- | --- |
| Build the state, channel and distinguishability foundations | [Watrous bridge](WATROUS_BRIDGE.md) |
| See the complete experiment and argument in one route | [Worked tutorial](TUTORIAL.md) |
| Follow the project's conceptual dependencies | [Thirty milestones](MILESTONES.md) |
| Inspect exact quantifiers or a proof step | [Scientific account](../science/README.md) |
| Reproduce the finite processor | [Verification guide](../verification/README.md) |

The milestone map describes shared understanding targets rather than a reader's assessment or progress. The tutorial connects those targets to a concrete source and to the complete theorem. The bridge translates the book's norms and fidelity convention and supplies the conservation, first-moment, Hellinger and reuse arguments beyond its selected sections. Primary research papers remain necessary for attribution, as explained in [related work](../references/RELATED_WORK.md); they are not additional educational anchors.

Keep four distinctions visible throughout: the complete joint error versus individual marginals, the reference's mean energy versus total supplied energy, a finite construction versus the broad mixed-reference converse, and an explicit matrix description versus efficient hardware control.

After the deterministic processor, work through [one pair with a success flag](TUTORIAL.md#11-one-pair-with-a-success-flag). Explain why keeping the coherent pair on success requires arbitrarily high levels even when the average cost is one. Milestones 29 and 30 connect this example to the two return conditions.
