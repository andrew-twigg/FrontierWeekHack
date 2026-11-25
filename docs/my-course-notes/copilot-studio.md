# Copilot Studio

[copilotstudio.microsoft.com](https://copilotstudio.microsoft.com)

You do not need a Microsoft 365 license. Copilot Studio is a Power Platform product (built on Dataverse), not strictly an M365 one. Because you own both the Entra ID tenant and an Azure subscription, you can get hands-on today without waiting on your employer.
You have two options depending on whether you just want to test in the sandbox or actually publish agents.
Option 1: The Free Trial (Fastest for a course)
How: Go to copilotstudio.microsoft.com and sign up using an Entra ID user account from the tenant you own (personal emails like @outlook.com or @gmail.com will be rejected).
What you get: Full access to build agents, connect tools, and test them in the built-in test chat panel. You can also extend the trial by 30 days once it expires.
The catch: You cannot publish your agent to external channels (like a website or Teams) on a trial license.

Option 2: Pay-As-You-Go via your Azure Subscription (Full features)
If the course requires publishing agents, integrating with Foundry endpoints, or using premium connectors, link Copilot Studio directly to your Azure subscription using Pay-As-You-Go (PAYG) billing.
Cost: You do not need the $200/month capacity pack or a paid per-user license. The Copilot Studio Author role is $0, and you only pay metered Copilot Credits ($0.01 per credit) for actual agent usage. For solo course labs, that usually amounts to a few pounds or less.

How to set it up:

* Sign into the Power Platform Admin Center (admin.powerplatform.microsoft.com) as your tenant admin.
* Create a Power Platform environment (or use your default one) if you don't already have one provisioned.
* Go to Billing and create a Pay-as-you-go billing plan, linking it to your Visual Studio Enterprise Azure subscription and assigning it to your environment.
* In PPAC Settings, enable the Copilot Studio Author role (or assign it to a security group containing your account) so your user can create and manage agents.

Note on Visual Studio Enterprise subscriptions: Your monthly Azure credits cover most Azure-billed meters, though if Microsoft blocks PAYG Power Platform meters on a spending-capped VS Enterprise subscription, you may need to remove the spending limit on the subscription or attach a standard pay-as-you-go Azure subscription instead. Either way, starting with Option 1 (Free Trial) will get you into the studio in two minutes, and you can upgrade the same environment to PAYG later without losing your work.