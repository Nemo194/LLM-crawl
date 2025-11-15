# tools/llm_utils.py
import openai  # 以OpenAI API为例，可替换为其他大模型SDK
from config.base_config import LLM_API_KEY, LLM_MODEL

class LLMKeywordGenerator:
    def __init__(self):
        openai.api_key = LLM_API_KEY
        self.model = LLM_MODEL or "gpt-3.5-turbo"

    async def generate_keywords(self, original_keyword: str, prompt: str) -> list:
        """
        调用大模型生成相关关键词
        :param original_keyword: 原始关键词
        :param prompt: 提示词模板
        :return: 生成的关键词列表
        """
        try:
            response = await openai.ChatCompletion.acreate(
                model=self.model,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": f"基于关键词 '{original_keyword}' 生成相关搜索词，用英文逗号分隔"}
                ],
                temperature=0.7
            )
            generated_text = response.choices[0].message.content
            return [kw.strip() for kw in generated_text.split(",") if kw.strip()]
        except Exception as e:
            print(f"大模型调用失败: {e}")
            return [original_keyword]  # 失败时返回原始关键词