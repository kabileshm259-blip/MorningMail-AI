\# 🌅 MorningMail AI



> An Always-On AI-powered morning productivity agent built using Amazon Bedrock, AWS Lambda, Amazon EventBridge Scheduler, and Amazon SES.



MorningMail AI automatically generates and delivers a personalized morning productivity email every day at \*\*7:00 AM IST\*\*. Instead of requiring any manual interaction, the agent runs autonomously, creates AI-generated content using Amazon Bedrock (Nova 2 Lite), and sends it directly to the user's inbox via Amazon SES.



\---



\## 🚀 Features



\- ⏰ Automatically runs every morning at 7:00 AM using Amazon EventBridge Scheduler

\- 🤖 Generates personalized productivity emails using Amazon Bedrock (Nova 2 Lite)

\- 💡 Includes a motivational quote, productivity tips, and a daily focus task

\- 📧 Sends emails automatically using Amazon SES

\- ⚡ Fully serverless architecture with AWS Lambda

\- 🔒 Uses IAM roles for secure access to AWS services



\---



\# 🏗️ Architecture



<p align="center">

&#x20; <img src="architecture.png" width="100%" alt="MorningMail AI Architecture"/>

</p>



\---



\## ⚙️ Workflow



```text

Amazon EventBridge Scheduler

&#x20;           │

&#x20;           ▼

AWS Lambda

&#x20;           │

&#x20;           ▼

Amazon Bedrock (Nova 2 Lite)

&#x20;           │

&#x20;           ▼

Amazon SES

&#x20;           │

&#x20;           ▼

User's Email Inbox

```



1\. Amazon EventBridge Scheduler triggers the Lambda function every day at \*\*7:00 AM IST\*\*.

2\. AWS Lambda generates a structured prompt for the AI model.

3\. Amazon Bedrock (Nova 2 Lite) creates a personalized morning productivity email.

4\. AWS Lambda sends the generated email through Amazon SES.

5\. The user receives the email automatically without opening any application.



\---



\# ☁️ AWS Services Used



| Service | Purpose |

|----------|---------|

| Amazon EventBridge Scheduler | Automatically triggers the Lambda every morning |

| AWS Lambda | Executes the serverless business logic |

| Amazon Bedrock | Generates AI-powered email content |

| Amazon SES | Sends the generated email |

| AWS IAM | Secure access management and permissions |



\---



\# 📧 Example Email



Each morning, MorningMail AI generates an email containing:



\- 📅 Today's Date

\- 💬 Motivational Quote

\- ✅ Three Productivity Tips

\- 🎯 One Focus Task

\- 🚀 Encouraging Closing Message



The content is personalized for a student preparing for software engineering placements while learning AWS.



\---



\# 📸 Project Screenshots



\## Architecture



!\[Architecture](screenshots/architecture.png)



\## Lambda Execution



!\[Lambda Success](screenshots/lambda-success.png)



\## EventBridge Scheduler



!\[Scheduler](screenshots/eventbridge-schedule.png)



\## Email Output



!\[Email](screenshots/email-output.png)



\---



\# 🛠️ Technology Stack



\- Python

\- AWS Lambda

\- Amazon EventBridge Scheduler

\- Amazon Bedrock (Nova 2 Lite)

\- Amazon SES

\- AWS IAM



\---



\# 🎯 Challenge Objective



This project was built for the \*\*AWS Builder Center – Build an Always-On Agent Weekend Challenge\*\*.



The objective was to create an AI-powered agent that runs autonomously on AWS without requiring manual interaction. MorningMail AI fulfills this by generating and delivering a personalized morning productivity email every day using a fully serverless AWS architecture.



\---



\# 🚀 Future Improvements



\- 🌦️ Daily weather summary

\- 📰 AI-generated news highlights

\- 📅 Google Calendar integration

\- 📈 Weekly productivity reports

\- 👥 Multi-user support

\- 🔔 Slack or Microsoft Teams notifications



\---



\# 📄 License



This project is licensed under the MIT License.



\---



\## 👨‍💻 Author



\*\*Kabilesh M\*\*



Built with ❤️ using AWS Serverless Services and Amazon Bedrock.

