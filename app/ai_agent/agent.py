from openai import OpenAI
import os

class AIAgent:
    def __init__(self, api_key: str):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            default_headers={
                "HTTP-Referer": "http://localhost:8501",
                "X-Title": "Voice2SQL App",
            }
        )

    def generate_sql(self, question: str, schema: str, db_type: str, model: str = "meta-llama/llama-3.3-70b-instruct:free") -> str:
        prompt = f"""
        You are an expert SQL Data Analyst.
        Target Database: {db_type}
        
        Schema:
        {schema}
        
        User Question: "{question}"
        
        Return ONLY the raw SQL query without markdown formatting (```sql) or explanations.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "system", "content": prompt}]
            )
            
            sql = response.choices[0].message.content
            # تنظيف الرد
            return sql.replace("```sql", "").replace("```", "").strip()
            
        except Exception as e:
            return f"AI Error: {str(e)}"