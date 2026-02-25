from lib.report import pdf_creation

data = {
    "data": {
        "boards": [
            {
                "items_page": {
                    "items": [
                        {
                            "column_values": [
                                {
                                    "id": "text_mknqkqyh",
                                    "text": "39"
                                },
                                {
                                    "id": "testo_breve7__1",
                                    "text": "Manolo"
                                },
                                {
                                    "id": "intervallo_di_date__1",
                                    "text": "2024-12-11 - 2024-12-11"
                                },
                                {
                                    "id": "testo_lungo__1",
                                    "text": "The inverter of last trasnsport outside the wrapper machine is faulty; client change it and need to configure it; update off all the software and of the inverter firmware. Configuration not possibile because the inverter power size is too low (0.75Kw) to support the motor nominal power (1.10 Kw"
                                },
                                {
                                    "id": "testo_breve9__1",
                                    "text": "Pareschi Matteo"
                                },
                                {
                                    "id": "selezione_singola_mkkzpngt",
                                    "text": "None"
                                },
                                {
                                    "id": "numero6__1",
                                    "text": "150"
                                },
                                {
                                    "id": "testo_breve6__1",
                                    "text": "+34 608 28 94 36"
                                },
                                {
                                    "id": "id_elemento__1",
                                    "text": "8044310166"
                                },
                                {
                                    "id": "formula__1",
                                    "text": ""
                                }
                            ],
                            "name": "Meta Solucciones"
                        }
                    ]
                }
            }
        ]
    },
    "extensions": {
        "request_id": "aed90583-0cbf-9406-a800-d7683ac22782"
    },
    "account_id": 12443283
}

pdf_creation.generate(data)
