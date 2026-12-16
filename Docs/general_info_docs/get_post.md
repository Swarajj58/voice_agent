1. What is the difference between GET and POST?
Think of an API as a restaurant.
- GET: You ask the restaurant to show you its menu.
- POST: You place an order with the restaurant.
In HTTP, they have different purposes.



| HTTP method | Purpose | Example |
|---|---|---|
| GET | Retrieve information | Get available Ollama models |
| POST | Send data or request an operation | Send a prompt to an LLM |


# Only for ollama

2. Difference between /api/tags and /api/generate
These are two different API endpoints.

| Endpoint | Purpose |
|---|---|
| `/api/tags` | Retrieves information about locally available models |
| `/api/generate` | Generates a response using a selected model |


1. General API concepts
Different services expose different endpoints.

For example:
Service	Endpoint	Purpose
Ollama	/api/tags	List local models
Ollama	/api/generate	Generate text
OpenAI	/v1/chat/completions	Generate chat responses
GitHub	/user	Retrieve authenticated user information
Weather API	/current	Retrieve current weather


These are examples; each service defines its own API structure.
2. What is common across APIs?
The HTTP methods:
- GET – Retrieve information.
- POST – Send data or request an operation.
- PUT – Replace an existing resource.
- PATCH – Update part of an existing resource.
- DELETE – Delete a resource.
These are standard HTTP methods, not Ollama-specific.
3. Remember this distinction
There are three separate concepts:
Concept	Example	Defined by
HTTP method	POST	HTTP standard
API endpoint	/api/generate	API provider
Request payload	"{""model"": ""qwen2.5:3b""}"	API provider


For your AI assistant: Once you understand these three concepts, connecting Python to other LLM providers becomes much easier. You'll mainly need to learn each provider's API documentation and request format.