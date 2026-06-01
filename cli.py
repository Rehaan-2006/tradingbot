import os
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bot import setup_logger, BinanceAPIException
from bot.orders import place_market_order, place_limit_order
from bot.validators import ValidationError

# Initialize Rich console
console = Console()

# Setup logging (logs to logs/trading_bot.log and displays INFO to console)
logger = setup_logger()

def main(
    symbol: str = typer.Argument(..., help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Argument(..., help="Order side (BUY or SELL)"),
    order_type: str = typer.Argument(..., help="Order type (MARKET or LIMIT)"),
    quantity: float = typer.Argument(..., help="Quantity to trade"),
    price: float = typer.Argument(None, help="Price (Required for LIMIT orders, leave blank for MARKET)"),
):
    """
    Validates and places an order on the Binance Futures Testnet using raw positional values.
    """
    # 1. Print Pre-flight Order Summary Table
    console.print("\n[bold yellow]📋 Pre-Flight Order Summary[/bold yellow]")
    summary_table = Table(show_header=True, header_style="bold magenta")
    summary_table.add_column("Parameter", style="dim")
    summary_table.add_column("Value")
    
    summary_table.add_row("Symbol", symbol.upper() if symbol else "")
    summary_table.add_row("Side", side.upper() if side else "")
    summary_table.add_row("Type", order_type.upper() if order_type else "")
    summary_table.add_row("Quantity", str(quantity))
    summary_table.add_row("Price", str(price) if price else "N/A (Market Order)")
    
    console.print(summary_table)
    
    # Check if .env is missing key components
    if not os.getenv("BINANCE_API_KEY") or not os.getenv("BINANCE_API_SECRET"):
        console.print(Panel("❌ [bold red]Configuration Error:[/bold red] API keys are missing in your .env file!", border_style="red"))
        raise typer.Exit(code=1)

    # 2. Execute Order based on type
    try:
        with console.status("[bold green]Sending order to Binance Futures Testnet...[/bold green]"):
            u_type = order_type.upper()
            if u_type == "MARKET":
                result = place_market_order(symbol, side, quantity)
            elif u_type == "LIMIT":
                result = place_limit_order(symbol, side, quantity, price)
            else:
                from bot.validators import validate_order_type
                validate_order_type(order_type)
                return

        # 3. Print Clean Response Table on Success
        console.print("\n[bold green]✅ Order Executed Successfully![/bold green]")
        res_table = Table(show_header=True, header_style="bold green")
        res_table.add_column("Field", style="dim")
        res_table.add_column("Details")
        
        res_table.add_row("Order ID", str(result.get("orderId")))
        res_table.add_row("Symbol", str(result.get("symbol")))
        res_table.add_row("Status", str(result.get("status")))
        res_table.add_row("Type", str(result.get("type")))
        res_table.add_row("Side", str(result.get("side")))
        res_table.add_row("Executed Qty", str(result.get("executedQty")))
        res_table.add_row("Avg Price", str(result.get("avgPrice")))
        
        console.print(res_table)

    # 4. Handle Validation or API Errors cleanly
    except ValidationError as ve:
        console.print(f"\n[bold red]❌ Input Validation Failed:[/bold red] {ve}")
        raise typer.Exit(code=1)
    except BinanceAPIException as bae:
        console.print(f"\n[bold red]❌ Binance API Error Received:[/bold red] {bae}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"\n[bold red]❌ Unexpected System Error:[/bold red] {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    typer.run(main)