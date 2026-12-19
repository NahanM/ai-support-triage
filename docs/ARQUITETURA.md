```mermaid
flowchart LR
    Cliente[Cliente] -->|faz o pedido| Caixa[Caixa]
    Caixa -->|passa a comanda| Cozinha

    subgraph Cozinha
        Forno[Forno]
        Chapa[Chapa]
    end

    Cozinha -->|lanche pronto| Cliente
    Caixa -.->|se faltar troco| Gerente{{Gerente}}
```