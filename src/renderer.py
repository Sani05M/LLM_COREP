from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from .schema import COREPOutput
from .config import APP_TITLE, APP_SUBTITLE, DISCLAIMER
from typing import List

class Renderer:
    def __init__(self):
        self.console = Console()

    def render_header(self):
        """Renders elegant startup header."""
        header = f"""
╔══════════════════════════════════════════════════════════╗
║  {APP_TITLE:<54}  ║
║  {APP_SUBTITLE:<54}  ║
╚══════════════════════════════════════════════════════════╝
"""
        self.console.print(header, style="bold blue")
        self.console.print(f"[dim]{DISCLAIMER}[/dim]\n")

    def render_loading_success(self):
        """Renders success message after knowledge base loads."""
        self.console.print("Status: [green]Regulatory knowledge base loaded successfully ✔[/green]\n")
        self.console.print("────────────────────────────────────────────────\n")

    def render_response(self, data: COREPOutput, validation_flags: List[str] = None):
        """Renders the complete COREP response with beautiful formatting."""
        
        # Section 1: COREP Regulatory Guidance
        self.console.print("\n" + "═" * 60)
        self.console.print("📄 COREP REGULATORY GUIDANCE", style="bold cyan")
        self.console.print("═" * 60 + "\n")
        
        table = Table(show_header=True, header_style="bold green", border_style="blue")
        table.add_column("Template", style="cyan")
        table.add_column("Row", style="cyan")
        table.add_column("Column", style="cyan")
        table.add_column("Description", style="white")
        table.add_column("Value", style="yellow")
        table.add_column("Confidence", style="magenta")

        table.add_row(
            data.template,
            data.row,
            data.column,
            data.description,
            str(data.value) if data.value is not None else "Not provided",
            data.confidence
        )
        
        self.console.print(table)

        # Section 2: Audit Trail
        self.console.print("\n" + "═" * 60)
        self.console.print("📚 AUDIT TRAIL – REGULATORY SOURCES", style="bold cyan")
        self.console.print("═" * 60 + "\n")
        
        for source in data.rule_sources:
            if source.reference:
                self.console.print(f"[blue]•[/blue] {source.document}, {source.reference}")
            else:
                self.console.print(f"[blue]•[/blue] {source.document}")
            if source.excerpt:
                self.console.print(f"  [dim]{source.excerpt}[/dim]\n")

        # Section 3: Validation Results (if any)
        if validation_flags:
            self.console.print("═" * 60)
            self.console.print("⚠️  VALIDATION RESULTS", style="bold yellow")
            self.console.print("═" * 60 + "\n")
            
            for flag in validation_flags:
                # Parse the flag to make it more beautiful
                if "Missing value" in flag:
                    parts = flag.split("for ")
                    if len(parts) > 1:
                        template_info = parts[1].strip()
                        self.console.print(f"[yellow]•[/yellow] Missing required value for:")
                        self.console.print(f"  [yellow]→[/yellow] {template_info}\n")
                        self.console.print("[dim]Please provide the required figure to complete reporting.[/dim]\n")
                else:
                    self.console.print(f"[yellow]•[/yellow] {flag}\n")
            
    def render_out_of_scope_note(self):
        """Renders a calm, professional note for out-of-scope questions."""
        self.console.print("\nℹ️  [bold cyan]NOTE[/bold cyan]")
        self.console.print("[dim]This question does not relate to COREP regulatory reporting and therefore\nno template, row, or column mapping applies.[/dim]\n")

    def render_context(self, context: str):
        """Renders the retrieved context in a panel (used during fallback)."""
        self.console.print(Panel(context, title="Grounded Context", border_style="yellow"))

    def render_error(self, error_msg: str):
        self.console.print(f"[bold red]ERROR: {error_msg}[/bold red]")

    def render_info(self, info_msg: str):
        """Renders informational messages with icons."""
        if "Retrieving" in info_msg:
            self.console.print(f"[cyan]🔍 {info_msg}[/cyan]")
        elif "Reasoning" in info_msg or "generating" in info_msg:
            self.console.print(f"[cyan]🧠 {info_msg}[/cyan]")
        elif "Validating" in info_msg:
            # Skip this message - validation happens silently
            pass
        elif "outside COREP" in info_msg or "falls outside" in info_msg:
            # This is handled by render_out_of_scope_note
            pass
        else:
            self.console.print(f"[cyan]{info_msg}[/cyan]")

    def render_prompt(self, prompt_text: str) -> str:
        """Renders a clean input prompt."""
        self.console.print(f"\n[bold cyan]{prompt_text}[/bold cyan]")
        return input()
