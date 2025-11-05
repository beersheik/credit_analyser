"""
Credit Worthiness Analysis System
Analyzes counterparty creditworthiness using quantitative and qualitative factors
"""

import pandas as pd
import numpy as np
import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')

class CreditAnalyzer:
    """
    Comprehensive credit analysis system that evaluates counterparty creditworthiness
    using both quantitative metrics and qualitative assessments
    """
    
    def __init__(self):
        self.quantitative_weights = {
            'debt_to_equity': 0.20,
            'current_ratio': 0.15,
            'roa': 0.15,
            'roe': 0.15,
            'interest_coverage': 0.15,
            'quick_ratio': 0.10,
            'cash_ratio': 0.10
        }
        
        self.qualitative_weights = {
            'management_quality': 0.25,
            'industry_outlook': 0.20,
            'market_position': 0.20,
            'business_model': 0.15,
            'regulatory_environment': 0.10,
            'esg_factors': 0.10
        }
    
    def fetch_financial_data(self, company_ticker: str) -> Dict:
        """
        Simulate fetching financial data from external APIs
        In production, integrate with real financial data providers like:
        - Alpha Vantage, Yahoo Finance, Bloomberg API, etc.
        """
        # Simulated financial data - replace with actual API calls
        simulated_data = {
            'ticker': company_ticker,
            'total_debt': np.random.uniform(50000000, 500000000),
            'total_equity': np.random.uniform(100000000, 800000000),
            'current_assets': np.random.uniform(80000000, 400000000),
            'current_liabilities': np.random.uniform(40000000, 200000000),
            'cash_and_equivalents': np.random.uniform(20000000, 150000000),
            'net_income': np.random.uniform(5000000, 100000000),
            'total_assets': np.random.uniform(200000000, 1000000000),
            'ebit': np.random.uniform(15000000, 150000000),
            'interest_expense': np.random.uniform(2000000, 20000000),
            'revenue': np.random.uniform(100000000, 1000000000),
            'market_cap': np.random.uniform(500000000, 5000000000)
        }
        
        return simulated_data
    
    def calculate_quantitative_metrics(self, financial_data: Dict) -> Dict:
        """
        Calculate key quantitative financial ratios for credit analysis
        """
        metrics = {}
        
        # Leverage ratios
        metrics['debt_to_equity'] = financial_data['total_debt'] / financial_data['total_equity']
        
        # Liquidity ratios
        metrics['current_ratio'] = financial_data['current_assets'] / financial_data['current_liabilities']
        metrics['quick_ratio'] = (financial_data['current_assets'] - financial_data['current_assets']*0.3) / financial_data['current_liabilities']
        metrics['cash_ratio'] = financial_data['cash_and_equivalents'] / financial_data['current_liabilities']
        
        # Profitability ratios
        metrics['roa'] = financial_data['net_income'] / financial_data['total_assets']
        metrics['roe'] = financial_data['net_income'] / financial_data['total_equity']
        
        # Coverage ratios
        metrics['interest_coverage'] = financial_data['ebit'] / financial_data['interest_expense']
        
        return metrics
    
    def score_quantitative_metrics(self, metrics: Dict) -> Dict:
        """
        Score quantitative metrics on a scale of 1-10 (10 being best)
        """
        scores = {}
        
        # Debt-to-Equity (lower is better)
        if metrics['debt_to_equity'] <= 0.3:
            scores['debt_to_equity'] = 10
        elif metrics['debt_to_equity'] <= 0.5:
            scores['debt_to_equity'] = 8
        elif metrics['debt_to_equity'] <= 1.0:
            scores['debt_to_equity'] = 6
        elif metrics['debt_to_equity'] <= 2.0:
            scores['debt_to_equity'] = 4
        else:
            scores['debt_to_equity'] = 2
        
        # Current Ratio (higher is better, but not too high)
        if 1.5 <= metrics['current_ratio'] <= 3.0:
            scores['current_ratio'] = 10
        elif 1.2 <= metrics['current_ratio'] < 1.5 or 3.0 < metrics['current_ratio'] <= 4.0:
            scores['current_ratio'] = 8
        elif 1.0 <= metrics['current_ratio'] < 1.2 or metrics['current_ratio'] > 4.0:
            scores['current_ratio'] = 6
        else:
            scores['current_ratio'] = 3
        
        # ROA (higher is better)
        if metrics['roa'] >= 0.15:
            scores['roa'] = 10
        elif metrics['roa'] >= 0.10:
            scores['roa'] = 8
        elif metrics['roa'] >= 0.05:
            scores['roa'] = 6
        elif metrics['roa'] >= 0.02:
            scores['roa'] = 4
        else:
            scores['roa'] = 2
        
        # ROE (higher is better)
        if metrics['roe'] >= 0.20:
            scores['roe'] = 10
        elif metrics['roe'] >= 0.15:
            scores['roe'] = 8
        elif metrics['roe'] >= 0.10:
            scores['roe'] = 6
        elif metrics['roe'] >= 0.05:
            scores['roe'] = 4
        else:
            scores['roe'] = 2
        
        # Interest Coverage (higher is better)
        if metrics['interest_coverage'] >= 10:
            scores['interest_coverage'] = 10
        elif metrics['interest_coverage'] >= 5:
            scores['interest_coverage'] = 8
        elif metrics['interest_coverage'] >= 2.5:
            scores['interest_coverage'] = 6
        elif metrics['interest_coverage'] >= 1.5:
            scores['interest_coverage'] = 4
        else:
            scores['interest_coverage'] = 2
        
        # Quick Ratio
        if metrics['quick_ratio'] >= 1.0:
            scores['quick_ratio'] = 10
        elif metrics['quick_ratio'] >= 0.8:
            scores['quick_ratio'] = 8
        elif metrics['quick_ratio'] >= 0.5:
            scores['quick_ratio'] = 6
        else:
            scores['quick_ratio'] = 4
        
        # Cash Ratio
        if metrics['cash_ratio'] >= 0.3:
            scores['cash_ratio'] = 10
        elif metrics['cash_ratio'] >= 0.2:
            scores['cash_ratio'] = 8
        elif metrics['cash_ratio'] >= 0.1:
            scores['cash_ratio'] = 6
        else:
            scores['cash_ratio'] = 4
        
        return scores
    
    def assess_qualitative_factors(self, company_ticker: str) -> Dict:
        """
        Assess qualitative factors - in production, this would integrate with:
        - News sentiment analysis APIs
        - ESG rating services
        - Industry research databases
        - Management assessment tools
        """
        # Simulated qualitative assessment
        qualitative_scores = {
            'management_quality': np.random.randint(4, 10),
            'industry_outlook': np.random.randint(3, 9),
            'market_position': np.random.randint(4, 9),
            'business_model': np.random.randint(5, 10),
            'regulatory_environment': np.random.randint(3, 8),
            'esg_factors': np.random.randint(4, 9)
        }
        
        return qualitative_scores
    
    def fetch_external_ratings(self, company_ticker: str) -> Dict:
        """
        Fetch external credit ratings from agencies like S&P, Moody's, Fitch
        In production, integrate with rating agency APIs
        """
        # Simulated ratings
        ratings = {
            'sp_rating': np.random.choice(['AAA', 'AA+', 'AA', 'AA-', 'A+', 'A', 'A-', 'BBB+', 'BBB', 'BBB-', 'BB+', 'BB', 'BB-']),
            'moodys_rating': np.random.choice(['Aaa', 'Aa1', 'Aa2', 'Aa3', 'A1', 'A2', 'A3', 'Baa1', 'Baa2', 'Baa3', 'Ba1', 'Ba2', 'Ba3']),
            'fitch_rating': np.random.choice(['AAA', 'AA+', 'AA', 'AA-', 'A+', 'A', 'A-', 'BBB+', 'BBB', 'BBB-', 'BB+', 'BB', 'BB-'])
        }
        
        return ratings
    
    def get_market_indicators(self, company_ticker: str) -> Dict:
        """
        Fetch market-based credit indicators
        - CDS spreads
        - Bond yields
        - Stock volatility
        """
        # Simulated market indicators
        indicators = {
            'cds_spread_5y': np.random.uniform(50, 500),  # basis points
            'bond_yield': np.random.uniform(2.0, 8.0),    # percentage
            'stock_volatility': np.random.uniform(15, 60), # percentage
            'beta': np.random.uniform(0.5, 2.0)
        }
        
        return indicators
    
    def calculate_composite_score(self, quant_scores: Dict, qual_scores: Dict) -> Dict:
        """
        Calculate weighted composite credit score
        """
        # Calculate weighted quantitative score
        quant_score = sum(score * self.quantitative_weights[metric] 
                         for metric, score in quant_scores.items())
        
        # Calculate weighted qualitative score
        qual_score = sum(score * self.qualitative_weights[factor] 
                        for factor, score in qual_scores.items())
        
        # Overall composite score (60% quantitative, 40% qualitative)
        composite_score = (quant_score * 0.6) + (qual_score * 0.4)
        
        return {
            'quantitative_score': quant_score,
            'qualitative_score': qual_score,
            'composite_score': composite_score
        }
    
    def determine_credit_rating(self, composite_score: float) -> str:
        """
        Convert composite score to credit rating
        """
        if composite_score >= 9.0:
            return 'AAA'
        elif composite_score >= 8.5:
            return 'AA+'
        elif composite_score >= 8.0:
            return 'AA'
        elif composite_score >= 7.5:
            return 'AA-'
        elif composite_score >= 7.0:
            return 'A+'
        elif composite_score >= 6.5:
            return 'A'
        elif composite_score >= 6.0:
            return 'A-'
        elif composite_score >= 5.5:
            return 'BBB+'
        elif composite_score >= 5.0:
            return 'BBB'
        elif composite_score >= 4.5:
            return 'BBB-'
        elif composite_score >= 4.0:
            return 'BB+'
        elif composite_score >= 3.5:
            return 'BB'
        elif composite_score >= 3.0:
            return 'BB-'
        else:
            return 'B+'
    
    def calculate_probability_of_default(self, composite_score: float) -> float:
        """
        Estimate probability of default based on composite score
        """
        # Simple mapping - in practice, use more sophisticated models
        if composite_score >= 9.0:
            return 0.01
        elif composite_score >= 8.0:
            return 0.05
        elif composite_score >= 7.0:
            return 0.15
        elif composite_score >= 6.0:
            return 0.50
        elif composite_score >= 5.0:
            return 1.50
        elif composite_score >= 4.0:
            return 4.00
        else:
            return 10.00
    
    def analyze_counterparty(self, company_ticker: str) -> Dict:
        """
        Comprehensive counterparty credit analysis
        """
        print(f"Analyzing creditworthiness for {company_ticker}...")
        
        # Fetch financial data
        financial_data = self.fetch_financial_data(company_ticker)
        
        # Calculate quantitative metrics
        quant_metrics = self.calculate_quantitative_metrics(financial_data)
        quant_scores = self.score_quantitative_metrics(quant_metrics)
        
        # Assess qualitative factors
        qual_scores = self.assess_qualitative_factors(company_ticker)
        
        # Fetch external data
        external_ratings = self.fetch_external_ratings(company_ticker)
        market_indicators = self.get_market_indicators(company_ticker)
        
        # Calculate composite score
        composite_results = self.calculate_composite_score(quant_scores, qual_scores)
        
        # Determine final rating and PD
        internal_rating = self.determine_credit_rating(composite_results['composite_score'])
        probability_of_default = self.calculate_probability_of_default(composite_results['composite_score'])
        
        # Compile comprehensive results
        analysis_results = {
            'company_ticker': company_ticker,
            'analysis_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'financial_data': financial_data,
            'quantitative_metrics': quant_metrics,
            'quantitative_scores': quant_scores,
            'qualitative_scores': qual_scores,
            'external_ratings': external_ratings,
            'market_indicators': market_indicators,
            'composite_results': composite_results,
            'internal_rating': internal_rating,
            'probability_of_default_pct': probability_of_default,
            'recommendation': self.get_recommendation(composite_results['composite_score'])
        }
        
        return analysis_results
    
    def get_recommendation(self, composite_score: float) -> str:
        """
        Provide investment/lending recommendation based on score
        """
        if composite_score >= 7.0:
            return "APPROVE - Low risk counterparty"
        elif composite_score >= 5.5:
            return "APPROVE WITH CONDITIONS - Medium risk, monitor closely"
        elif composite_score >= 4.0:
            return "CONDITIONAL - High risk, require additional collateral/guarantees"
        else:
            return "DECLINE - Very high risk, not recommended"
    
    def generate_report(self, analysis_results: Dict) -> str:
        """
        Generate a comprehensive credit analysis report
        """
        report = f"""
CREDIT ANALYSIS REPORT
{'='*50}

Company: {analysis_results['company_ticker']}
Analysis Date: {analysis_results['analysis_date']}
Internal Rating: {analysis_results['internal_rating']}
Probability of Default: {analysis_results['probability_of_default_pct']:.2f}%

RECOMMENDATION: {analysis_results['recommendation']}

QUANTITATIVE ANALYSIS
{'='*30}
Composite Quantitative Score: {analysis_results['composite_results']['quantitative_score']:.2f}/10

Key Financial Ratios:
- Debt-to-Equity: {analysis_results['quantitative_metrics']['debt_to_equity']:.2f} (Score: {analysis_results['quantitative_scores']['debt_to_equity']})
- Current Ratio: {analysis_results['quantitative_metrics']['current_ratio']:.2f} (Score: {analysis_results['quantitative_scores']['current_ratio']})
- ROA: {analysis_results['quantitative_metrics']['roa']:.2%} (Score: {analysis_results['quantitative_scores']['roa']})
- ROE: {analysis_results['quantitative_metrics']['roe']:.2%} (Score: {analysis_results['quantitative_scores']['roe']})
- Interest Coverage: {analysis_results['quantitative_metrics']['interest_coverage']:.2f} (Score: {analysis_results['quantitative_scores']['interest_coverage']})

QUALITATIVE ANALYSIS
{'='*30}
Composite Qualitative Score: {analysis_results['composite_results']['qualitative_score']:.2f}/10

Qualitative Factors:
- Management Quality: {analysis_results['qualitative_scores']['management_quality']}/10
- Industry Outlook: {analysis_results['qualitative_scores']['industry_outlook']}/10
- Market Position: {analysis_results['qualitative_scores']['market_position']}/10
- Business Model: {analysis_results['qualitative_scores']['business_model']}/10
- Regulatory Environment: {analysis_results['qualitative_scores']['regulatory_environment']}/10
- ESG Factors: {analysis_results['qualitative_scores']['esg_factors']}/10

EXTERNAL RATINGS
{'='*20}
S&P Rating: {analysis_results['external_ratings']['sp_rating']}
Moody's Rating: {analysis_results['external_ratings']['moodys_rating']}
Fitch Rating: {analysis_results['external_ratings']['fitch_rating']}

MARKET INDICATORS
{'='*20}
5Y CDS Spread: {analysis_results['market_indicators']['cds_spread_5y']:.0f} bps
Bond Yield: {analysis_results['market_indicators']['bond_yield']:.2f}%
Stock Volatility: {analysis_results['market_indicators']['stock_volatility']:.1f}%
Beta: {analysis_results['market_indicators']['beta']:.2f}

OVERALL ASSESSMENT
{'='*25}
Composite Score: {analysis_results['composite_results']['composite_score']:.2f}/10
Internal Rating: {analysis_results['internal_rating']}
Probability of Default: {analysis_results['probability_of_default_pct']:.2f}%

{analysis_results['recommendation']}
"""
        return report


