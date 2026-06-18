import sys
import io
from .base import BaseTool, ToolMetadata

class PythonExecTool(BaseTool):
    @property
    def metadata(self) -> ToolMetadata:
        return ToolMetadata(
            name="python_exec",
            description="Executes Python code and returns the result of the last expression or stdout",
            parameters={
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "The Python code to execute"}
                },
                "required": ["code"]
            }
        )

    async def execute(self, code: str) -> str:
        stdout = io.StringIO()
        stderr = io.StringIO()
        
        # Simple execution environment
        local_vars = {}
        
        try:
            with io.redirect_stdout(stdout), io.redirect_stderr(stderr):
                exec(code, {}, local_vars)
            
            output = stdout.getvalue()
            errors = stderr.getvalue()
            
            if errors:
                return f"Output:\n{output}\nErrors:\n{errors}"
            return output or "Code executed successfully."
        except Exception as e:
            return f"Error executing Python code: {str(e)}"
