from openai import OpenAI
import json
from ..utils.logger import get_logger

logger = get_logger(__name__)

class GemmaClient:
    def __init__(self, base_url: str, model_name: str):
        self.client = OpenAI(
            base_url=base_url,
            api_key="not-needed" # local model doesn't need an actual key
        )
        self.model_name = model_name

    def generate(self, system_prompt: str, user_prompt: str) -> dict:
        """
        Calls the Gemma model and forces JSON output.
        Returns the parsed JSON dictionary.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                # If supported by the local server, force JSON format
                # response_format={"type": "json_object"}, 
                temperature=0.1,
                max_tokens=2048
            )
            
            content = response.choices[0].message.content
            
            # Clean potential markdown JSON wrapping
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
                
            return json.loads(content.strip())
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to decode JSON from model response: {e}")
            logger.debug(f"Raw content: {content}")
            return {
                "summary": "Error: Could not parse response.",
                "prediction_explanation": "",
                "medical_evidence": "",
                "recommendations": [],
                "confidence": "Low",
                "sources": []
            }
        except Exception as e:
            logger.error(f"LLM generation failed: {e}")
            raise
