import pytest
from unittest.mock import Mock, patch, AsyncMock
from hybrid_agent_framework.router import HybridRouter
from hybrid_agent_framework.agents import OpenAIAgent, ClaudeAgent
from hybrid_agent_framework.config import AgentConfig


class TestHybridRouter:
    """Test suite for HybridRouter with production-ready patterns."""

    @pytest.fixture
    def router_config(self):
        """Setup router configuration."""
        return {
            "openai_api_key": "test-openai-key",
            "claude_api_key": "test-claude-key",
            "routing_strategy": "cost_optimized"
        }

    @pytest.fixture
    def hybrid_router(self, router_config):
        """Initialize HybridRouter with mock credentials."""
        with patch.dict("os.environ", router_config):
            return HybridRouter(strategy=router_config["routing_strategy"])

    def test_router_initialization(self, hybrid_router):
        """Verify router initializes with correct agents."""
        assert hybrid_router is not None
        assert isinstance(hybrid_router.openai_agent, OpenAIAgent)
        assert isinstance(hybrid_router.claude_agent, ClaudeAgent)
        assert hybrid_router.strategy == "cost_optimized"

    @pytest.mark.asyncio
    async def test_route_simple_task_to_openai(self, hybrid_router):
        """Test routing simple task to OpenAI agent."""
        hybrid_router.openai_agent.execute = AsyncMock(
            return_value={"status": "success", "response": "Test response"}
        )

        task = {"type": "classification", "data": "Categorize this text"}
        result = await hybrid_router.route(task)

        assert result["status"] == "success"
        hybrid_router.openai_agent.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_route_complex_task_to_claude(self, hybrid_router):
        """Test routing complex reasoning task to Claude agent."""
        hybrid_router.claude_agent.execute = AsyncMock(
            return_value={"status": "success", "reasoning": "Detailed analysis"}
        )

        task = {"type": "reasoning", "data": "Analyze implications"}
        result = await hybrid_router.route(task)

        assert "reasoning" in result
        hybrid_router.claude_agent.execute.assert_called_once()

    @pytest.mark.asyncio
    async def test_hybrid_workflow_execution(self, hybrid_router):
        """Test complete hybrid workflow with multiple agents."""
        hybrid_router.openai_agent.execute = AsyncMock(
            return_value={"step": 1, "output": "Classification done"}
        )
        hybrid_router.claude_agent.execute = AsyncMock(
            return_value={"step": 2, "output": "Analysis done"}
        )

        workflow = [
            {"type": "classification", "data": "Text"},
            {"type": "reasoning", "data": "Results"}
        ]

        results = await hybrid_router.execute_workflow(workflow)

        assert len(results) == 2
        assert results[0]["step"] == 1
        assert results[1]["step"] == 2

    def test_router_fallback_handling(self, hybrid_router):
        """Test fallback behavior when primary agent fails."""
        hybrid_router.openai_agent.execute = Mock(side_effect=Exception("API Error"))
        hybrid_router.claude_agent.execute = Mock(
            return_value={"status": "fallback", "response": "Claude handled it"}
        )

        task = {"type": "general", "data": "Test"}
        result = hybrid_router.route_with_fallback(task)

        assert result["status"] == "fallback"
        hybrid_router.claude_agent.execute.assert_called()

    @pytest.mark.parametrize("task_type,expected_agent", [
        ("classification", "openai"),
        ("reasoning", "claude"),
        ("code_generation", "openai"),
        ("analysis", "claude")
    ])
    def test_routing_strategy_mapping(self, hybrid_router, task_type, expected_agent):
        """Test routing strategy correctly maps task types."""
        assigned_agent = hybrid_router.determine_agent(task_type)
        assert assigned_agent == expected_agent

    def test_error_handling_invalid_config(self):
        """Test proper error handling with invalid configuration."""
        with pytest.raises(ValueError):
            HybridRouter(strategy="invalid_strategy")

    @pytest.mark.asyncio
    async def test_concurrent_task_execution(self, hybrid_router):
        """Test concurrent execution of multiple tasks."""
        hybrid_router.openai_agent.execute = AsyncMock(return_value={"id": 1})
        hybrid_router.claude_agent.execute = AsyncMock(return_value={"id": 2})

        tasks = [
            {"type": "classification", "data": "Task 1"},
            {"type": "reasoning", "data": "Task 2"}
        ]

        results = await hybrid_router.execute_concurrent(tasks)

        assert len(results) == 2
        assert all(r is not None for r in results)


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])