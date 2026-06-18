import os
import csv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Union
import time


# Tworzymy instancję FastAPI
app = FastAPI()

# Model danych dla głównego webhooka
class WebhookData(BaseModel):
    symbol: str
    side: str
    entry: float
    sl: float
    tp: float

@app.post("/webhook")
async def webhook(data: WebhookData):
    try:
        # Pobieramy aktualny czas UNIX
        timestamp = int(time.time())

        print(f"Otrzymano dane: {data}")

        # Zmieniamy dane w odpowiedni format, dodajemy timestamp
        row = [data.symbol, data.side, data.entry, data.sl, data.tp, timestamp]

        # Ścieżka do pliku CSV
        file_path = "C:\\Users\\krych\\AppData\\Roaming\\MetaQuotes\\Terminal\\BC27068F693F182F79747FE93EF293DB\\MQL4\\Files\\signals.csv"

        # Sprawdzamy, czy plik już istnieje
        file_exists = os.path.isfile(file_path)

        # Otwieramy plik w trybie dopisywania (append)
        with open(file_path, "a", newline="") as f:
            writer = csv.writer(f, delimiter=',')

            # Jeśli plik nie istnieje, zapisujemy nagłówki
            if not file_exists:
                writer.writerow(["symbol", "side", "entry", "sl", "tp", "timestamp"])  # Nagłówki

            # Zapisujemy dane
            writer.writerow(row)

        return {"status": "OK"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")


# Prosty testowy endpoint do sprawdzania połączenia
@app.post("/webhook-test")
async def webhook_test():
    return {"status": "OK", "message": "Tunel webhook aktywny"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=80)
