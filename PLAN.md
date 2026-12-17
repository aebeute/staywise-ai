# StayWise AI - Project Plan

## Project goal

StayWise AI is an AI-powered guest support assistant
designed to answer questions using my own property
documents, reduce repetitive guest inquiries, and
improve the guest experience.

## Technology choices

| Component | My choice | Why I chose it |
|---|---|---|
| Chat interface | Streamlit | I want a simple and user-friendly chat interface where guests can easily ask questions without technical knowledge. |
| Backend | Python | I am currently learning Python and have already used it to load my property documents and run my baseline evaluation. |
| Vector database | To be selected in January | I need a database that can retrieve relevant information from my English and Spanish property documents without confusing information between apartments. |
| AI model | Qwen3:4b through Ollama for local testing | I have successfully tested this model on my Mac without needing a paid API. I will evaluate the available model options for online deployment in January. |
| Hosting | Hugging Face Spaces | I want guests to be able to access the assistant online without installing software on their own devices. |
| Code repository | GitHub | I am already using GitHub to organize my project, track changes, and share my progress with my instructor. |

## Expected functionality

- Answer questions using actual property documents.
- Support English and Spanish guest inquiries.
- Provide apartment-specific information.
- Identify the source of each answer.
- Acknowledge when information is unavailable.
- Reduce repetitive guest communication.
- Protect private guest information and access credentials.

## Development milestones

### Checkpoint 1: Foundation

- Set up the GitHub repository.
- Prepare and load property documents.
- Create 10 evaluation questions.
- Run and evaluate the baseline model.
- Define the project plan.

### Checkpoint 2: Document-based AI assistant

- Implement document retrieval.
- Connect retrieved information to the AI model.
- Build the chat interface.
- Compare performance against the baseline.
- Deploy the assistant online.

### Checkpoint 3: Actions and automation

- Explore automated guest support workflows.
- Implement appropriate actions and escalation.
- Test reliability and improve the guest experience.