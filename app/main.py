from dotenv import load_dotenv
from rich.console import Console
from app.agents.agent import Agent


def main():
    load_dotenv(override=True)
    console = Console()
    agent = Agent()

    console.print("[bold green]MiniMolt AI Assistant[/bold green]")
    console.print("Type 'exit' to quit.\n")

    while True:
        user_query = input("You: ")
        if user_query.lower() in ["exit", "quit"]:
            break
        response = agent.chat(user_query)
        console.print(f"[cyan]Agent:[/cyan] {response}")

        
if __name__ == "__main__":
    main()
