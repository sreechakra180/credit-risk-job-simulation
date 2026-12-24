# Demo script: Credit Delinquency Prediction

Video: [watch the video](https://sreechakra180.github.io/project-videos/credit-risk-job-simulation/) (3:10, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Perfect on old customers. Blind on new ones. | For customers it had already seen, this model was perfect. Among new ones, it marked all twenty four late payers as low risk. |
| 0:08 | Who will miss a payment? | A bank wants to help customers before they miss a payment. For that, it must know who is at risk. |
| 0:15 | Who will miss a payment? | In this job simulation, I test if customer data can tell. The answer is a surprise. |
| 0:22 | What it can do | These are the main features. 500 customer records. Three models compared. |
| 0:29 | What it can do | Also: risk groups saved as CSV. Written analysis and plan. |
| 0:35 | Architecture | The table has five hundred customers. Five values are used. |
| 0:40 | Architecture | Three models try to find the late payers. |
| 0:43 | Architecture | The result is a file with a risk group for each customer. |
| 0:47 | One run, step by step | Here is one run, step by step. Load and clean the data. Create payment features. Train three models. |
| 0:56 | One run, step by step | Then: check recall and AUC, not only accuracy. Save risk groups. |
| 1:03 | How the code is organised | The code has 4 main parts: baseline, forest, XGBoost and report. |
| 1:08 | How the code is organised | The best place to start reading is the first one. Its job: logistic regression. |
| 1:15 | Random forest | Eighty three percent correct. That sounds good. |
| 1:19 | Random forest | But look at the second row. It did not find a single late payer. |
| 1:24 | With balanced training | Late payers are rare. So this script creates extra examples of them, only for the training. That is correct. |
| 1:32 | With balanced training | But the score stays at about zero point four. A coin gives zero point five. |
| 1:38 | A trap in the last step | At the end, the script gives a risk to all customers, also to those it learned from. |
| 1:44 | Why the file looks so good | For customers it has seen, the model is perfect. It simply remembers them. |
| 1:50 | Why the file looks so good | For new ones, it marks every late payer as low risk. So do not use this file. |
| 1:56 | Preparing the values | The payment history of six months becomes one number: on time is zero, late is one, missed is two. |
| 2:03 | Preparing the values | Then the average goes into the model, together with the credit score, the debt, and two more values. |
| 2:09 | How to repair the file | Give each customer a value from a model that has not seen this customer. This is called cross validation. |
| 2:16 | Design choices | Why is it built this way? Three models show that the limit is the data, not the algorithm. |
| 2:23 | Size and tools | It is built with Python, pandas, scikit-learn, XGBoost and imbalanced-learn. |
| 2:28 | Size and tools | In total, it has about 201 lines of code in 6 files. There are no automated tests yet. |
| 2:36 | What a reviewer should know | The honest result is: this data does not predict late payment. Tell the bank exactly that. |
| 2:42 | What a reviewer should know | Use better data, for example the income over time, or earlier delays on other loans. |
| 2:48 | What a reviewer should know | Accuracy hides the problem. Always look at the group you search for. |
| 2:53 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:59 | Run it yourself | Its status today: completed, live tested, with a negative result. |
| 3:04 | Closing card | Eighty three percent, and still useless. That is the lesson. |

<!-- detailed-video:end -->
