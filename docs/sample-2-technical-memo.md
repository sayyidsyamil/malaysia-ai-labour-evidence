# Before funding an AI pilot: what a simulation can and cannot tell a Malaysian SME policymaker

**AI-assisted working draft for author review. Not submitted.**

Evidence cutoff: 2 December 2026. This memo proposes an approach; no original simulation, calibration or pilot evaluation has been conducted. Recommendations are judgments, not findings.

## 1. Start with the funding decision

Should an agency subsidise AI software, training or better business records? KRI’s 2026 discussion paper describes digitalisation among Malaysian micro and small enterprises as broad but shallow, with weak integration across business functions and persistent capability constraints.[1] This is evidence about digitalisation, not a national estimate of AI adoption or proof that any particular subsidy works.

The proposed question is narrower: could AI-assisted customer enquiries reduce the cost of delivering an acceptable answer, after training, review and correction? Specify the eligible firms, tasks, budget and quality threshold before choosing a model. Count worker time and service quality, not merely software purchased.

## 2. Choose the simplest useful model

A simulation is a simplified working representation of a process. An agent-based version represents individual firms or workers following specified rules and interacting over time.[2] For this proposed pilot, firms might differ in record quality, staff experience and available training time. A possible rule would let use increase after successful trials and decline after costly mistakes. These are proposed modelling choices, not observed Malaysian behaviour.

Simulation is useful when the decision depends on sequences, bottlenecks or interactions: training takes staff away from enquiries, for example, while faster drafting might increase the queue for human review. It helps ask what follows *if* particular assumptions hold. A spreadsheet may suffice when these interactions do not matter. Regression can describe relationships or support causal estimation under an appropriate research design. Neither approach is universally superior; they answer different questions and can complement one another.[2]

## 3. Separate invented firms from observed firms

A synthetic dataset would contain constructed records, not interviews with real businesses. An entirely invented dataset could demonstrate code and accounting logic, but could not establish Malaysian adoption, employment effects or programme returns. Even synthetic records matched to published totals would not automatically reproduce unobserved behaviour.[3]

Calibration means choosing model settings using evidence. For this proposal, task timings, correction rates and training attendance would need suitable business records or pilot observations; published aggregate statistics could constrain firm composition, not reveal every behavioural rule. Record each input’s source, period, coverage and uncertainty. Keep assumed values visibly separate from measured ones. Where evidence is missing, explore a range rather than disguise a guess as an estimate.[3]

<!-- pagebreak -->

## 4. Check the model before trusting its story

Verification asks whether the code follows its stated rules; validation asks whether the representation is adequate for its intended purpose. Proposed checks include sensible behaviour with no uptake, no time-saving benefit or very high review costs. Ask business owners and workers whether the workflow is recognisable. Where data permit, reserve observations not used for calibration and compare predicted task times and continued use with those observations.[4]

Compare against a simple spreadsheet or regression baseline using the same evidence and outcomes. Additional complexity should earn its place through better performance on new observations or a clearly demonstrated ability to answer an interaction-dependent question. Repeat stochastic runs with different random seeds, and vary uncertain assumptions jointly. Distinguish randomness within the model from uncertainty about its inputs and rules. A narrow spread across runs does not remove the latter uncertainty.[3,4]

## 5. Do not mistake scenarios for causal effects

A model can produce a difference between “support” and “no support” because its rules assume support changes behaviour. That alone does not show a real subsidy caused the difference. Different mechanisms may fit the same historical pattern.[3] Present scenarios as conditional possibilities, not forecasts with unwarranted confidence.

External evidence also needs boundaries. Brynjolfsson, Li and Raymond’s published customer-support study finds productivity gains that differ across workers in one firm.[5] It does not establish Malaysian SME returns or economy-wide job losses. Use it to motivate questions about worker experience and task suitability, not to import an effect size unchanged.

## 6. Fund learning, then decide whether to expand

Before rollout, collect a baseline. Define adoption operationally: distinguish access, initial trial, repeated use on eligible tasks and continued use after support ends. Report denominators and follow-up periods, including firms that stop using the tool. Combine usage records with worker interviews; activity alone is not benefit.[6]

Where feasible, randomly allocate eligible firms to immediate support or a later offer; otherwise justify a credible comparison design and its assumptions.[2] Pre-specify outcomes: quality-adjusted task time, full operating costs, errors and worker workload. Record other changes, spillovers, attrition and tool versions. Agree minimum useful gains and safeguards before seeing results. The funding judgment should be conditional: proceed with a bounded, measurable pilot when uncertainty can be reduced; expand only with credible benefits after costs and acceptable harms. Simulation can sharpen that decision, not replace evaluation.

### Primary references

[1] Suhaimi & Halim (2026), *From Survival to Scale*, KRI.
[2] HM Treasury (2026), *Magenta Book Annex A*, A1.9 and A2.
[3] Windrum, Fagiolo & Moneta (2007), *Empirical Validation of Agent-Based Models*.
[4] Richiardi et al. (2006), *A Common Protocol for Agent-Based Social Simulation*.
[5] Brynjolfsson, Li & Raymond (2025), *Generative AI at Work*.
[6] HM Treasury (2026 HTML version), *Impact Evaluation of AI Interventions*.
