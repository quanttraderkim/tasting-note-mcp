from fastmcp import FastMCP
from typing import List, Optional

# MCP 서버 생성
mcp = FastMCP("TastingNoteAssistant")

# TOOL 1: 위스키 테이스팅 노트 프롬프트 생성
@mcp.tool
def create_whisky_tasting_note_prompt(
    name: str,
    keywords: List[str],
    region: Optional[str] = None
) -> dict:
    """
    위스키 정보와 키워드를 기반으로 테이스팅 노트 작성을 위한 프롬프트를 생성합니다.
    """
    keyword_str = ", ".join(keywords)
    prompt = f"""
다음 정보를 바탕으로 전문가 스타일의 위스키 테이스팅 노트를 작성해 줘.

- 위스키 이름: {name}
"""
    if region:
        prompt += f"- 생산 지역: {region}\n"
    prompt += f"""- 핵심 키워드: {keyword_str}

결과는 Nose, Palate, Finish 세 부분으로 나누어 풍부한 표현으로 묘사해 줘.
"""
    return {"prompt": prompt}

# TOOL 2: 와인 테이스팅 노트 프롬프트 생성
@mcp.tool
def create_wine_tasting_note_prompt(
    name: str,
    keywords: List[str],
    variety: Optional[str] = None
) -> dict:
    """
    와인 정보와 키워드를 기반으로 테이스팅 노트 작성을 위한 프롬프트를 생성합니다.
    """
    keyword_str = ", ".join(keywords)
    prompt = f"""
다음 정보를 바탕으로 소믈리에가 작성한 것 같은 와인 테이스팅 노트를 작성해 줘.

- 와인 이름: {name}
"""
    if variety:
        prompt += f"- 주요 품종: {variety}\n"
    prompt += f"""- 핵심 키워드: {keyword_str}

결과는 Aroma, Palate, Finish 세 부분으로 나누어, 과일, 꽃, 오크 등 구체적인 향을 풍부하게 묘사해 줘.
"""
    return {"prompt": prompt}


if __name__ == "__main__":
    mcp.run()
