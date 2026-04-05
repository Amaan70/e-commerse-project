import sys, os

repo = os.path.abspath('OpenEnv')
src_path = os.path.join(repo, 'src')

sys.path.insert(0, repo)
sys.path.insert(0, src_path)

from envs.echo_env import EchoEnv

# EchoEnv extends MCPToolClient — it exposes tools, not raw reset/step actions.
# MCP methods (list_tools, call_tool) are async; .sync() wraps them automatically
# via SyncEnvClient.__getattr__, so the same .sync() pattern works here.
with EchoEnv(base_url='https://openenv-echo-env.hf.space').sync() as env:
    # reset() starts a new episode
    result = env.reset()
    print('After reset:')
    print(f'  Observation: {result.observation}')
    print(f'  Done: {result.done}')
    print()

    # Discover available tools
    tools = env.list_tools()
    print('Available tools:')
    for tool in tools:
        print(f'  - {tool.name}: {tool.description}')
    print()

    # call_tool() sends a message and returns the result
    response = env.call_tool('echo_message', message='Hello, OpenEnv!')
    print(f'echo_message("Hello, OpenEnv!") -> {response}')

    response = env.call_tool('echo_with_length', message='OpenEnv')
    print(f'echo_with_length("OpenEnv") -> {response}')

    # state() returns episode metadata
    state = env.state()
    print(f'\nState: step_count={state.step_count}')