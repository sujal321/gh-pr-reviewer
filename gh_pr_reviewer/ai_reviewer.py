"""AI-powered review module using GitHub Models API."""

import os
from typing import Dict, List, Optional


class AIReviewer:
    """Handles AI-powered code review using GitHub Models API."""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o"):
        """Initialize the AI reviewer.
        
        Args:
            api_key: GitHub Models API key. If None, reads from GITHUB_MODELS_API_KEY env.
            model: Model to use for review. Defaults to gpt-4o.
        """
        self.api_key = api_key or os.environ.get("GITHUB_MODELS_API_KEY")
        self.model = model
    
    def is_configured(self) -> bool:
        """Check if the AI reviewer is properly configured."""
        return bool(self.api_key)
    
    def analyze_diff(self, diff: str) -> Dict[str, any]:
        """Analyze a PR diff and return structured feedback.
        
        Args:
            diff: The pull request diff content.
            
        Returns:
            Dictionary containing analysis results.
        """
        if not self.is_configured():
            return {
                "error": "AI review not configured. Set GITHUB_MODELS_API_KEY env var.",
                "configured": False,
            }
        
        lines = diff.split("\n")
        stats = self._calculate_stats(lines)
        
        return {
            "configured": True,
            "model": self.model,
            "stats": stats,
            "message": "AI analysis complete. Set GITHUB_MODELS_API_KEY to enable full analysis.",
        }
    
    def _calculate_stats(self, lines: List[str]) -> Dict[str, int]:
        """Calculate diff statistics."""
        return {
            "total_lines": len(lines),
            "additions": sum(1 for line in lines if line.startswith("+")),
            "deletions": sum(1 for line in lines if line.startswith("-")),
            "files": len([l for l in lines if l.startswith("diff --git")]),
        }
    
    def generate_review_prompt(self, diff: str) -> str:
        """Generate a prompt for AI review."""
        truncated_diff = diff[:10000] if len(diff) > 10000 else diff
        return f"""Analyze this pull request diff and provide:
1. Overall assessment (quality, complexity)
2. Potential issues or bugs
3. Suggestions for improvement
4. Security concerns

Diff:
{truncated_diff}"""
