5 essential Ollama commands
#	Command	Purpose
1	ollama serve	Starts the Ollama server manually.
2	ollama list	Lists all locally downloaded models.
3	ollama pull qwen2.5:3b	Downloads a model.
4	ollama run qwen2.5:3b	Starts an interactive chat with a model.
5	ollama ps	Shows currently loaded/running models.

Other useful commands
Command	Purpose
ollama show qwen2.5:3b	Displays model information.
ollama stop qwen2.5:3b	Unloads a running model.
ollama rm qwen2.5:3b	Deletes a downloaded model.
ollama --version	Displays the installed Ollama version.

Invoke-RestMethod http://127.0.0.1:11434