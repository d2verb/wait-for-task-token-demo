# wait-for-task-token-demo

Small AWS SAM sample demonstrating the Step Functions wait-for-task-token
pattern. A `Question` Lambda emits the token and pauses the state machine until
an external client calls an HTTP callback Lambda that issues `SendTaskSuccess`.

![statemachine](./statemachine.png)

## How to Test

```sh
# Deploy the stack and record CallbackApiEndpoint from the outputs
sam build
sam deploy --guided

# In the Step Functions console, start the state machine with empty input
# Copy the task token from the Question state output and url encode it

# Resume the execution via the callback API
curl "$CallbackApiEndpoint/callback?token=<URL_ENCODED_TASK_TOKEN>&answer=42"

# Execution succeeds when the answer is 42; any other value ends in Failed
```

## Flow

```mermaid
flowchart TB
    A[Question Lambda] -->|returns task token| B[Wait state]
    B -->|User calls /callback with token & answer| C[Callback Lambda]
    C -->|SendTaskSuccess| D[Check Answer choice]
    D -->|answer == 42| E[Succeeded]
    D -->|otherwise| F[Failed]
```
