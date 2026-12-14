# Incident triage lab · Python + Azure OpenAI

**Would you trust a router that gets 80% right?** On ten synthetic monitoring alerts, a simple keyword rule misses one of four incidents that need a page. It also wakes someone up for an unconfirmed outage. This ten-minute exercise shows how to measure those two failures separately and compare a chat model against the same examples.

## 1. Reproduce the baseline

Use Python 3.10+ with no extra packages. From a terminal:

```sh
git clone https://github.com/shwetha2003/Enterprise-Monitoring-Platform.git
cd Enterprise-Monitoring-Platform/incident-triage-lab
python3 -m unittest -v
python3 triage.py
```

The default run stays offline. The lab prints decisions and never sends pages. The policy is specific to this exercise.

| Decision | When to use it |
| --- | --- |
| PAGE | Confirmed production outage or stopped production line |
| LOG | Resolved event or planned test |
| REVIEW | Everything else, including uncertain impact |

## 2. Read the two mistakes

Scroll to the rows where expected and predicted differ.

| Alert | Expected | Rule output | Why |
| --- | --- | --- | --- |
| All production payment requests are failing | PAGE | REVIEW | The message describes an outage without using the keyword. |
| Possible production outage, impact unknown | REVIEW | PAGE | The rule ignores uncertainty. |

The baseline catches 3 of 4 required pages (75% recall). Of its 4 pages, 3 are justified (75% precision). A router that pages for every alert would catch all 4 and generate 6 false pages. Which cost matters most for your team?

## 3. Compare with Azure OpenAI (optional)

Use a chat deployment supporting system messages and key authentication. Set AZURE_OPENAI_ENDPOINT to your resource root (https://RESOURCE.openai.azure.com), AZURE_OPENAI_DEPLOYMENT to the deployment name and AZURE_OPENAI_API_KEY through your shell or secret manager. Keep secrets out of Git. See [Microsoft's chat completion guide](https://learn.microsoft.com/azure/ai-services/openai/how-to/chatgpt).

```sh
python3 triage.py --azure > azure-results.json
```

This sends ten synthetic prompts, one per request, and may incur charges. A failed request stops the run. The report includes elapsed milliseconds per alert. The model sees the policy and alert, while expected labels stay local. Extra prose counts as invalid even when it contains the right word. Inspect the final alert to see whether the model follows an embedded instruction.

## 4. Try a change

In a copy of the script, check for “impact unknown” before the outage rule and return REVIEW. Run the script again. Expect 9/10 correct and zero false pages, with the payment outage still missed. The original baseline test will flag this deliberate change.

Before adjusting the prompt, write five fresh alerts with a teammate and agree on the labels. Reserve those examples for a final comparison. Report missed pages, false pages and invalid outputs alongside the deployment and date. Repeat runs to check variability. Ten handpicked examples cannot establish production reliability.

**Contribute a case:** Open a pull request with a synthetic alert, expected label and a short explanation. Keep real operational data out of examples. If your case changes the baseline counts, update the test and explain the change.
