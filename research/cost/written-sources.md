# Cost (step 59): written sources

Question: what is it costing, and what would cut it? In scope: seeing and
attributing cost, cost per unit of work, the big levers (waste, purchase terms,
storage classes and retention, data transfer), risks of cutting. Out of scope:
headroom sizing (step 58), CDNs, multi-region cost sums, instance size prices
on the scaling page.

Researched 2026-12-26. Robots files checked; pages and PDFs fetched with curl
(default client name). Read by search hit and nearby passage unless noted.
Figures and charts were not seen. Cloud price tables that load by script did
not show; only prices written in the page text were read.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| C1 | AWS Well-Architected, cost design principles, https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/design-principles.html | partial read | First principles |
| C2 | FinOps Foundation, *FinOps Principles*, https://www.finops.org/framework/principles/ | full text read | The principles page (CC BY 4.0) |
| C3 | Google SRE book, "Introduction", https://sre.google/sre-book/introduction/ | partial read | Efficiency and provisioning |
| C4 | AWS, Spot Instances and interruptions, https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html and https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-interruptions.html | partial read | Definition, fit, two-minute notice |
| C5 | AWS, Savings Plans, https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html and https://aws.amazon.com/savingsplans/compute-pricing/ | partial read | Terms and stated maximum discounts |
| C6 | AWS, S3 storage classes, https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html | partial read | Minimum sizes, durations, retrieval fees |
| C7 | AWS, EC2 on-demand pricing, https://aws.amazon.com/ec2/pricing/on-demand/ | partial read | Data transfer text |
| C8 | AWS Architecture Blog, *Overview of Data Transfer Costs for Common Architectures*, https://aws.amazon.com/blogs/architecture/overview-of-data-transfer-costs-for-common-architectures/ | partial read | Zone, Region, NAT and endpoint passages |
| C9 | AWS, Cost Anomaly Detection and cost allocation tags, https://docs.aws.amazon.com/cost-management/latest/userguide/getting-started-ad.html and https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html | partial read | Opening definitions |
| C10 | Verma et al., Borg, EuroSys 2015, https://research.google.com/pubs/archive/43438.pdf | partial read | Utilisation and sharing |
| C11 | Wang and Casado, *The Cost of Cloud, a Trillion Dollar Paradox*, a16z, https://a16z.com/the-cost-of-cloud-a-trillion-dollar-paradox/ | partial read | Repatriation estimates |
| X1 | Barroso et al., *The Datacenter as a Computer* (Springer) | could not access | HTTP 503 |

## Findings

### What it is and why
- Resource use depends on demand, capacity and software efficiency; all three
  are levers (C3). [verified: read in source]
- Measure business output against delivery cost (C1); unit economics show
  value better than total spend; engineers own cost from design onward, and
  data must be timely (C2). [verified: read in source]

### Levers and when each fits
- **Stop what is idle.** AWS example: development and test machines used 40
  of 168 hours a week can save about 75 percent if stopped otherwise (C1).
  [verified: read in source]
- **Commit** to an hourly spend for one or three years for a discount; AWS
  states up to 66 percent (flexible plan) and up to 72 (narrow plan) (C5). Fits
  steady load; you pay the commitment either way, which is our reading.
  [verified: read in source] / [derived]
- **Spot** spare machines are cheaper but can be taken back with a two-minute
  notice; fits work that tolerates interruption (C4).
  [verified: read in source]
- **Storage class.** Colder classes add minimum durations and retrieval fees;
  Standard-IA bills small objects as 128 KB and at least 30 days;
  Intelligent-Tiering does not monitor or move objects under 128 KB (C6).
  [verified: read in source]
- **Network.** Inside one zone free; across zones in a Region 0.01 USD per GB
  in each direction for EC2 and several services (C7); not all services
  charge: RDS multi-AZ replication does not (C8); NAT gateways add a per-GB
  processing fee, and gateway endpoints to S3 and DynamoDB avoid transfer
  charges in Region (C8). [verified: read in source]
- **Sharing machines** across workloads lowers the count needed (C10).
  [verified: read in source]
- **Move off the cloud.** C11 estimates one third to one half the cost at
  scale. It is an investor's estimate from interviews and filings, not a
  measurement. [verified as that source's claim]

### Failure modes and defences
- A cold class can cost more than hot storage for small or short-lived objects
  (C6). [derived]
- Spot interruption and commitments that outlive the workload (C4, C5).
  [derived]
- Cutting spare capacity removes failure cover; see step 58. [derived]
- Alerts on unusual spend and tags to attribute it (C9).
  [verified: read in source]

## Numbers
- C7: 0.01 USD per GB each direction across zones; page read 2026-12-26.
  Region and service can differ.
- C5: "up to" maximums, not typical results.
- Derived: 100,000 GB a month crossing zones, charged both sides, is
  100,000 x 0.02 = 2,000 USD a month. [derived]
- Derived: 40 of 168 hours is 24 percent of the week, a saving of 76 percent
  on those hours' charge; AWS rounds to 75. Storage still bills. [derived]

## Disagreements and open questions
- C11 favours repatriation at scale; C1 and C2 assume optimising in place. No
  neutral measurement was found.
- Current per-GB storage and internet egress prices were not read. Do not
  quote them.

## Further reading picks
- C2: two minutes; the shared vocabulary.
- C8: a map of where network charges arise.
- C6: read before moving data to a cold class.
