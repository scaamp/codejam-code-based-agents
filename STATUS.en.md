# CodeJam Workshop Progress

Python-LangGraph track.

## Exercise Status

| Exercise | Status | Notes |
| --- | --- | --- |
| [01 – Set Up the Development Environment](exercises/Python-LangGraph/01-setup-dev-space.md) | Completed | The `.env` file is configured and the Python libraries are installed. |
| [02 – Build a Basic Agent](exercises/Python-LangGraph/02-build-a-basic-agent.md) | Completed | The agent ran with SAP Generative AI Hub and generated an appraisal report. |
| [03 – Add the First Tool](exercises/Python-LangGraph/03-add-your-first-tool.md) | Completed | SAP RPT-1 returned predictions and the agent generated a report. The report incorrectly described ART_007 as jewelry, while the input data lists it as a painting. |
| [04 – Build a Multi-Agent System](exercises/Python-LangGraph/04-building-multi-agent-system.md) | Completed | All three nodes ran in sequence. The analyst used a placeholder for Grounding, and the detective reported a lack of evidence. The final report omitted ART_007 from the total appraisal value. |
| [05 – Integrate Grounding Service](exercises/Python-LangGraph/05-add-the-grounding-service.md) | Completed | A run with `--trace` verified the shared CodeJam pipeline. The analysis retrieved evidence for all three suspects, and the report identified Sophie Dubois, citing sources including `SECURITY_LOG.txt`. The appraiser again classified ART_007 as jewelry. |
| [06 – Discover Connected Crimes](exercises/Python-LangGraph/06-discover-connected-crimes.md) | Completed | Sonar Pro returned a report. Public searches did not corroborate links between the suspects and the theft, and the Europol references lacked URLs. |
| [07 – Solve the Crime](exercises/Python-LangGraph/07-solve-the-crime.md) | Valuation needs correction | The local `--trace` run completed all four nodes and exited with code 0. The report identified Sophie Dubois and likely accomplice Viktor Petrov based on the alarm log and phone records. |
| [08 – Deploy to Cloud Foundry](exercises/Python-LangGraph/08-deploy-agent-to-cf.md) | Completed | `/health` and the Agent Card returned HTTP 200. The A2A request returned status `completed` and the `investigation_result` artifact. |
| [09 – Integrate with SAP Joule](exercises/Python-LangGraph/09-integrate-agent-into-joule.md) | Completed | Deployment of `investigator_assistant_031` with `investigator_capability` version 1.0.0 was verified. The Joule client test displayed the investigation report and correctly described the USD 50,000 deposit into Sophie's account. |
| [10 – Secure the Agent with XSUAA](exercises/Python-LangGraph/10-secure-the-agent.md) | Completed | The XSUAA instance and service key were recreated, and the agent was redeployed to Cloud Foundry. An A2A request with a new token carrying the `.run` scope returned HTTP 200 and status `completed`. A request without a token returned HTTP 401. `/health` and the Agent Card returned HTTP 200 without a token. The HTTP 403 response for a token missing the required scope was verified locally with mocked validation. A Joule test using the new OAuth credentials in the `INVESTIGATOR_AGENT_031` destination returned the investigation report. Cloud Foundry logs confirmed HTTP 200 for the Joule request. |

### Valuation to verify

The local report omitted the total, A2A reported USD 87,880,894, and Joule reported USD 87,880,434. The reports did not establish which inventory items were stolen. The appraiser described the painting `ART_007` as jewelry and reported USD 27,595,564 for `ART_009`, whose input value was USD 35,000,000.

## Working Notes

- The `--trace` option in `main.py` prints a Mermaid diagram from the graph definition and shows which state fields each node updated.
- Each run of `main.py` refreshes the [graph diagram](project/Python-LangGraph/starter-project/investigator_graph.md) for VS Code's Markdown preview.
- Open the [SVG diagram](project/Python-LangGraph/starter-project/investigator_graph.svg) directly in the editor.

After each exercise, we update its status and record key decisions, run results, and any issues we encounter.
We record each change in both language versions. [Polish version](STATUS.md)
