from typing import Dict, Any
from services.search_service import internet_search
from services.llm_service import generate_response


def run_agent(query: str) -> Dict[str, Any]:
    if not query or not query.strip():
        return {
            "success": False,
            "error": "Query cannot be empty"
        }
    
    try:
        search_results = internet_search(query)

        prompt = f"""
        You are an expert researcher.

        User Query:
        {query}

        Search Results:
        {search_results}

        Write a well-structured research report.
        """
        final_answer = generate_response(prompt)


        return {
            "success": True,
            "query": query,
            "report": final_answer
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }