"""
Knowledge Base Package
======================
Aggregates all rule modules into a single ALL_RULES list.
"""

from knowledge_base.crop_rules        import CROP_RULES
from knowledge_base.irrigation_rules  import IRRIGATION_RULES
from knowledge_base.pest_rules        import PEST_RULES
from knowledge_base.fertilizer_rules  import FERTILIZER_RULES, HARVEST_RULES

ALL_RULES = CROP_RULES + IRRIGATION_RULES + PEST_RULES + FERTILIZER_RULES + HARVEST_RULES

__all__ = [
    "ALL_RULES",
    "CROP_RULES",
    "IRRIGATION_RULES",
    "PEST_RULES",
    "FERTILIZER_RULES",
    "HARVEST_RULES",
]
