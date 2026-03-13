from agents.simple_agent import SimpleAgent

agent = SimpleAgent()


async def run_agent(prompt: str):
    return agent.run(prompt)
