# A Recurrent Saddle Value in Scalar-Field Pair Mergers: A Measurement Report

**Skyler I. K. Krieger**

## Abstract

Three independent simulations of pairs of scalar-field lumps approaching merger, run under different configurations in the same frozen model, each produced a saddle-point read of approximately 0.944 at the final analysis time — a value that falls inside the connectivity classifier's pre-registered unresolved band, so that in all three runs the merger's connectivity could not be classified. A fourth run at the same nominal separation completed its merger inside the same time window, so the value is not universal. This report records the pattern exactly as measured. No mechanism is proposed and no physical significance is claimed for the value; the report's purpose is to place a replicated, unexpected measurement on the public record with its full context, so that later work — by the author or others — can test whether it is a property of the model, of the classifier, or of the configurations chosen.

## 1. Background

In the pair simulations reported here, connectivity between two approaching lumps [1] is classified by a saddle read: a normalised measure of how far the field in the region between the lumps has filled in toward the lumps' own level. Before these runs, the classifier's grammar fixed an unresolved band: saddle values inside the band return UNCLEAR — neither MERGED nor SEPARATE — by design, because the instrument was not shown to separate connectivity there.

## 2. The three runs

All runs use the same frozen model (m = 1, λ = 1, field-damping coefficient 0.5) — the parameter set whose collision phenomenology is reported in [2] — and the same classifier grammar, with no criterion changed between runs.

**Run 1 (leg-E pair).** A mirror pair evolved to T = 150 was caught mid-merger; the saddle read was 0.9442 and connectivity was judged UNCLEAR.

**Run 2 (symmetric control, separation d = 7).** A mirror-symmetric, unperturbed control run to T = 150 (2000 steps, final energy E = 1042.751) gave a saddle median of 0.944, again judged UNCLEAR. The run's phase read was locked exactly, as expected trivially from its symmetric construction; the saddle value is the run's only non-trivial output.

**Run 3 (equal-tone control).** A second control configuration, with the two lumps at equal internal tone, likewise returned a saddle read of 0.944 at T = 150 and an UNCLEAR connectivity judgement — the third replication of the same value in the unresolved band.

## 3. The contrasting run

A fourth run, an unkicked control at the same nominal separation d = 7 and the same final time T = 150 (run time 24,342 s; final energy E = 1085.03), completed its merger: one persistent lump in the final window, presence 0.943. Merger completion at this separation therefore straddles T = 150 in this family of configurations: some runs finish by T = 150 and some stall mid-merger at the saddle value reported here. The 0.944 value is a property of the stalled runs, not of every run.

## 4. What is and is not claimed

Claimed: in three independent runs, under three configurations, a mid-merger stall at T = 150 presented the same saddle read, approximately 0.944, inside the classifier's unresolved band. Not claimed: that 0.944 is a threshold, an attractor, or a constant of the model; that the three runs share a mechanism; or that the value has any significance outside this model and this classifier. The candidate explanations — a genuine feature of the merger dynamics in this model, an artefact of the saddle statistic, or a coincidence of configuration choices — are not separated by the present data. Runs at longer final times and at neighbouring separations are the discriminating measurements, and are in progress.

## 5. Conclusion

A replicated measurement is reported without interpretation: three pair-merger runs stall at a saddle read of approximately 0.944, and a fourth completes. The pattern is on record; its explanation is not yet known.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] S. Krieger, collision paper, Zenodo, doi:10.5281/zenodo.23940888.

## Data availability

The run outputs, classifier records, and judging records for all four runs are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
