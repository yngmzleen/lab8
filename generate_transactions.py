import asyncio
import json
import random
from datetime import datetime
import sys

CATEGORIES = ['food', 'transport', 'entertainment', 'utilities', 'healthcare', 'shopping']

async def generate_transaction():
    """Асинхронная генерация одной транзакции"""
    await asyncio.sleep(0)  # Имитация асинхронной операции
    return {
        'timestamp': datetime.now().isoformat(),
        'category': random.choice(CATEGORIES),
        'amount': round(random.uniform(10, 1000), 2)
    }

async def generate_transactions(count):
    """Генератор транзакций"""
    for i in range(count):
        yield await generate_transaction()

async def main():
    if len(sys.argv) < 2:
        print("Использование: python generate_transactions.py <количество_транзакций>")
        sys.exit(1)
    
    total_count = int(sys.argv[1])
    batch = []
    batch_number = 0
    
    async for transaction in generate_transactions(total_count):
        batch.append(transaction)
        
        if len(batch) == 10:
            batch_number += 1
            
            # Чтение существующих данных
            try:
                with open('transactions.json', 'r') as f:
                    data = json.load(f)
            except FileNotFoundError:
                data = []
            
            # Добавление новой партии
            data.extend(batch)
            
            # Сохранение в файл
            with open('transactions.json', 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"Сохранено {len(batch)} транзакций (всего: {len(data)})")
            batch = []
    
    # Сохранение оставшихся транзакций
    if batch:
        batch_number += 1
        
        try:
            with open('transactions.json', 'r') as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []
        
        data.extend(batch)
        
        with open('transactions.json', 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Сохранено {len(batch)} транзакций (всего: {len(data)})")
    
    print(f"Генерация завершена. Всего создано транзакций: {total_count}")

if __name__ == '__main__':
    asyncio.run(main())

