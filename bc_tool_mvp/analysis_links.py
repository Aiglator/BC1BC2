"""
Utilitaires pour les rÇ¸sumÇ¸s croises PESTEL <-> SWOT et structures JSON
"""
from typing import Dict, Any, List, Optional
from db import execute_query, execute_update, row_to_dict


PESTEL_ORDER = ['Politique', 'Ç%conomique', 'Social', 'Technologique', 'Environnemental', 'LÇ¸gal']
SWOT_ORDER = ['Forces', 'Faiblesses', 'OpportunitÇ¸s', 'Menaces']


def get_analysis_links(project_id: int) -> Dict[str, Any]:
    """Retourne les rÇ¸sumÇ¸s croises pour un projet"""
    result = execute_query("SELECT * FROM analysis_links WHERE project_id = ?", (project_id,))
    return row_to_dict(result[0]) if result else {}


def save_analysis_links(
    project_id: int,
    pestel_resume: Optional[str] = None,
    swot_resume: Optional[str] = None,
    pestel_to_swot: Optional[str] = None,
    swot_to_pestel: Optional[str] = None
) -> None:
    """InsÇùre ou met Çÿ jour les rÇ¸sumÇ¸s croises"""
    existing = get_analysis_links(project_id)

    if existing:
        execute_update(
            """UPDATE analysis_links
               SET pestel_resume = ?, swot_resume = ?, pestel_to_swot = ?, swot_to_pestel = ?,
                   updated_at = CURRENT_TIMESTAMP
               WHERE project_id = ?""",
            (
                pestel_resume if pestel_resume is not None else existing.get('pestel_resume'),
                swot_resume if swot_resume is not None else existing.get('swot_resume'),
                pestel_to_swot if pestel_to_swot is not None else existing.get('pestel_to_swot'),
                swot_to_pestel if swot_to_pestel is not None else existing.get('swot_to_pestel'),
                project_id
            )
        )
    else:
        execute_update(
            """INSERT INTO analysis_links (project_id, pestel_resume, swot_resume, pestel_to_swot, swot_to_pestel)
               VALUES (?, ?, ?, ?, ?)""",
            (project_id, pestel_resume, swot_resume, pestel_to_swot, swot_to_pestel)
        )


def build_structured_pestel(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Construit un JSON PESTEL structuré (ordre fixe, avec résumÇ¸s)"""
    structured = []
    for category in PESTEL_ORDER:
        item = next((r for r in rows if r.get('category') == category), None)
        structured.append({
            "category": category,
            "observation": (item or {}).get('observation', ''),
            "impact": (item or {}).get('impact', ''),
            "decision": (item or {}).get('decision', ''),
            "summary": (item or {}).get('summary', '')
        })
    return {"pestel": structured}


def build_structured_swot(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Construit un JSON SWOT structuré par catÇ¸gorie"""
    structured = {key: [] for key in SWOT_ORDER}
    for row in rows:
        category = row.get('category')
        if category in structured:
            structured[category].append(row.get('content', ''))
    return {"swot": structured}
