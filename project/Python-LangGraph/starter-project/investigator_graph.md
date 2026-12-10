# Investigation Workflow

```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	appraiser(appraiser)
	evidence_analyst(evidence_analyst)
	intelligence_researcher(intelligence_researcher)
	lead_detective(lead_detective)
	__end__([<p>__end__</p>]):::last
	__start__ --> appraiser;
	appraiser --> evidence_analyst;
	evidence_analyst --> intelligence_researcher;
	intelligence_researcher --> lead_detective;
	lead_detective --> __end__;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc
```
