import pandas as pd
import google.generativeai as genai
from typing import Dict, Any
import os
from dotenv import load_dotenv
<<<<<<< HEAD
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re
=======
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba

# Load environment variables
load_dotenv()

class AnalysisService:
    def __init__(self):
        # Configure Google API
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    def analyze_feedback_csv(self, csv_file_path: str) -> Dict[str, Any]:
<<<<<<< HEAD
        """Analyze feedback CSV with graphs, tables and clean formatting"""
        # Read CSV file
        df = pd.read_csv(csv_file_path)
        
        # Generate basic statistics
        stats = self._generate_statistics(df)
        
        # Create visualizations
        charts = self._create_visualizations(df)
        
        # Get AI analysis with clean formatting
        ai_analysis = self._get_ai_analysis(df)
        
        return {
            "analysis": ai_analysis,
            "statistics": stats,
            "charts": charts,
            "total_records": len(df),
            "columns": list(df.columns)
        }
    
    def _generate_statistics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Generate basic statistics from the data"""
        stats = {
            "total_records": len(df),
            "columns": list(df.columns)
        }
        
        # If there's a rating column
        rating_cols = [col for col in df.columns if 'rating' in col.lower() or 'score' in col.lower()]
        if rating_cols:
            rating_col = rating_cols[0]
            stats["average_rating"] = df[rating_col].mean()
            stats["rating_distribution"] = df[rating_col].value_counts().to_dict()
        
        return stats
    
    def _create_visualizations(self, df: pd.DataFrame) -> Dict[str, str]:
        """Create meaningful business-focused visualizations with insights"""
        charts = {}
        insights = {}
        
        # 1. Customer Satisfaction Analysis (Rating/Score columns)
        rating_cols = [col for col in df.columns if any(word in col.lower() for word in ['rating', 'score', 'satisfaction', 'stars'])]
        if rating_cols:
            rating_col = rating_cols[0]
            rating_counts = df[rating_col].value_counts().sort_index()
            avg_rating = df[rating_col].mean()
            
            # Satisfaction Distribution Bar Chart
            fig = px.bar(x=rating_counts.index, y=rating_counts.values,
                        title=f"Customer Satisfaction Distribution (Avg: {avg_rating:.1f})",
                        labels={'x': 'Rating', 'y': 'Number of Customers'},
                        color=rating_counts.index,
                        color_continuous_scale='Blues')
            fig.update_layout(height=400, showlegend=False)
            charts["satisfaction_analysis"] = fig.to_html(full_html=False, include_plotlyjs='cdn')
            
            # Satisfaction Categories Pie Chart
            low_ratings = rating_counts[rating_counts.index <= 2].sum()
            medium_ratings = rating_counts[(rating_counts.index > 2) & (rating_counts.index <= 3)].sum()
            high_ratings = rating_counts[rating_counts.index > 3].sum()
            
            fig_pie = px.pie(values=[low_ratings, medium_ratings, high_ratings],
                           names=['Unsatisfied (1-2)', 'Neutral (3)', 'Satisfied (4-5)'],
                           title="Customer Satisfaction Categories",
                           color_discrete_sequence=['#E74C3C', '#F39C12', '#27AE60'])
            fig_pie.update_layout(height=400)
            charts["satisfaction_categories"] = fig_pie.to_html(full_html=False, include_plotlyjs='cdn')
        
        # 2. Feedback Volume Trends (if timestamp exists)
        time_cols = [col for col in df.columns if any(word in col.lower() for word in ['date', 'time', 'created', 'submitted'])]
        if time_cols:
            time_col = time_cols[0]
            try:
                df[time_col] = pd.to_datetime(df[time_col])
                daily_counts = df.groupby(df[time_col].dt.date).size()
                
                fig_trend = px.line(x=daily_counts.index, y=daily_counts.values,
                                   title="Feedback Volume Over Time",
                                   labels={'x': 'Date', 'y': 'Number of Feedback'})
                fig_trend.update_traces(line_color='#2E86AB', line_width=3)
                fig_trend.update_layout(height=400)
                charts["feedback_trends"] = fig_trend.to_html(full_html=False, include_plotlyjs='cdn')
                
                # If ratings exist, show satisfaction trend
                if rating_cols:
                    daily_avg_rating = df.groupby(df[time_col].dt.date)[rating_col].mean()
                    fig_sat_trend = px.line(x=daily_avg_rating.index, y=daily_avg_rating.values,
                                           title="Customer Satisfaction Trend",
                                           labels={'x': 'Date', 'y': 'Average Rating'})
                    fig_sat_trend.update_traces(line_color='#e74c3c', line_width=3)
                    fig_sat_trend.update_layout(height=400)
                    charts["satisfaction_trend"] = fig_sat_trend.to_html(full_html=False, include_plotlyjs='cdn')
            except:
                pass
        
        # 3. Issue Categories Analysis (text analysis)
        text_cols = [col for col in df.columns if any(word in col.lower() for word in ['message', 'comment', 'feedback', 'issue', 'category'])]
        if text_cols:
            # Analyze most common categories/issues
            for col in text_cols[:1]:  # Focus on main text column
                if df[col].dtype == 'object':
                    # If it's categorical data
                    if len(df[col].unique()) <= 15:
                        value_counts = df[col].value_counts().head(10)
                        fig_issues = px.bar(y=value_counts.index, x=value_counts.values,
                                           orientation='h',
                                           title="Top Issues/Categories",
                                           labels={'x': 'Frequency', 'y': 'Issue Type'},
                                           color=value_counts.values,
                                           color_continuous_scale='Viridis')
                        fig_issues.update_layout(height=max(400, len(value_counts) * 40))
                        charts["issue_categories"] = fig_issues.to_html(full_html=False, include_plotlyjs='cdn')
        
        # 4. Response Quality Analysis (if response length or sentiment data exists)
        response_cols = [col for col in df.columns if any(word in col.lower() for word in ['length', 'words', 'sentiment'])]
        if response_cols:
            for col in response_cols:
                if df[col].dtype in ['int64', 'float64']:
                    fig_quality = px.histogram(df, x=col,
                                              title=f"Distribution of {col.title()}",
                                              labels={'x': col.title(), 'y': 'Count'})
                    fig_quality.update_layout(height=400)
                    charts[f"quality_{col}"] = fig_quality.to_html(full_html=False, include_plotlyjs='cdn')
        
        # 5. Customer Segment Analysis (if customer data exists)
        customer_cols = [col for col in df.columns if any(word in col.lower() for word in ['customer', 'user', 'segment', 'type'])]
        if customer_cols and rating_cols:
            for col in customer_cols:
                if len(df[col].unique()) <= 10:
                    segment_ratings = df.groupby(col)[rating_col].mean().sort_values(ascending=False)
                    fig_segment = px.bar(x=segment_ratings.index, y=segment_ratings.values,
                                        title=f"Average Satisfaction by {col.title()}",
                                        labels={'x': col.title(), 'y': 'Average Rating'},
                                        color=segment_ratings.values,
                                        color_continuous_scale='RdYlGn')
                    fig_segment.update_layout(height=400)
                    charts[f"segment_{col}"] = fig_segment.to_html(full_html=False, include_plotlyjs='cdn')
        
        return charts
    
    def _get_ai_analysis(self, df: pd.DataFrame) -> str:
        """Get AI analysis with meaningful conclusions based on data patterns"""
        # Generate data insights for AI context
        insights = self._generate_data_insights(df)
        csv_sample = df.head(10).to_string()
        
        prompt = f"""
        You are analyzing customer feedback data. Based on the data patterns and visualizations created, provide business insights.
        
        Data Summary:
        - Total Records: {len(df)}
        - Columns: {list(df.columns)}
        
        Key Data Insights:
        {insights}
        
        Sample Data:
        {csv_sample}
        
        Provide analysis in clean HTML format with:
        - <h3> for main sections
        - <p> for explanations
        - <ul><li> for key points
        - NO asterisks or markdown symbols
        
        Focus on:
        1. Customer Satisfaction Analysis (what the ratings tell us)
        2. Trend Analysis (patterns over time if applicable)
        3. Key Issues Identification (main problems customers face)
        4. Business Impact Assessment (what this means for the business)
        5. Actionable Recommendations (specific steps to improve)
        
        Make conclusions that directly relate to the charts and graphs generated.
        """
        
        response = self.model.generate_content(prompt)
        
        # Clean up formatting
        clean_text = response.text
        clean_text = re.sub(r'\*+', '', clean_text)
        clean_text = re.sub(r'#+\s*', '<h3>', clean_text)
        
        return clean_text
    
    def _generate_data_insights(self, df: pd.DataFrame) -> str:
        """Generate key insights from the data for AI context"""
        insights = []
        
        # Rating analysis
        rating_cols = [col for col in df.columns if any(word in col.lower() for word in ['rating', 'score', 'satisfaction'])]
        if rating_cols:
            rating_col = rating_cols[0]
            avg_rating = df[rating_col].mean()
            low_ratings = (df[rating_col] <= 2).sum()
            high_ratings = (df[rating_col] >= 4).sum()
            insights.append(f"Average rating: {avg_rating:.1f}, Low ratings (1-2): {low_ratings}, High ratings (4-5): {high_ratings}")
        
        # Time trends
        time_cols = [col for col in df.columns if any(word in col.lower() for word in ['date', 'time'])]
        if time_cols:
            try:
                time_col = time_cols[0]
                df[time_col] = pd.to_datetime(df[time_col])
                date_range = f"{df[time_col].min().date()} to {df[time_col].max().date()}"
                insights.append(f"Data spans from {date_range}")
            except:
                pass
        
        # Category analysis
        text_cols = df.select_dtypes(include=['object']).columns
        for col in text_cols:
            if len(df[col].unique()) <= 10:
                top_category = df[col].value_counts().index[0]
                count = df[col].value_counts().iloc[0]
                insights.append(f"Most common {col}: {top_category} ({count} occurrences)")
        
        return "; ".join(insights)
=======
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
>>>>>>> ebff1e4dad52c1b33c26c6481f14942948ada5ba
