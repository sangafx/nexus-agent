import subprocess
from .base import BaseTool, ToolMetadata

class BashExecTool(BaseTool):
    @property
    def metadata(self) -> ToolMetadata:
        return ToolMetadata(
            name="bash_exec",
            description="Executes a bash command and returns the output",
            parameters={
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "The command to execute"}
                },
                "required": ["command"]
            }
        )

    async def execute(self, command: str) -> str:
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=30
            )
            output = result.stdout
            if result.stderr:
                output += f"\nErrors:\n{result.stderr}"
            return output or "Command executed successfully (no output)."
        except Exception as e:
            return f"Error executing command: {str(e)}"
