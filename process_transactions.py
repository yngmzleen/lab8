import asyncio
import json

THRESHOLD = 2000  # Порог превышения расходов по категории

async def read_transactions():
    """Асинхронное чтение транзакций из файла"""
    await asyncio.sleep(0)
    with open('transactions.json', 'r') as f:
        return json.load(f)

async def process_transaction(transaction, category_totals):
    """Асинхронная обработка одной транзакции"""
    await asyncio.sleep(0)
    category = transaction['category']
    amount = transaction['amount']
    category_totals[category] = category_totals.get(category, 0) + amount

async def main():
    transactions = await read_transactions()
    category_totals = {}
    
    # Обработка транзакций
    for transaction in transactions:
        await process_transaction(transaction, category_totals)
    
    # Вывод результатов
    print("Группировка и суммирование по категориям:")
    print("-" * 50)
    
    for category, total in sorted(category_totals.items()):
        print(f"{category}: {total:.2f}")
        
        if total > THRESHOLD:
            print(f"⚠️  ВНИМАНИЕ: Превышение расходов в категории '{category}'!")
    
    print("-" * 50)
    print(f"Общая сумма: {sum(category_totals.values()):.2f}")

if __name__ == '__main__':
    asyncio.run(main())