def main():
    """
    Example usage of the Credit Analyzer
    """
    # Initialize the credit analyzer
    analyzer = CreditAnalyzer()
    
    # List of companies to analyze
    companies = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'JPM']
    
    print("COUNTERPARTY CREDIT ANALYSIS SYSTEM")
    print("="*50)
    
    # Analyze each company
    all_results = []
    for company in companies:
        print(f"\nAnalyzing {company}...")
        results = analyzer.analyze_counterparty(company)
        all_results.append(results)
        
        # Generate and print report
        report = analyzer.generate_report(results)
        print(report)
        print("\n" + "="*80 + "\n")
    
    # Create summary comparison
    summary_df = pd.DataFrame([
        {
            'Company': result['company_ticker'],
            'Internal Rating': result['internal_rating'],
            'Composite Score': result['composite_results']['composite_score'],
            'PD (%)': result['probability_of_default_pct'],
            'Recommendation': result['recommendation']
        }
        for result in all_results
    ])
    
    print("SUMMARY COMPARISON")
    print("="*50)
    print(summary_df.to_string(index=False))
    
    # Save results to CSV
    summary_df.to_csv('credit_analysis_summary.csv', index=False)
    print(f"\nResults saved to credit_analysis_summary.csv")

if __name__ == "__main__":
    main()
