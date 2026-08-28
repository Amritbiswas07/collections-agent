# Part 2 — Predictive analytics on concrete defects

## What they are actually asking for

"Predict defects before they happen" is not yet a question a model can answer, because
it does not name a decision. On the call I would first establish what someone would *do*
differently with a prediction. Three plausible answers, three different projects: change
the mix (days before the pour), delay or re-sequence the pour (hours before), or change
curing and inspection (after). I would assume the second — flag a high-risk pour before
the truck arrives — as the one with a real lever attached.

## The core problem with the data

They have not given us 150 data points. They have given us **three**, photographed 150
times. The unit of analysis for "does this mix cause defects" is the mix; the photos are
pseudo-replication, telling us a great deal about each site's lighting and formwork and
almost nothing new about mix versus outcome.

Worse, the one predictor they have handed us fails at both levels at once. **A mix
design is constant within a project**, so it cannot explain why one pour honeycombed and
the one beside it did not; and *across* projects there are three of them, which is not
enough to fit anything.

Three further gaps, each independently fatal:

- **No negative class.** Every photo is a defect. Nothing distinguishes a bad pour from
  a good one when you only have bad ones.
- **No denominator.** Forty defects out of ten pours is a catastrophe; forty out of ten
  thousand is an excellent record. Without exposure we cannot compute a rate, let alone
  predict one.
- **Documentation bias.** QA engineers photograph what they judge worth reporting. The
  set samples what got written up, not what happened.

And the captions carry a class label and nothing else — no severity, no location, no
date, no link to the batch it came from.

## What can be built now, and why

**1. A structured capture standard, and the discipline to use it.** A controlled defect
vocabulary carrying severity, pour ID, timestamp, location, and a foreign key to the
delivery ticket. Unglamorous, and by a distance the highest-value item here: it is the
only work that makes a real model possible in twelve months rather than never.

**2. A pre-pour risk checklist — rules-based, not learned.** Water-cement ratio, ambient
temperature and wind, time from batching to placement, cure protocol, formwork
condition. These relationships are already established in the literature and in their own
engineers' heads; we need not rediscover them from three projects. It ships in weeks, any
materials engineer can argue with it — which is why it will get used — and it becomes the
baseline any future model must beat.

**3. A photo classifier — a labelling aid, not prediction.** Fine-tuning a pretrained
vision model on ~20 images per defect type is plausible for triage and makes consistent
labelling cheap, which feeds (1). Two caveats stated up front: it classifies a defect
already visible, so it is documentation speed rather than foresight; and on photos from
three sites it will likely learn site-specific lighting rather than defect morphology.

## What cannot be built, and what I would say

No model built on the current data will generalise, and I would not build one. Fitting
to three projects produces a summary of those three projects, dressed up — it validates
beautifully in cross-validation, because the folds share projects, and fails on the next
site. That failure costs twice: the rework it did not prevent, and the credibility the
analytics programme does not get back.

What I would say on the call, roughly:

> "The instinct is right and the data is one layer short. What you have describes what
> went wrong. What a model needs is what was different about the pours that went right —
> and right now we have no record of those at all. Give us three things and we can start
> measuring immediately, have a usable risk checklist within a month, and have a real
> model on a year of your own data. What I would not do is fit something to three
> projects and let you make decisions on it."

I would also warn them about what they will be sold elsewhere: a photo classifier
presented as prediction. It demos beautifully and answers a different question.

## The three things I would ask for

Chosen to supply the three things a supervised model needs and currently has none of:
the predictors, the labels, and the objective.

**1. Batch and placement records, per pour.** Delivery tickets — as-batched water-cement
ratio, admixtures, batch and discharge times, slump results — plus ambient temperature
and humidity at placement, joined to a pour ID.

> **Unlocks the predictors, and turns n=3 into n=hundreds.** The design document is the
> recipe; the ticket is what actually went in the truck. The gap between them — water
> added on site, time in transit, heat — is where the variance lives, and it is the
> within-project variation the mix design can never provide.

**2. The full pour register with outcomes, including every pour that was fine.** QA
sign-off per pour, plus cylinder breaks at 7 and 28 days.

> **Unlocks the labels and the base rate.** The negative class, without which supervised
> learning is not hard but undefined — and the first honest measure of how big the
> problem is: defects per hundred pours.

**3. Cost and consequence per defect.** Rework hours, materials, schedule impact, and
whether each was cosmetic or structural.

> **Unlocks the objective.** Without it every defect weighs the same and the model
> optimises for the most frequent, which is usually the cheapest. Predicting hairline
> surface cracking perfectly is worth little; catching one structural failure may pay for
> the programme. Only the client can answer this, and the answer decides whether to
> proceed at all.

If they can give only one, I take the second: predictors without outcomes is a dead end,
while outcomes with crude predictors still yields a base rate, a trend, and an honest
answer about whether there is a problem worth modelling.

## What success looks like

**Month 1:** capture standard live, checklist in use, baseline defect rate published —
probably their first. **Month 12:** a model trained on their own data, benchmarked
against the checklist and validated on a project it has never seen. If it cannot beat
the checklist, we say so and keep the checklist.
