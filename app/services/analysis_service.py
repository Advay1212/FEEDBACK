import pandas as pd
import google.generativeai as genai
from typing import Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AnalysisService:
    def __init__(self):
        # Configure Google API
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    def analyze_feedback_csv(self, csv_file_path: str) -> Dict[str, Any]:
        """Analyze feedback CSV using Gemini Flash API"""
        # Read CSV file
        df = pd.read_csv(csv_file_path)
        csv_content = df.to_string()
        
        # Create prompt for analysis
        prompt = f"""
        Analyze this feedback data and provide user-friendly insights:
        
        {csv_content}
        
        Please provide a clear, easy-to-read analysis with:
        1. Overall sentiment summary (use simple language)
        2. Main themes customers mention
        3. Top issues to fix
        4. Simple recommendations
        5. Rating breakdown
        
        Use bullet points, short paragraphs, and clear headings. Make it readable for business users.
        """
        
        # Generate analysis using Gemini
        response = self.model.generate_content(prompt)
        
        return {
            "analysis": response.text,
            "total_records": len(df),
            "columns": list(df.columns)
        }