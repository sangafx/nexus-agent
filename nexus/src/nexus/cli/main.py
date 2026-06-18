import click
import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from ..utils.config import load_agent_from_yaml

load_dotenv()
console = Console()

@click.group()
def cli():
    """Nexus Agent Framework CLI"""
    pass

@cli.command()
@click.argument("config_path", type=click.Path(exists=True))
@click.argument("prompt")
def run(config_path, prompt):
    """Run an agent with a YAML configuration"""
    async def _run():
        console.print(f"[bold blue]Loading agent from {config_path}...[/]")
        try:
            agent = load_agent_from_yaml(config_path)
            console.print(f"[green]Agent '{agent.config.name}' ready.[/]")
            
            console.print(Panel(prompt, title="User Prompt", border_style="blue"))
            
            console.print("[yellow]Agent thinking...[/]")
            result = await agent.run(prompt)
            
            console.print(Panel(result, title=f"Agent: {agent.config.name}", border_style="green"))
        except Exception as e:
            console.print(f"[bold red]Error:[/] {str(e)}")

    asyncio.run(_run())

def main():
    cli()

if __name__ == "__main__":
    main()
