import pytest
import asyncio
from main import AdvancedSolarPanelAISystem

@pytest.mark.asyncio
async def test_system_initialization():
    system = AdvancedSolarPanelAISystem()
    assert system.system_name == "Advanced Solar Panel AI Cleaning System"
    assert system.version == "3.0.0-advanced"

@pytest.mark.asyncio
async def test_analysis_cycle():
    system = AdvancedSolarPanelAISystem()
    result = await system.execute_complete_analysis_cycle()
    assert result['cycle_metadata']['success'] == True
