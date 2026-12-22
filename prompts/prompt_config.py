from pathlib import Path
import yaml
from configs.config import (PROMPT_PROVIDER,
PROMPT_NAME,
PROMPT_VERSION)


def load_prompt(provider: str,prompt_name: str ,version: str ):
    """
    purpose : to load prompts 
    args: provider , prompt name , version
    """

    prompt_path = Path(__file__).parent/provider/prompt_name/version

    if not prompt_path.exists():
        raise FileNotFoundError(f"prompt file is not present at this location: {prompt_path}")

    with open(prompt_path,"r",encoding="utf-8") as file:
        prompt_data = yaml.safe_load(file)

    return prompt_data["prompt"]






# print(load_prompt(PROMPT_PROVIDER,PROMPT_NAME,PROMPT_VERSION))