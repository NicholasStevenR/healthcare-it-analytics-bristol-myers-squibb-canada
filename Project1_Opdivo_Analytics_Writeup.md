# Opdivo (Nivolumab) New Starts and 90-Day Persistence SPC Analytics

## Project Overview

I led a statistical process control (SPC) analytics initiative for the BMS Canada medical affairs team to monitor real-world uptake and treatment persistence of Opdivo (nivolumab), our flagship immuno-oncology agent, across Canadian oncology centres. This project provided actionable insights into market dynamics and patient continuity of therapy, directly informing our medical science liaison field strategy, regulatory submissions, and patient support programme optimization.

## Methodology

I designed and implemented a dual-chart SPC framework using Python (pandas, numpy, matplotlib) to analyze 24 months of real-world data from participating oncology centres across Canada. The analysis included:

- **XmR Control Chart**: Monitoring new monthly Opdivo starts with an average of 184.2 new starts per month and upper/lower control limits established from historical variation. This metric tracked market uptake and detection of external drivers of volume changes.
- **p-Chart**: Analyzing 90-day treatment persistence among 500 monitored patients with a baseline persistence rate (p-bar) of 74.4%. This metric assessed patient continuity of therapy and identified periods where clinical or operational factors disrupted treatment continuation.

## Key Findings and Out-of-Control Events

Three significant out-of-control events emerged from the XmR chart, each with distinct clinical and commercial drivers:

- **Month 5 (Above UCL)**: CheckMate-9ER lung cancer trial positive data combined with Opdivo's new public drug formulary (pCPA ODB) listing triggered a substantial surge in prescribing activity, indicating strong market receptivity to expanded indication evidence.
- **Month 14 (Below LCL)**: COVID-19-related suspension of non-urgent oncology clinic activities created a trough in new initiations, reflecting broader healthcare system disruption during pandemic restrictions.
- **Month 22 (Above UCL)**: Regulatory approval of Opdivo adjuvant indications (hepatocellular carcinoma, esophageal cancer, gastric cancer, and bladder cancer) drove renewed uptake as clinicians integrated the expanded indication label into treatment protocols.

The p-chart analysis revealed three critical persistence inflection points:

- **Month 6 (Below LCL)**: COVID-driven infusion centre closures and capacity reductions interrupted treatment continuity for established patients.
- **Month 15 (Above UCL)**: Implementation of the BMS Patient Connect support programme and addition of nurse navigator services improved treatment adherence and persistence.
- **Month 23 (Below LCL)**: Market uncertainty surrounding nivolumab biosimilar entry prompted some patients and clinicians to reassess therapy decisions, temporarily depressing persistence.

## Impact and Application

The SPC analysis provided medical affairs leadership with a data-driven framework for understanding market dynamics beyond simple volume trends. These insights directly informed:

- **MSL Field Strategy**: Equipped our medical science liaisons with evidence to address clinician concerns during the biosimilar transition and to highlight the persistence benefits of our integrated patient support programme.
- **Regulatory and Payer Communications**: Supported submissions to health authorities and payers by quantifying real-world persistence outcomes and demonstrating the clinical value of patient support interventions.
- **Patient Support Programme Optimization**: The documented correlation between Month 15 persistence improvement and programme implementation provided compelling evidence for programme expansion and resource allocation.

This project exemplified how structured analytical methods can translate real-world data into strategic medical affairs insights, bridging the gap between clinical operations and commercial strategy.