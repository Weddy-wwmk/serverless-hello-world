# Serverless "Hello World" with AWS Lambda & Python

A cloud-native, event-driven microservice that demonstrates how to handle dynamic web requests without managing a physical server.

## 📌 Project Overview
This project uses **AWS Lambda** as a stateless compute service and **Amazon API Gateway** as the entry point. The function is written in Python and is designed to parse incoming "events" to deliver a personalized greeting.

### Key Concepts Demonstrated:
* **Serverless Architecture**: No infrastructure to manage; scales automatically with traffic.
* **Event-Driven Design**: The code only executes in response to an HTTP trigger.
* **Statelessness**: Each request is independent, ensuring high availability and easy scaling.

---

## 🏗️ Architecture
The flow of data follows this path:
**User (Browser) ➔ API Gateway ➔ AWS Lambda ➔ JSON Response**

![AWS Lambda Designer](./images/The Lambda Designer.png)
*Figure 1: The Lambda Designer showing the API Gateway trigger successfully linked to the function.*

---

## 🛠️ Technology Stack
* **Language:** Python 3.12
* **Cloud Provider:** AWS (Lambda, API Gateway, CloudWatch)
* **Tools:** VS Code, Git

---

## 🚀 How to Use
The API is configured to accept a `name` parameter via the URL query string.

1. **Default Request:**
   - URL: `https://your-api-id.execute-api.region.amazonaws.com/default`
   - Response: `{"message": "Hello World from Serverless!"}`

2. **Dynamic Request (The "Weddy" Test):**
   - URL: `https://your-api-id.execute-api.region.amazonaws.com/default?name=Weddy`
   - Response: `{"message": "Hello Weddy from Serverless!"}`

![Browser Result](./images/browser_result.png)
*Figure 2: Successful dynamic response in the browser using the "Weddy" parameter.*

---

## ✅ Deployment & Testing
1. **Lambda Configuration:** The function was authored from scratch using the `lambda_handler` pattern.
2. **Trigger Setup:** An HTTP API was created in API Gateway with "Open" security for this demonstration.
3. **Execution Proof:**
   ![Lambda Test Success](./images/test_success.png)
   *Figure 3: AWS Console showing a green "Succeeded" status for the execution test.*

---

## 🧠 Key Learnings
- **Statelessness:** Learned that Lambda does not persist data locally; for long-term memory, I would need to integrate Amazon DynamoDB.
- **Cold Starts:** Understood that the first request after idle time may have slight latency as AWS initializes the environment.
- **JSON Parsing:** Practiced extracting specific data from the `event` object in Python.